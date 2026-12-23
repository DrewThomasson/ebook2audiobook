import os, io, sys, re, json, shutil, hashlib, platform, tarfile, zipfile, tempfile, urllib.request
from multiprocessing.managers import DictProxy
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.bug_reporter import bug_reporter
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf import systems, devices, tts_dir, get_cpu_flags, has_vulkan_gpu, get_cuda_compute_caps
from lib.conf_models import TTS_VOICE_CONVERSION, default_vc_model, default_engine_settings, audiocpp_packages, audiocpp_cpu_impl, audiocpp_soxr, audiocpp_asr, audiocpp_repo
from lib.lang import legends

class VoiceConversion(SubprocessPipe):
    # The voice conversion of the built-in voice engines (piper, vits, fairseq, glowtts, tacotron, orpheus): a voice file
    # picked for them turns their output into that voice with default_vc_model (TTS_VOICE_CONVERSION) on audio.cpp's
    # native server, driven by workers/audiocpp_worker.py. A SubprocessPipe itself, cached in loaded_tts under the engine's
    # tts_zs_key, so unload_tts_manager() / cleanup_models_cache() stop it like any worker.
    # The engines send {"op": "vc", "source", "voice", "file", "text", "language"} whatever the model (send() below):
    # task "vc" converts source (worker --vc-only), task "tts" speaks text in the voice (the worker's clone op), and then
    # resynthesis is True: the engine does not run its own voice for it.
    # It runs on the device selected when audio.cpp can (CUDA, Vulkan, Metal: no ROCm nor XPU build, those take Vulkan),
    # else on the next GPU package, Vulkan included. None that runs (none fits the machine, none starts, each dropped after
    # two crashes) raises GpuUnavailable: TTSUtils._load_engine_zs() takes kNN-VC on CPU instead (common/knnvc.py), the
    # audio.cpp models take seconds per second of speech there. A CPU device takes kNN-VC from the start.
    # Also the one place for the audiocpp_server packages (packages(), install()), shared with the audio.cpp TTS engines
    # (AudioCpp).
    # GPU packages whose server died during a conversion, per e2a process: package -> crash count (shared by the audio.cpp
    # engines and the voice conversion, they run the same packages). One crash restarts the same package, a second one
    # drops it until e2a restarts (next GPU package; then the voice conversion hands over to kNN-VC, AudioCpp stops the
    # conversion)
    gpu_crashes = {}
    # packages whose libsoxr could not be installed, per e2a process: not tried again on each engine load (install_soxr())
    soxr_failed = set()

    class GpuUnavailable(RuntimeError):
        # no GPU package runs the voice conversion on this machine for the device selected: TTSUtils._load_engine_zs()
        # takes kNN-VC on CPU instead
        pass

    def __init__(self, session:DictProxy)->None:
        try:
            from lib.classes.tts_engines.common.preset_loader import load_engine_presets
            self.session = session
            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            # effective language (target when translating, else source), as the engines
            self.language = session['translate'] if session.get('translate_enabled') and session.get('translate') else session.get('language')
            self.vc_model = default_vc_model.rsplit('/', 1)[-1]
            cfg = TTS_VOICE_CONVERSION[self.vc_model]
            settings = default_engine_settings[cfg['engine']] if cfg.get('engine') else None
            if cfg['task'] == 'tts' and self.language not in settings['languages']:
                # it speaks the text: only in its engine's languages
                msg = legends['msg_vc_model_fallback'].format(vc_model=self.vc_model, lang=self.language, fallback=cfg['fallback'])
                if show_alert is not None:
                    show_alert(session['id'], {'type': 'warning', 'msg': msg})
                else:
                    print(msg)
                self.vc_model = cfg['fallback']
                cfg = TTS_VOICE_CONVERSION[self.vc_model]
                settings = default_engine_settings[cfg['engine']] if cfg.get('engine') else None
            self.resynthesis = cfg['task'] == 'tts'
            # task "tts": e2a language -> the model's code (send())
            self.languages = settings['languages'] if self.resynthesis else None
            family_cfg = settings['audiocpp'] if settings else {}
            engine_name = cfg.get('engine') or cfg['family']
            min_version = max(cfg.get('min_version', '0.0'), family_cfg.get('min_version', '0.0'), key=VoiceConversion.version)
            try:
                attempts, gpu_wanted = VoiceConversion.packages(session['device'], engine_name, min_version=min_version)
            except ValueError as e:
                # no GPU package for this machine, or none left after two crashes: nothing downloaded for nothing
                if session['device'] == devices['CPU']['proc']:
                    raise
                raise VoiceConversion.GpuUnavailable(str(e)) from e
            # the GGUF of the engine's internal preset (Chatterbox, Qwen3-TTS: the very file their engine uses) or the listed
            # one, real files under models/tts/audiocpp/<repo>/ for the reason given in AudioCpp.__init__
            preset = load_engine_presets(cfg['engine'])['internal'] if cfg.get('engine') else {'repo': cfg.get('repo', audiocpp_repo), 'files': cfg['files']}
            asr_files = audiocpp_asr['files'] if self.resynthesis and family_cfg.get('ref_text') else []
            msg = legends['msg_zonos2_models'].format(engine=engine_name, files=', '.join(os.path.basename(f) for f in preset['files'] + asr_files))
            print(msg)
            if progress_bar is not None:
                progress_bar(0.0, desc=msg)
            self.model_path = [hf_download(progress_bar, msg, repo_id=preset['repo'], filename=f, cache_dir=tts_dir, local_dir=os.path.join(tts_dir, 'audiocpp', preset['repo'].replace('/', '--'))) for f in preset['files']][0]
            asr_path = [hf_download(progress_bar, msg, repo_id=audiocpp_repo, filename=f, cache_dir=tts_dir, local_dir=os.path.join(tts_dir, 'audiocpp', audiocpp_repo.replace('/', '--'))) for f in asr_files][0] if asr_files else ''
            worker_script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'workers', 'audiocpp_worker.py')
            for attempt, self.package_name in enumerate(attempts):
                package = audiocpp_packages[self.package_name]
                self.backend = package.get('backend', 'cpu') if package['gpu'] and gpu_wanted else 'cpu'
                # the worker is stdlib only. conf.py's OMP_NUM_THREADS=1 is for e2a's torch: the server (OpenMP build) sizes its own pool
                worker_env = {k: v for k, v in os.environ.items() if k not in ('PYTHONHOME', 'PYTHONPATH', 'PYTHONSTARTUP', '__PYVENV_LAUNCHER__', 'OMP_NUM_THREADS')}
                worker_env['PYTHONUNBUFFERED'] = '1'
                try:
                    server_bin = VoiceConversion.install(self.package_name, engine_name, worker_env)
                    cmd = [sys.executable, '-u', worker_script, '--server', server_bin, '--model', self.model_path, '--family', cfg['family'], '--backend', self.backend, '--backend-impl', VoiceConversion.cpu_impl(self.package_name, self.backend)]
                    if self.resynthesis:
                        # the engine's clone, as AudioCpp.load_engine() starts it (reference transcript by the ASR model)
                        cmd += [
                            '--load-options', json.dumps({**family_cfg['load'], **family_cfg['load_by_language'].get(self.language, {})}), '--session-options', json.dumps(family_cfg['session']), '--request-options', json.dumps(family_cfg['request']),
                            '--ref-min', str(family_cfg['ref_min']), '--ref-max', str(family_cfg['ref_max']), '--ref-text', family_cfg['ref_text'] or 'none', '--ref-fallback', json.dumps(family_cfg['ref_fallback']),
                            '--asr-model', asr_path, '--asr-family', audiocpp_asr['family'], '--samplerate', str(settings['samplerate']), '--clone'
                        ] + (['--language-option'] if family_cfg['language_option'] else []) + (['--speaker-label'] if family_cfg['speaker_label'] else [])
                    else:
                        cmd += ['--ref-max', str(cfg['ref_max']), '--vc-route', cfg.get('route', ''), '--vc-task', cfg.get('server_task', 'vc'), '--vc-options', json.dumps(cfg.get('options', {})), '--vc-only']
                    msg = legends['msg_worker_starting'].format(engine=engine_name, model=os.path.basename(self.model_path), device=f'{self.package_name}, {self.backend}')
                    print(msg)
                    if progress_bar is not None:
                        progress_bar(0.0, desc=msg)
                    SubprocessPipe.__init__(self, cmd, is_gui_process=session['is_gui_process'], total_duration=0, msg=msg, keep_alive=True, env=worker_env)
                    if not self.result:
                        error = legends['error_worker_failed'].format(engine=engine_name, error=self.ready_info.get('error'))
                        raise RuntimeError(error)
                    break
                except Exception as e:
                    if getattr(self, 'process', None) is not None:
                        self.stop()
                    if attempt + 1 >= len(attempts):
                        if gpu_wanted:
                            # no GPU package left to try
                            raise VoiceConversion.GpuUnavailable(str(e)) from e
                        raise
                    bug_reporter.event(f'{self.package_name} failed to start: {e}')
                    msg = legends['msg_zonos2_gpu_failed'].format(engine=engine_name, package=self.package_name, error=e)
                    if show_alert is not None:
                        show_alert(session['id'], {'type': 'warning', 'msg': msg})
                    else:
                        print(msg)
            # a voice other than the engine's built-in ones: each sentence also goes through the voice conversion (task
            # "tts": spoken again by its model). The device it really runs on: the one selected (Jetson / CUDA packages for
            # those, Metal for MPS), else the GPU package it switched to (a GPU device never ends on CPU: GpuUnavailable).
            # On the GPU selected: no alert. After a switch to another GPU (Vulkan) the ebook conversion is slightly slower
            # than with a built-in voice, on a CPU device much slower
            backend_devices = {'cuda': devices['CUDA']['proc'], 'vulkan': devices['VULKAN']['proc'], 'metal': devices['MPS']['proc']}
            vc_device = session['device'] if self.backend == 'cuda' and session['device'] in [devices['CUDA']['proc'], devices['JETSON']['proc']] else backend_devices.get(self.backend, devices['CPU']['proc'])
            on_cpu = vc_device == devices['CPU']['proc']
            msg = None
            if vc_device != session['device']:
                msg = legends['msg_vc_device_switch_cpu' if on_cpu else 'msg_vc_device_switch'].format(engine=session['tts_engine'], vc_model=self.vc_model, device=session['device'].upper(), new_device=vc_device.upper())
            elif on_cpu:
                msg = legends['msg_vc_cpu_slow'].format(engine=session['tts_engine'], vc_model=self.vc_model)
            if msg is not None:
                if show_alert is not None:
                    show_alert(session['id'], {'type': 'warning', 'msg': msg})
                else:
                    print(msg)
        except VoiceConversion.GpuUnavailable:
            raise
        except Exception as e:
            error = f'VoiceConversion.__init__() error: {e}'
            raise RuntimeError(error) from e

    def send(self, request:dict)->dict:
        # the engines' request -> the worker's: task "tts" speaks the text in the voice, task "vc" converts the source
        if self.resynthesis:
            request = {'op': 'tts', 'text': request['text'], 'language': self.languages.get(request.get('language') or self.language, ''), 'voice': request['voice'], 'file': request['file']}
        else:
            request = {'op': 'vc', 'source': request['source'], 'voice': request['voice'], 'file': request['file']}
        return SubprocessPipe.send(self, request)

    @staticmethod
    def version(text:str)->tuple:
        # '0.9.6' -> (0, 9, 6), for comparisons
        return tuple(int(x) for x in re.findall(r'\d+', text))

    @staticmethod
    def cpu_impl(package_name:str, backend:str)->str:
        # the worker's --backend-impl: audio.cpp's faster CPU kernels (audiocpp_cpu_impl) when the package and this CPU may
        # have them, '' = its default ones
        package = audiocpp_packages[package_name]
        if backend != 'cpu' or VoiceConversion.version(package.get('version', '0.0')) < VoiceConversion.version(audiocpp_cpu_impl['min_version']):
            return ''
        return audiocpp_cpu_impl['name'] if platform.machine().lower() in ('x86_64', 'amd64') and set(audiocpp_cpu_impl['cpu_flags']) <= get_cpu_flags() else ''

    @staticmethod
    def packages(device:str, engine_name:str, min_version:str='0.0')->tuple:
        # the audiocpp_server packages to try on this machine for device, best first, holding audio.cpp min_version or newer
        # (the families an engine needs). Returns (attempts, gpu_wanted); raises when no package fits the machine, or no GPU
        # package on a GPU device
        machine = platform.machine().lower()
        gpu_wanted = device != devices['CPU']['proc']
        # CUDA packages for NVIDIA devices only: ROCm and XPU go to Vulkan, MPS to Metal
        cuda_wanted = device in [devices['CUDA']['proc'], devices['JETSON']['proc']]
        packages = audiocpp_packages
        jetpack = board_sm = None
        if sys.platform == systems['LINUX'] and os.path.exists('/etc/nv_tegra_release'):
            # L4T release -> JetPack major (R35 = 5, R36 = 6, R38+ = 7); board -> GPU architecture
            with open('/etc/nv_tegra_release', 'r', encoding='utf-8', errors='replace') as f:
                l4t = re.search(r'R(\d+)', f.read())
            jetpack = {35: 5, 36: 6}.get(int(l4t.group(1)), 7 if int(l4t.group(1)) >= 38 else None) if l4t else None
            try:
                with open('/proc/device-tree/model', 'r', encoding='utf-8', errors='replace') as f:
                    board = f.read()
                board_sm = 110 if 'Thor' in board else 87 if 'Orin' in board else 72 if 'Xavier' in board else None
            except OSError:
                board_sm = None
        if sys.platform == systems['LINUX'] and machine in ('x86_64', 'amd64'):
            # GPU: own builds first (older glibc, bundled CUDA runtime), audio.cpp's official ones (glibc 2.38+) after. CPU: the
            # official one first (the same speed or up to 10 % faster), the own ones below glibc 2.38
            candidates = (['linux-x64-cuda13', 'linux-x64-cuda12'] if cuda_wanted else []) + (['linux-x64-vulkan', 'linux-x64-vulkan-acpp'] if gpu_wanted else []) + ['linux-x64-cpu-acpp', 'linux-x64-cpu-avx2', 'linux-x64-cpu-sse42']
        elif sys.platform == systems['LINUX'] and machine in ('aarch64', 'arm64'):
            if jetpack is not None:
                candidates = [k for k, v in packages.items() if v.get('jetpack') == jetpack and board_sm in v.get('sm', [])]
            else:
                candidates = ['linux-aarch64-cuda13', 'linux-aarch64-cuda12'] if cuda_wanted else []
            # Vulkan after CUDA: the GPU path of a Jetson without a CUDA package (Xavier, JetPack 5), the fallback of one with
            candidates = ((candidates + ['linux-aarch64-vulkan']) if gpu_wanted else []) + ['linux-aarch64-v82', 'linux-aarch64']
        elif sys.platform == systems['WINDOWS'] and machine in ('amd64', 'x86_64'):
            candidates = (['windows-x64-cuda13-acpp', 'windows-x64-cuda12-acpp'] if cuda_wanted else []) + (['windows-x64-vulkan-acpp'] if gpu_wanted else []) + ['windows-x64-cpu-acpp']
        elif sys.platform == systems['WINDOWS'] and machine in ('arm64', 'aarch64'):
            # Windows arm64 (Snapdragon): own builds only, Vulkan on a GPU device (Adreno), then the dotprod CPU build,
            # then the ARMv8.0 one. An x64 Python under emulation reports AMD64 and takes the x64 packages above
            candidates = (['windows-arm64-vulkan'] if gpu_wanted else []) + ['windows-arm64-cpu-v82', 'windows-arm64-cpu']
        elif sys.platform == systems['MACOS']:
            # own builds start on macOS 11, the official ones on 13.3. arm64: Metal (the same archive runs --backend
            # cpu). x86_64: Vulkan through MoltenVK (own build only), else CPU
            candidates = ((['macos-arm64', 'macos-arm64-acpp'] if gpu_wanted else []) + ['macos-arm64-cpu', 'macos-arm64-cpu-acpp']) if machine == 'arm64' else ((['macos-x86_64-vulkan'] if gpu_wanted else []) + ['macos-x86_64', 'macos-x86_64-acpp'])
        else:
            candidates = []
        # CPU features the packages may need, with /proc/cpuinfo names on every OS (x86_64 emulated on arm64: SSE4.2)
        cpu_flags = get_cpu_flags()
        glibc = platform.libc_ver()
        glibc_version = tuple(int(x) for x in re.findall(r'\d+', glibc[1])[:2]) if glibc[0] == 'glibc' and glibc[1] else (0, 0)
        mac_version = tuple(int(x) for x in (platform.mac_ver()[0] or '0').split('.')[:2]) if sys.platform == systems['MACOS'] else (0, 0)
        # a Vulkan package on a GPU device needs a Vulkan GPU, not only the loader ffmpeg brings in
        vulkan_skipped = gpu_wanted and any(packages.get(k, {}).get('backend') == 'vulkan' for k in candidates) and not has_vulkan_gpu()
        # a CUDA build below its sm_min aborts at the first kernel (CUDA 13: no Pascal). One GPU recent enough keeps it,
        # no nvidia-smi answer skips none
        cuda_caps = get_cuda_compute_caps() if cuda_wanted and any(packages.get(k, {}).get('sm_min') for k in candidates) else []
        cuda_cap = max(cuda_caps) if cuda_caps else None
        sm_skipped = [k for k in candidates if cuda_cap is not None and packages.get(k, {}).get('sm_min', 0) > cuda_cap]
        # GPU packages dropped after two crashes, named so "no GPU package" says why (crash report 0d14b6a31d71a603)
        crashed = [k for k in dict.fromkeys(candidates) if VoiceConversion.gpu_crashes.get(k, 0) >= 2]
        machine_desc = f'{sys.platform} {machine}' + (f' JetPack {jetpack}' if jetpack else '') + (f' sm_{board_sm}' if board_sm else '') + (f' sm_{cuda_cap}' if sm_skipped else '') + (', no Vulkan GPU' if vulkan_skipped else '') + (f", {', '.join(crashed)} crashed twice" if crashed else '')
        usable = [
            k for k in dict.fromkeys(candidates)
            if k in packages and packages[k].get('enabled', True) and set(packages[k].get('cpu_flags', [])) <= cpu_flags
            and k not in crashed
            and k not in sm_skipped
            and not (vulkan_skipped and packages[k].get('backend') == 'vulkan')
            and glibc_version >= tuple(int(x) for x in packages[k].get('glibc_min', '0.0').split('.'))
            and mac_version >= tuple(int(x) for x in packages[k].get('macos_min', '0.0').split('.'))
        ]
        # older audio.cpp releases (e2a's own builds until republished) lack the families added since
        recent = [k for k in usable if VoiceConversion.version(packages[k].get('version', '0.0')) >= VoiceConversion.version(min_version)]
        if usable and not recent:
            error = legends['error_audiocpp_min_version'].format(engine=engine_name, version=min_version, machine=machine_desc, packages=', '.join(f"{k} ({packages[k].get('version')})" for k in usable))
            raise ValueError(error)
        usable = recent
        if not usable:
            if sys.platform == systems['MACOS'] and any(k in packages and packages[k].get('enabled', True) for k in candidates):
                error = legends['error_zonos2_macos_min'].format(engine=engine_name, min=min(packages[k].get('macos_min', '0') for k in candidates if k in packages and packages[k].get('enabled', True)), version=platform.mac_ver()[0])
            else:
                error = legends['error_zonos2_no_package'].format(engine=engine_name, machine=machine_desc)
            raise ValueError(error)
        if gpu_wanted:
            # first choice, then the other GPU packages if it cannot start (CUDA -> Vulkan). A GPU device runs on a GPU
            # package or not at all; none for this machine (or none left after two crashes): AudioCpp (the TTS engine) stops
            # the conversion, the voice conversion hands over to kNN-VC (GpuUnavailable)
            attempts = [k for k in usable if packages[k]['gpu']]
            if not attempts:
                error = legends['error_zonos2_no_gpu_package'].format(engine=engine_name, machine=machine_desc, device=device.upper())
                raise ValueError(error)
        else:
            # the first one with the faster CPU kernels this machine runs, else the first one
            attempts = [next((k for k in usable if VoiceConversion.cpu_impl(k, 'cpu')), usable[0])]
        return attempts, gpu_wanted

    @staticmethod
    def install(package_name:str, engine_name:str, worker_env:dict)->str:
        # the package under lib/classes/tts_engines/venvs/audiocpp/<package>, downloaded on first use (or unpacked from
        # the offline copy in models/tts/audiocpp/packages/<package>/). Returns the
        # audiocpp_server path; worker_env gets the Vulkan driver list of the own macOS Vulkan package
        progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
        engines_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        package = audiocpp_packages[package_name]
        package_dir = os.path.join(engines_dir, 'venvs', 'audiocpp', package_name)
        marker_file = os.path.join(package_dir, '.e2a_installed.json')
        # downloaded once: a package folder with its install record is used as it is from then on; a record
        # naming other urls (version bump, package moved to another build) is downloaded again
        # the record names the version too (e2a's own builds keep their urls from one release to the next); a record
        # without one was written before, for an own build of 0.9.2 (the official urls carry their version)
        try:
            with open(marker_file, 'r', encoding='utf-8') as f:
                installed = json.load(f)
            installed_urls = installed.get('urls')
            installed_version = installed.get('version', '0.9.2')
        except Exception:
            installed_urls = installed_version = None
        if installed_urls != package['urls'] or installed_version != package.get('version'):
            # an archive tools/preload_models.py put in models/tts/audiocpp/packages/<package>/ (offline installs) is taken
            # from there, no network
            offline_dir = os.path.join(tts_dir, 'audiocpp', 'packages', package_name)
            offline = all(os.path.isfile(os.path.join(offline_dir, os.path.basename(url))) for url in package['urls'])
            msg = legends['msg_audiocpp_offline_package' if offline else 'msg_zonos2_downloading'].format(engine=engine_name, package=package_name)
            print(msg)
            if progress_bar is not None:
                progress_bar(0.0, desc=msg)
            shutil.rmtree(package_dir, ignore_errors=True)
            os.makedirs(package_dir, exist_ok=True)
            try:
                # Windows CUDA: the bin archive and its cudart archive unpack into the same folder
                for url in package['urls']:
                    archive = os.path.join(package_dir, os.path.basename(url))
                    if offline:
                        shutil.copyfile(os.path.join(offline_dir, os.path.basename(url)), archive)
                    else:
                        # urllib: no quarantine flag on macOS, so the unsigned binaries start without a Gatekeeper prompt
                        with urllib.request.urlopen(url, timeout=60) as r, open(archive, 'wb') as f:
                            total = int(r.headers.get('Content-Length') or 0)
                            done = 0
                            while True:
                                chunk = r.read(1 << 20)
                                if not chunk:
                                    break
                                f.write(chunk)
                                done += len(chunk)
                                if progress_bar is not None and total:
                                    progress_bar(done / total, desc=msg)
                    if archive.endswith('.zip'):
                        with zipfile.ZipFile(archive) as z:
                            z.extractall(package_dir)
                    else:
                        with tarfile.open(archive, 'r:gz') as t:
                            t.extractall(package_dir, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
                    os.unlink(archive)
            except Exception as e:
                shutil.rmtree(package_dir, ignore_errors=True)
                error = legends['error_zonos2_download'].format(engine=engine_name, package=package_name, error=e)
                raise RuntimeError(error)
            with open(marker_file, 'w', encoding='utf-8') as f:
                json.dump({'urls': package['urls'], 'version': package.get('version')}, f, indent=2)
        server_name = 'audiocpp_server.exe' if sys.platform == systems['WINDOWS'] else 'audiocpp_server'
        server_bin = next((os.path.join(root, server_name) for root, _, files in os.walk(package_dir) if server_name in files), None)
        if server_bin is None:
            shutil.rmtree(package_dir, ignore_errors=True)
            error = legends['error_zonos2_download'].format(engine=engine_name, package=package_name, error=f'{server_name} not found in the package')
            raise RuntimeError(error)
        if sys.platform != systems['WINDOWS']:
            os.chmod(server_bin, os.stat(server_bin).st_mode | 0o755)
        # own macOS Vulkan package: it carries its loader and MoltenVK in lib/, unless the user set a driver list
        icd = os.path.join(os.path.dirname(server_bin), 'lib', 'MoltenVK_icd.json')
        if os.path.isfile(icd) and not (os.environ.get('VK_DRIVER_FILES') or os.environ.get('VK_ICD_FILENAMES')):
            worker_env['VK_DRIVER_FILES'] = icd
            worker_env['VK_ICD_FILENAMES'] = icd
        if package.get('soxr'):
            VoiceConversion.install_soxr(package_name, os.path.dirname(server_bin))
        return server_bin

    @staticmethod
    def install_soxr(package_name:str, server_dir:str)->None:
        # libsoxr next to audiocpp_server (audiocpp_soxr), from the offline copy in models/tts/audiocpp/packages/<package>/
        # when there is one. Once per package folder (a new package version unpacks a new folder). Not fatal: without it the
        # server resamples with its sinc fallback
        dll_file = os.path.join(server_dir, os.path.basename(audiocpp_soxr['member']))
        if os.path.isfile(dll_file) or package_name in VoiceConversion.soxr_failed:
            return
        archive_name = os.path.basename(audiocpp_soxr['url'])
        offline_file = os.path.join(tts_dir, 'audiocpp', 'packages', package_name, archive_name)
        part_file = None
        try:
            if os.path.isfile(offline_file):
                with open(offline_file, 'rb') as f:
                    data = f.read()
            else:
                with urllib.request.urlopen(audiocpp_soxr['url'], timeout=60) as r:
                    data = r.read()
            if hashlib.sha256(data).hexdigest() != audiocpp_soxr['sha256']:
                raise ValueError(f'{archive_name}: sha256 mismatch')
            with tarfile.open(fileobj=io.BytesIO(data), mode='r:bz2') as t:
                member = t.extractfile(audiocpp_soxr['member'])
                if member is None:
                    raise ValueError(f"{archive_name}: no {audiocpp_soxr['member']}")
                dll = member.read()
            # written aside then renamed: a cut download never leaves a half DLL the server would try to load
            fd, part_file = tempfile.mkstemp(dir=server_dir, suffix='.part')
            with os.fdopen(fd, 'wb') as f:
                f.write(dll)
            os.replace(part_file, dll_file)
        except Exception as e:
            if part_file is not None and os.path.exists(part_file):
                os.unlink(part_file)
            if not os.path.isfile(dll_file):
                VoiceConversion.soxr_failed.add(package_name)
                print(f'audiocpp_server {package_name}: libsoxr not installed ({type(e).__name__}: {e}), the server resamples without it')
