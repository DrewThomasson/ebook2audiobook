import json
from lib.classes.tts_engines.common.headers import *
from lib.classes.tts_engines.common.preset_loader import load_engine_presets
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.bug_reporter import bug_reporter
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf import systems, get_cpu_flags, has_vulkan_gpu, get_cuda_compute_caps
from lib.lang import legends

class Zonos3(TTSUtils, TTSRegistry, name='zonos3'):
    # GPU packages whose server died during a conversion, per e2a process: package -> crash count. One crash restarts
    # the same package (driver aborts can be rare), a second one drops it until e2a restarts (next GPU package, none
    # left stops the conversion)
    gpu_crashes = {}

    def __init__(self, session:DictProxy):
        # ZONOS3-Mini (Zyphra zonos3.cpp): a native zonos3-server package per platform (default_engine_settings
        # ['packages']) plus the GGUF weights, driven by workers/zonos3_worker.py. No torch and no venv.
        try:
            import platform, tarfile, zipfile, urllib.request
            self.session = session
            self.cache_dir = tts_dir
            self.speakers_path = None
            self.speaker = None
            self.tts_key = self.session['model_cache']
            self.pth_voice_file = None
            self.resampler_cache = {}
            self.resampled_wav_cache = {}
            self.audio_segments = []
            self.models = load_engine_presets(self.session['tts_engine'])
            self.params = {}
            tts_engine = self.session.get('tts_engine')
            # effective language for TTS (target when translating, else source)
            self.language = self.session.get('language')
            self.language_iso1 = self.session.get('language_iso1')
            if self.session.get('translate_enabled'):
                if self.session.get('translate'):
                    self.language = self.session['translate']
                if self.session.get('translate_iso1'):
                    self.language_iso1 = self.session['translate_iso1']
            if tts_engine not in default_engine_settings:
                error = legends['error_invalid_tts_engine'].format(engine=tts_engine)
                raise ValueError(error)
            settings = default_engine_settings[tts_engine]
            engine_langs = settings.get('languages', {})
            if self.language not in engine_langs:
                error = legends['error_language_not_supported_engine'].format(lang=self.language, engine=tts_engine)
                raise ValueError(error)
            self.language_code = engine_langs[self.language]
            fine_tuned = self.session.get('fine_tuned')
            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            if fine_tuned not in self.models:
                error = legends['error_invalid_fine_tuned'].format(model=fine_tuned, models=list(self.models.keys()))
                raise ValueError(error)
            model_cfg = self.models[fine_tuned]
            for required_key in ('repo', 'file', 'samplerate', 'voice'):
                if required_key not in model_cfg:
                    error = legends['error_fine_tuned_missing_key'].format(model=fine_tuned, key=required_key)
                    raise ValueError(error)
            self.params['samplerate'] = model_cfg['samplerate']
            self.model_repo = model_cfg['repo']
            self.xtts_speakers = self._load_xtts_builtin_list()
            self.device = devices['CUDA']['proc'] if self.session['device'] in [devices['CUDA']['proc'], devices['ROCM']['proc'], devices['JETSON']['proc']] else self.session['device']
            # the Zonos panel (zonos_* session keys, defaults of the zonos2 engine) drives both ZONOS2 and ZONOS3
            panel = default_engine_settings[TTS_ENGINES['ZONOS2']]
            self.fine_tuned_params = {
                key.removeprefix('zonos_'): cast_type(self.session[key]) if self.session.get(key) is not None else cast_type(panel[key.removeprefix('zonos_')])
                for key, cast_type in {
                    'zonos_emotion_enabled': bool,
                    'zonos_emotion_strength': float,
                    'zonos_emotion_cfg_scale': float,
                    'zonos_speaking_rate': float
                }.items()
            }
            # happy, sad, angry, surprised (0..1), valence, arousal (-1..1): one session key per slider
            self.fine_tuned_params['emotion'] = {
                name: float(self.session[f'zonos_emotion_{name}']) if self.session.get(f'zonos_emotion_{name}') is not None else float(default)
                for name, default in panel['emotion'].items()
            }
            # --- the zonos3-server package for this machine ---
            machine = platform.machine().lower()
            gpu_wanted = self.session['device'] != devices['CPU']['proc']
            packages = settings['packages']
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
                candidates = (['linux-x64-cuda13', 'linux-x64-cuda12'] if self.device == devices['CUDA']['proc'] else []) + (['linux-x64-vulkan'] if gpu_wanted else []) + ['linux-x64-cpu-avx2', 'linux-x64-cpu-sse42']
            elif sys.platform == systems['LINUX'] and machine in ('aarch64', 'arm64'):
                if jetpack is not None:
                    candidates = [k for k, v in packages.items() if v.get('jetpack') == jetpack and board_sm in v.get('sm', [])] + (['linux-aarch64-cuda13'] if jetpack >= 7 else [])
                else:
                    candidates = ['linux-aarch64-cuda13', 'linux-aarch64-cuda12'] if self.device == devices['CUDA']['proc'] else []
                candidates = (candidates if gpu_wanted else []) + ['linux-aarch64-v82', 'linux-aarch64']
            elif sys.platform == systems['WINDOWS'] and machine in ('amd64', 'x86_64'):
                # CUDA 13 then 12, then the Vulkan build (SSE4.2 CPU part: CPUs without AVX2 too). CPU builds carry no
                # Vulkan: they start even where no vulkan-1.dll exists (old GPUs, VMs)
                candidates = (['windows-x64-cuda13', 'windows-x64-cuda12'] if self.device == devices['CUDA']['proc'] else []) + (['windows-x64-vulkan'] if gpu_wanted else []) + ['windows-x64-cpu-avx2', 'windows-x64-cpu-sse42']
            elif sys.platform == systems['WINDOWS'] and machine in ('arm64', 'aarch64'):
                # Windows arm64 (Snapdragon): own builds only, Vulkan on a GPU device (Adreno), then the dotprod CPU build,
                # then the ARMv8.0 one. An x64 Python under emulation reports AMD64 and takes the x64 packages above
                candidates = (['windows-arm64-vulkan'] if gpu_wanted else []) + ['windows-arm64-cpu-v82', 'windows-arm64-cpu']
            elif sys.platform == systems['MACOS']:
                # arm64: Metal build (the same archive runs --cpu). x86_64: Vulkan (MoltenVK) build on a GPU device
                candidates = ((['macos-arm64'] if gpu_wanted else []) + ['macos-arm64-cpu']) if machine == 'arm64' else ((['macos-x86_64-vulkan'] if gpu_wanted else []) + ['macos-x86_64'])
            else:
                candidates = []
            # CPU features the packages may need, with /proc/cpuinfo names on every OS (x86_64 emulated on arm64: SSE4.2)
            cpu_flags = get_cpu_flags()
            glibc = platform.libc_ver()
            glibc_version = tuple(int(x) for x in re.findall(r'\d+', glibc[1])[:2]) if glibc[0] == 'glibc' and glibc[1] else (0, 0)
            # a Vulkan package on a GPU device needs a Vulkan GPU, not only the loader ffmpeg brings in
            vulkan_skipped = gpu_wanted and any('vulkan' in k for k in candidates) and not has_vulkan_gpu()
            # a CUDA build below its sm_min aborts at the first kernel (CUDA 13: no Pascal), as in VoiceConversion.packages()
            cuda_caps = get_cuda_compute_caps() if any(packages.get(k, {}).get('sm_min') for k in candidates) else []
            cuda_cap = max(cuda_caps) if cuda_caps else None
            sm_skipped = [k for k in candidates if cuda_cap is not None and packages.get(k, {}).get('sm_min', 0) > cuda_cap]
            crashed = [k for k in dict.fromkeys(candidates) if Zonos3.gpu_crashes.get(k, 0) >= 2]
            machine_desc = f'{sys.platform} {machine}' + (f' JetPack {jetpack}' if jetpack else '') + (f' sm_{board_sm}' if board_sm else '') + (f' sm_{cuda_cap}' if sm_skipped else '') + (', no Vulkan GPU' if vulkan_skipped else '') + (f", {', '.join(crashed)} crashed twice" if crashed else '')
            usable = [
                k for k in dict.fromkeys(candidates)
                if k in packages and packages[k].get('enabled', True) and set(packages[k].get('cpu_flags', [])) <= cpu_flags
                and k not in crashed
                and k not in sm_skipped
                and not (vulkan_skipped and 'vulkan' in k)
                and glibc_version >= tuple(int(x) for x in packages[k].get('glibc_min', '0.0').split('.'))
            ]
            if not usable:
                error = legends['error_zonos2_no_package'].format(engine=tts_engine, machine=machine_desc)
                raise ValueError(error)
            if gpu_wanted:
                # a GPU device runs on a GPU package or not at all: first choice, then the other GPU packages if it
                # cannot start (no Vulkan loader, an old driver, a too old system library: CUDA 13 -> CUDA 12 -> Vulkan).
                # None for this machine, or none left after two crashes, stops the conversion instead of switching to a
                # CPU package (the user selects CPU for that)
                attempts = [k for k in usable if packages[k]['gpu']]
                if not attempts:
                    error = legends['error_zonos2_no_gpu_package'].format(engine=tts_engine, machine=machine_desc, device=self.session['device'].upper())
                    raise ValueError(error)
            else:
                attempts = [usable[0]]
            # --- GGUF weights through e2a's Hugging Face cache (tts_dir), byte progress in the terminal and the GUI ---
            # at the pinned revision: zonos3-server refuses GGUFs of another schema (Zyphra updates the repo in place)
            msg = legends['msg_zonos2_models'].format(engine=tts_engine, files=', '.join(os.path.basename(f) for f in model_cfg['files']))
            print(msg)
            if progress_bar is not None:
                progress_bar(0.0, desc=msg)
            self.model_path, self.zac_path, self.spk_path, self.steer_path = (hf_download(progress_bar, msg, repo_id=self.model_repo, filename=f, revision=settings['revision'], cache_dir=self.cache_dir) for f in (model_cfg['file'], settings['zac'], settings['spk'], settings['steer']))
            # the worker is stdlib only: e2a's own interpreter runs it, nothing from python_env is imported
            engine_dir = os.path.dirname(os.path.abspath(__file__))
            self.worker_script = os.path.join(engine_dir, 'workers', f'{tts_engine}_worker.py')
            # OMP_NUM_THREADS sizes e2a's own torch (conf.py, core.py): left out, the server sizes its own thread pool
            self.worker_env = {k: v for k, v in os.environ.items() if k not in ('PYTHONHOME', 'PYTHONPATH', 'PYTHONSTARTUP', '__PYVENV_LAUNCHER__', 'OMP_NUM_THREADS')}
            self.worker_env['PYTHONUNBUFFERED'] = '1'
            # CUDA packages that do not bundle cuBLAS / cudart find them in the NVIDIA pip packages e2a's own CUDA
            # PyTorch installed into python_env (site-packages/nvidia/<x>/lib, CUDA 13: nvidia/cu13/lib; Windows
            # also torch/lib), so a driver-only machine still runs on GPU. Sonames are per CUDA major (.so.12 / .so.13):
            # a package of another major skips these and uses a system CUDA, a bundled lib/ or falls back
            import importlib.util
            cuda_dirs = []
            for module, leaves in (('nvidia', ('lib', 'bin')), ('torch', ('',))):
                spec = importlib.util.find_spec(module)
                for root in (spec.submodule_search_locations or []) if spec else []:
                    for path in ([os.path.join(root, 'lib')] if module == 'torch' else [os.path.join(root, sub, leaf) for sub in sorted(os.listdir(root)) for leaf in leaves]):
                        if os.path.isdir(path) and any(n.lower().startswith(('libcudart', 'libcublas', 'cudart64', 'cublas64', 'cublaslt64')) for n in os.listdir(path)):
                            cuda_dirs.append(path)
            if cuda_dirs:
                var = 'PATH' if sys.platform == systems['WINDOWS'] else 'LD_LIBRARY_PATH'
                self.worker_env[var] = os.pathsep.join([p for p in self.worker_env.get(var, '').split(os.pathsep) if p] + cuda_dirs)
            for attempt, self.package_name in enumerate(attempts):
                package = packages[self.package_name]
                if package.get('macos_min'):
                    mac_major = int((platform.mac_ver()[0] or '0').split('.')[0])
                    if mac_major < package['macos_min']:
                        # too old a macOS for this package: the next one may start, the error only when none is left
                        if attempt + 1 < len(attempts):
                            continue
                        error = legends['error_zonos2_macos_min'].format(engine=tts_engine, min=package['macos_min'], version=platform.mac_ver()[0])
                        raise ValueError(error)
                # Metal / Vulkan / CUDA builds run --gpu only when e2a's device is a GPU (cpu keeps --cpu)
                self.backend = 'gpu' if package['gpu'] and gpu_wanted else 'cpu'
                try:
                    package_dir = os.path.join(engine_dir, 'venvs', tts_engine, self.package_name)
                    marker_file = os.path.join(package_dir, '.e2a_installed.json')
                    # downloaded once: a package folder with its install record is used as it is from then on
                    # (the record is written only after a complete download and unpacking). A folder whose record
                    # names another URL (a package rebuilt for a new zonos3.cpp commit) is downloaded again
                    try:
                        with open(marker_file, 'r', encoding='utf-8') as f:
                            installed_url = json.load(f).get('url')
                    except Exception:
                        installed_url = None
                    if installed_url != package['url']:
                        msg = legends['msg_zonos2_downloading'].format(engine=tts_engine, package=self.package_name)
                        print(msg)
                        if progress_bar is not None:
                            progress_bar(0.0, desc=msg)
                        shutil.rmtree(package_dir, ignore_errors=True)
                        os.makedirs(package_dir, exist_ok=True)
                        archive = os.path.join(package_dir, os.path.basename(package['url']))
                        try:
                            # urllib: no quarantine flag on macOS, so the unsigned binaries start without a Gatekeeper prompt
                            with urllib.request.urlopen(package['url'], timeout=60) as r, open(archive, 'wb') as f:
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
                            error = legends['error_zonos2_download'].format(engine=tts_engine, package=self.package_name, error=e)
                            raise RuntimeError(error)
                        with open(marker_file, 'w', encoding='utf-8') as f:
                            json.dump({'url': package['url']}, f, indent=2)
                    # the server wherever it is in the archive (flat or with a top folder)
                    server_name = 'zonos3-server.exe' if sys.platform == systems['WINDOWS'] else 'zonos3-server'
                    self.server_bin = next((os.path.join(root, server_name) for root, _, files in os.walk(package_dir) if server_name in files), None)
                    if self.server_bin is None:
                        shutil.rmtree(package_dir, ignore_errors=True)
                        error = legends['error_zonos2_download'].format(engine=tts_engine, package=self.package_name, error=f'{server_name} not found in the package')
                        raise RuntimeError(error)
                    if sys.platform != systems['WINDOWS']:
                        os.chmod(self.server_bin, os.stat(self.server_bin).st_mode | 0o755)
                    # macOS Vulkan package: it carries its own loader and MoltenVK in lib/, point the loader at that
                    # MoltenVK (the system has no Vulkan driver list), unless the user set one
                    icd = os.path.join(os.path.dirname(self.server_bin), 'lib', 'MoltenVK_icd.json')
                    if os.path.isfile(icd) and not (os.environ.get('VK_DRIVER_FILES') or os.environ.get('VK_ICD_FILENAMES')):
                        self.worker_env['VK_DRIVER_FILES'] = icd
                        self.worker_env['VK_ICD_FILENAMES'] = icd
                    self.engine = self.load_engine()
                    break
                except Exception as e:
                    if attempt + 1 >= len(attempts):
                        if gpu_wanted:
                            # no GPU package left to try: stop, no switch to a CPU package
                            error = legends['error_zonos2_gpu_failed'].format(engine=tts_engine, package=self.package_name, error=e)
                            raise RuntimeError(error) from e
                        raise
                    bug_reporter.event(f'{self.package_name} failed to start: {e}')
                    msg = legends['msg_zonos2_gpu_failed'].format(engine=tts_engine, package=self.package_name, error=e)
                    if show_alert is not None:
                        show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
                    else:
                        print(msg)
        except Exception as e:
            error = f'__init__() error: {e}'
            raise ValueError(error)

    def load_engine(self)->Any:
        try:
            msg = legends['msg_loading_tts_model'].format(model=self.tts_key)
            print(msg)
            self.cleanup_memory()
            controls = json.dumps(default_engine_settings[self.session['tts_engine']]['controls'])
            cmd = [sys.executable, '-u', self.worker_script, '--server', self.server_bin, '--model', self.model_path, '--zac', self.zac_path, '--spk', self.spk_path, '--steer', self.steer_path, '--controls', controls, '--backend', self.backend, '--samplerate', str(self.params['samplerate'])]
            engine = loaded_tts.get(self.tts_key)
            if isinstance(engine, SubprocessPipe) and (engine.cmd != cmd or engine.process is None or engine.process.poll() is not None):
                # dead worker, or one serving another model/package/backend under this key
                loaded_tts.pop(self.tts_key, None)
                engine.stop()
                engine = None
            if not engine:
                msg = legends['msg_worker_starting'].format(engine=self.session['tts_engine'], model=os.path.basename(self.model_path), device=f'{self.package_name}, {self.backend}')
                print(msg)
                progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                if progress_bar is not None:
                    progress_bar(0.0, desc=msg)
                engine = SubprocessPipe(cmd, is_gui_process=self.session['is_gui_process'], total_duration=0, msg=msg, keep_alive=True, env=self.worker_env)
                if not engine.result:
                    error = legends['error_worker_failed'].format(engine=self.session['tts_engine'], error=engine.ready_info.get('error'))
                    raise RuntimeError(error)
                # always cached, whatever the free VRAM: the worker must stay reachable
                # by unload_tts_manager() / cleanup_models_cache(), which stop it.
                loaded_tts[self.tts_key] = engine
            self.params['samplerate'] = int(engine.ready_info.get('samplerate', self.params['samplerate']))
            msg = legends['msg_tts_loaded'].format(model=self.tts_key)
            print(msg)
            return engine
        except Exception as e:
            error = f'load_engine() error: {e}'
            raise RuntimeError(error) from e

    def convert(self, sentence_file:str, sentence:str, **kwargs)->tuple:
        part_file = f'{os.path.splitext(sentence_file)[0]}.{self.session["tts_engine"]}.wav'
        try:
            import torch
            import numpy as np
            import soundfile as sf
            from lib.classes.tts_engines.common.audio import trim_audio, is_audio_data_valid
            if self.engine:
                sentence_parts = self._split_sentence_on_sml(sentence)
                self.params['block_voice'] = kwargs.get('block_voice', self.session['voice'])
                if self.params.get('inline_voice'):
                    self.params['current_voice'] = self.params['inline_voice']
                else:
                    self.params['current_voice'], error = self._set_voice(self.params['block_voice'])
                    if self.params['current_voice'] is None and error is not None:
                        return False, error
                self.audio_segments = []
                for part in sentence_parts:
                    part = part.strip()
                    if not part:
                        continue
                    if SML_TAG_PATTERN.fullmatch(part):
                        success, error = self._convert_sml(part)
                        if not success:
                            return False, error
                        continue
                    if not any(c.isalnum() for c in part):
                        continue
                    else:
                        trim_audio_buffer = 0.002
                        # only the voice path crosses the pipe: the worker registers each voice file
                        # once with zonos3-server and keeps its speaker id.
                        # a part ending on a word (cut at max_chars or before an SML tag) is sent closed with a comma,
                        # as with ZONOS2: without punctuation the take can stop right on the word. Only the text sent to
                        # the model changes; the comma's pause is trimmed back below (trim_audio) since part itself
                        # still ends on a word
                        reply = self.engine.send({
                            'op': 'tts',
                            'text': f'{part},' if part[-1].isalnum() else part,
                            'language': self.language_code,
                            'voice': self.params['current_voice'],
                            'file': part_file,
                            **self.fine_tuned_params,
                            # inside [emotion:...]...[/emotion] the tag wins over the panel ([emotion:neutral] = {} = plain voice)
                            **({'emotion_enabled': True, 'emotion': self.params['inline_emotion']} if self.params.get('inline_emotion') is not None else {})
                        })
                        if not reply.get('ok') and reply.get('server_exited') and self.backend == 'gpu':
                            # the GPU server died mid-sentence (a driver abort): restart it once, drop the package on its
                            # second death, and redo the whole sentence with a fresh engine (__init__ picks the next GPU
                            # package, none left stops the conversion)
                            crashes = Zonos3.gpu_crashes[self.package_name] = Zonos3.gpu_crashes.get(self.package_name, 0) + 1
                            # the worker's error carries the request that died, the server's exit status and the lines it
                            # printed while serving, joined by ' | ' (load lines left out): _crash_cause() picks the cause
                            # (e.g. the Metal assertion), the exit status when it printed nothing
                            error = str(reply.get('error') or '')
                            bug_reporter.event(f'{self.package_name} died mid-sentence (crash {crashes}): {error}')
                            error = self._crash_cause(error)
                            msg = legends['msg_zonos2_gpu_restart' if crashes < 2 else 'msg_zonos2_gpu_dropped'].format(engine=self.session['tts_engine'], package=self.package_name, error=error)
                            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
                            if show_alert is not None:
                                show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
                            else:
                                print(msg)
                            loaded_tts.pop(self.tts_key, None)
                            self.engine.stop()
                            self.engine = None
                            self.__init__(self.session)
                            return self.convert(sentence_file, sentence, **kwargs)
                        if not reply.get('ok'):
                            # no retry: core.py unloads the engine, which stops the worker
                            error = f"convert() error: {reply.get('error')} segment: {part}"
                            print(error)
                            return False, error
                        audio_part, samplerate = sf.read(part_file, dtype='float32')
                        os.unlink(part_file)
                        if not is_audio_data_valid(audio_part):
                            error = 'audio_part not valid'
                            return False, error
                        self.params['samplerate'] = int(samplerate)
                        part_tensor = self._tensor_type(audio_part).reshape(1, -1)
                        if part_tensor.numel() == 0:
                            error = 'part_tensor not valid'
                            return False, error
                        if part[-1].isalnum() or part[-1] == '—':
                            part_tensor = trim_audio(part_tensor.squeeze(0), self.params['samplerate'], 0.001, trim_audio_buffer).unsqueeze(0)
                        self.audio_segments.append(part_tensor)
                        if not re.search(r'\w$', part, flags=re.UNICODE) and part[-1] != '—':
                            silence_time = int(np.random.uniform(0.3, 0.6) * 100) / 100
                            self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * silence_time)))
                if self.audio_segments:
                    segment_tensor = torch.cat(self.audio_segments, dim=-1)
                    if not self.audio_save(sentence_file, segment_tensor, self.params['samplerate']):
                        error = f'audio_save() error: cannot save {sentence_file}'
                        return False, error
                    self.audio_segments = []
                    if not os.path.exists(sentence_file):
                        error = legends['error_cannot_create'].format(file=sentence_file)
                        return False, error
                return True, None
            else:
                error = legends['error_tts_engine_load_failed'].format(engine=self.session['tts_engine'])
                return False, error
        except Exception as e:
            self.audio_segments = []
            return False, self.log_exception(f'{self.__class__.__name__}.convert()', e)
        finally:
            if os.path.exists(part_file):
                try:
                    os.unlink(part_file)
                except OSError:
                    pass

    def create_vtt(self, all_sentences:list)->bool:
        if self._build_vtt_file(all_sentences):
            return True
        return False
