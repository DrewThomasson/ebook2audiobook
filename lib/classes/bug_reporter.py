import os, sys, re, ssl, json, glob, time, errno, shlex, atexit, base64, shutil, signal, struct, getpass, hashlib, platform, threading, traceback, subprocess, sysconfig, faulthandler, urllib.request, urllib.error

from datetime import datetime, timezone
from importlib import metadata
from typing import Any

class BugReporter:
    packages = [
        'torch', 'torchaudio', 'torchcodec', 'torchcodec-xpu', 'torchvision', 'transformers', 'coqui-tts', 'gradio', 'numpy',
        'onnxruntime', 'onnxruntime-gpu', 'onnxruntime-openvino', 'onnxruntime-directml', 'stanza', 'pyannote-audio',
        'piper-tts', 'ptts', 'argostranslate'
    ]
    session_keys = ['script_mode', 'is_gui_process', 'ebook_mode', 'device', 'tts_engine', 'fine_tuned', 'language', 'translate', 'output_format', 'output_channel', 'free_vram_gb']
    redact_keys = ['ebook', 'ebook_src', 'filename_noext', 'final_name', 'audiobook', 'output_dir', 'custom_model', 'voice', 'abs_url', 'abs_api_token']
    # GPU runtime libraries torch / onnxruntime load, listed when installed (their pins drift independently of torch)
    native_re = re.compile(r'^(?:nvidia-(?:cudnn|cublas|cuda-runtime|cuda-nvrtc|nvjitlink)(?:-cu\d+)?|rocm-sdk-core|intel-sycl-rt)$')
    # a full commit id, sha1 or sha256 repository (see build_id())
    commit_re = re.compile(r'^(?:[0-9a-f]{40}|[0-9a-f]{64})$')
    # the repository this app comes from, owner/name as GitHub has it (see origin()): a clone of any other is a fork
    upstream_repo = 'drewthomasson/ebook2audiobook'
    # modified() files a report lists, the rest counted
    max_modified = 20
    # the top-level module of a frame in a site-packages / dist-packages folder (see unmet_requirement())
    site_top_re = re.compile(r'[\\/](?:site|dist)-packages[\\/]([^\\/]+)', re.IGNORECASE)
    env_keys = ['CUDA_VISIBLE_DEVICES', 'NVIDIA_VISIBLE_DEVICES', 'NVIDIA_DRIVER_CAPABILITIES', 'HIP_VISIBLE_DEVICES', 'ROCR_VISIBLE_DEVICES', 'HSA_OVERRIDE_GFX_VERSION', 'ZE_AFFINITY_MASK', 'ONEAPI_DEVICE_SELECTOR', 'LD_LIBRARY_PATH', 'LD_PRELOAD', 'HF_HUB_OFFLINE', 'TRANSFORMERS_OFFLINE']
    # GPU stack errors worth a self-test in a fresh process (plain "CUDA out of memory" is not: VRAM state says it all)
    gpu_error_re = re.compile(r'CUDNN_STATUS|CUBLAS_STATUS|CUFFT_|CUSOLVER_STATUS|CUDA error|CUDA driver|cuda runtime error|no kernel image|HIP error|hipError|MIOpen|miopenStatus|UR_RESULT_ERROR|PI_ERROR', re.IGNORECASE)
    # torch >= 2.9 built on CUDA >= 12.9 ends a CUDA error with what the driver logged during the failing call, after its
    # help line on the error code: the cause, which the first 200 characters cut off (crash report e2fbc2b6372990ff,
    # mem_get_info() "out of memory" ending on "The CUDA driver logged these messages,")
    cuda_driver_log_re = re.compile(r'The CUDA driver logged these messages[^\n]*\n(.*?)(?:\n[ \t]*\n|\Z)', re.DOTALL)
    # host RAM exhausted: torch's CPU allocator (Windows "not enough memory", Linux "can't allocate memory"), a C++
    # bad_alloc (MSVC words it "bad allocation"), ggml_init()'s context buffer in a native server (audio.cpp, zonos2:
    # "GGML_ASSERT(ctx->mem_buffer != NULL)", its malloc returned NULL). python / numpy MemoryError is matched by type
    host_oom_re = re.compile(r'DefaultCPUAllocator|std::bad_alloc|\bbad allocation\b|mem_buffer != NULL', re.IGNORECASE)
    # event() lines a report carries, the latest ones
    max_events = 8
    # note() lines in the native crash log, told apart from faulthandler's records by this prefix
    note_prefix = 'e2a note: '
    dll_error_re = re.compile(r'Error loading "([^"]+?\.(?:dll|pyd))"', re.IGNORECASE)
    pyd_error_re = re.compile(r'DLL load failed while importing (\w+)')
    # an extension module whose first init failed and was swallowed, imported again (numpy >= 2.4 on a CPU below its
    # x86-64-v2 baseline: crash report 6f6deab31c15347b): the first error is gone, the CPU says what it was
    reinit_error_re = re.compile(r'cannot load module more than once per process')
    # the VC++ runtime torch's DLLs link, reported by dll_probe() with the copy and version this process got
    vc_runtime_dlls = ('msvcp140.dll', 'vcruntime140.dll', 'vcruntime140_1.dll')
    selftest_timeout = 45
    # exit codes of a child killed by the same Ctrl+C: SIGINT (POSIX, raw and shell style), STATUS_CONTROL_C_EXIT (Windows)
    interrupt_codes = {-2, 130, 0xC000013A, -1073741510}
    # how long a live report waits for a Ctrl+C racing with it (see send())
    grace = 1.0
    # tiny workload run by gpu_selftest() in a fresh interpreter; prints one JSON line, one key per step
    selftest_code = '''
import json, sys
dev = sys.argv[1]
out = {}
def step(name:str, fn)->bool:
    try:
        value = fn()
        out[name] = 'ok' if value is None else value
        return True
    except BaseException as e:
        out[name] = f'FAIL {type(e).__name__}: {str(e).strip()[:300]}'
        return False
def context()->None:
    torch.zeros(1, device=dev).sum().item()
def device()->str:
    if dev == 'cuda':
        free, total = torch.cuda.mem_get_info()
        props = torch.cuda.get_device_properties(torch.cuda.current_device())
        arch = getattr(props, 'gcnArchName', '') if torch.version.hip else f'sm_{props.major}{props.minor}'
        return f'{props.name} {arch}, {free / 1024**3:.2f} of {total / 1024**3:.2f} GB free'
    return torch.xpu.get_device_name() if dev == 'xpu' else 'mps'
def matmul()->None:
    a = torch.randn(256, 256, device=dev)
    (a @ a).sum().item()
def conv1d()->None:
    torch.nn.functional.conv1d(torch.randn(1, 1, 24000, device=dev), torch.randn(1, 1, 64, device=dev)).sum().item()
def conv1d_no_cudnn()->None:
    torch.backends.cudnn.enabled = False
    conv1d()
if step('import', lambda: __import__('torch').__version__):
    import torch
    if step('context', context):
        step('device', device)
        if dev == 'cuda':
            step('cudnn', lambda: torch.backends.cudnn.version())
        step('matmul', matmul)
        if not step('conv1d', conv1d) and dev == 'cuda':
            step('conv1d_no_cudnn', conv1d_no_cudnn)
print(json.dumps(out))
'''
    max_per_run = 10
    max_traceback = 24000
    max_message = 2000
    timeout = 8

    def __init__(self):
        self.url = ''
        self.version = ''
        self.script_mode = ''
        self.app_root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
        self.voices_dir = ''
        self.fault_path = ''
        self.fault_file = None
        # startup facts every note() carries (the GPU probe verdict), see fact()
        self.facts = {}
        # failures survived before the reported one, see event()
        self.events = []
        self.system = None
        self.ctx = None
        self.rules = []
        self.redact = []
        self.sent = set()
        # module paths foreign_import() named already
        self.foreign = set()
        # (package, its version, the one needing more) unmet_requirement() named already
        self.unmet = set()
        # files edited_package() and edited_hook() named already
        self.edited = set()
        self.selftest = None
        self.interrupted = False
        self.exiting = False
        self.sigint_hook = None
        self.lock = threading.Lock()
        self.selftest_lock = threading.Lock()
        self.sys_hook = sys.excepthook
        self.thread_hook = threading.excepthook

    def install(self, url:str, version:str, script_mode:str, reports_dir:str, voices_dir:str, enabled:bool)->bool:
        url = (url or '').strip()
        # nothing from a fork (see origin()): its code is not upstream's, and every report mails the maintainer
        if not enabled or not url.startswith('https://') or self.origin() == 'fork':
            return False
        self.url = url
        self.version = version
        self.script_mode = script_mode
        self.voices_dir = os.path.abspath(voices_dir)
        flags = re.IGNORECASE if sys.platform == 'win32' else 0
        home = os.path.expanduser('~')
        # the app and home folders are matched whole as site-packages prefixes: they may hold spaces (C:\Users\First
        # Last), where the generic part stops, and the start of the folder (a first name) stayed in the report
        prefixes = sorted({v for p in (self.app_root, home) if len(p) >= 4 for v in (p, p.replace('\\', '/'), p.replace('/', '\\'))}, key=len, reverse=True)
        known = ''.join(f'{re.escape(p)}|' for p in prefixes)
        self.rules = [(re.compile(r'(?:' + known + r'(?:[A-Za-z]:)?)[^\s"\'<>|]*?[\\/](?:site|dist)-packages(?=[\\/])', flags), '<site>')]
        for path, label in sorted([(self.app_root, '<e2a>'), (home, '~')], key=lambda p: len(p[0]), reverse=True):
            for variant in {path, path.replace('\\', '/'), path.replace('/', '\\')} if len(path) >= 4 else []:
                self.rules.append((re.compile(re.escape(variant) + r'(?=[\\/\s"\':,)\]]|$)', flags), label))
        try:
            user = getpass.getuser()
        except Exception:
            user = os.path.basename(home)
        # the profile folder's own name too: on Windows it can differ from the account name getuser() returns
        for name in sorted({user, os.path.basename(home)}, key=len, reverse=True):
            if len(name) >= 3 and name.lower() not in ['root', 'user', 'admin', 'app', 'nobody', 'runner']:
                self.rules.append((re.compile(r'(?<![\w])' + re.escape(name) + r'(?![\w])', flags), '<user>'))
        self.rules += [
            (re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b'), '<email>'),
            (re.compile(r'hf_[A-Za-z0-9]{20,}'), '<token>'),
            (re.compile(r'(?i)\b(token|api[_-]?key|secret|password|authorization)\b(["\']?\s*[:=]\s*["\']?)([^\s"\',;]+)'), r'\1\2<redacted>'),
            # not glued to '-', '.' or a word char: a dotted version such as the WSL kernel in
            # Linux-5.15.167.4-microsoft-standard-WSL2 is not an address (a trailing sentence dot is fine)
            (re.compile(r'(?<![\w.-])(?!127\.0\.0\.1\b|0\.0\.0\.0\b)(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?!\.?[\w-])'), '<ip>')
        ]
        sys.excepthook = self.on_uncaught
        threading.excepthook = self.on_thread
        try:
            import psutil
        except Exception:
            psutil = None
        os.makedirs(reports_dir, exist_ok=True)
        for path in glob.glob(os.path.join(reports_dir, 'faulthandler-*.log')):
            try:
                if psutil is not None and psutil.pid_exists(int(os.path.basename(path)[13:-4])):
                    continue
                created = datetime.fromtimestamp(os.path.getmtime(path), timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                with open(path, 'r', encoding='utf-8', errors='replace') as f:
                    dump = f.read().strip()
                # faulthandler appends one record per exception it sees, on Windows first-chance ones the process
                # survived too. The last record is what the process died on: Ctrl+C (0xC000013A) is the user quitting.
                # 0xC0000139 (entry point not found) is raised and handled inside LoadLibrary, Python gets an OSError
                # (a torchcodec built for another torch, caught by pyannote). note() lines: the last one before a record
                # says what was running, one after it that the process went on (the window closed later, not a crash)
                records, last_note = [], None
                for line in dump.splitlines():
                    if line.startswith(self.note_prefix):
                        last_note = line[len(self.note_prefix):].strip()
                        if records:
                            records[-1]['survived'] = True
                    elif re.match(r'Windows fatal exception:|Fatal Python error:', line):
                        records.append(dict(lines=[line], note=last_note, survived=False))
                    elif records:
                        records[-1]['lines'].append(line)
                if records and '0xc000013a' in records[-1]['lines'][0].lower():
                    records = []
                records = [r for r in records if '0xc0000139' not in r['lines'][0].lower()]
                if not records or records[-1]['survived']:
                    os.remove(path)
                    continue
                dump = '\n'.join(records[-1]['lines']).strip()
                note = records[-1]['note']
            except Exception:
                continue
            title = dump.splitlines()[0].strip()
            # one block per thread: faulthandler marks the crashing one 'Current thread' only when it runs Python code
            frame_re = r'File "([^"]+)", line (\d+) in (\S+)'
            blocks = re.split(r'\n\s*\n', dump)
            current = next((b for b in blocks if b.lstrip().startswith('Current thread')), None)
            if current is not None:
                frames = re.findall(frame_re, current)
                sig = [f'{os.path.basename(f)}:{n}' for f, _, n in frames]
                location = f'{os.path.basename(frames[0][0])}:{frames[0][1]} {frames[0][2]}' if frames else None
            else:
                # crash in a native thread (torch/OpenMP/driver worker) that has no Python frame of its own: sign it
                # with what each Python thread was running instead of blaming the first thread listed
                tops = [re.search(frame_re, b) for b in blocks if b.lstrip().startswith('Thread 0x')]
                sig = sorted({f'{os.path.basename(m.group(1))}:{m.group(3)}' for m in tops if m})
                location = 'non-Python thread'
            payload = dict(
                app='ebook2audiobook', version=self.version, kind='native', created=created,
                fingerprint=hashlib.sha1('|'.join([title] + sig).encode('utf-8')).hexdigest()[:16],
                where=note, location=location,
                error_type=title.split(':')[-1].strip(), error_message=title, root_type=None, root_message=None,
                traceback=dump[:self.max_traceback], session={}
            )
            threading.Thread(target=self.send_native, args=(payload, path, title, sig, current is None), name='e2a-bug-report').start()
        try:
            self.fault_path = os.path.join(reports_dir, f'faulthandler-{os.getpid()}.log')
            self.fault_file = open(self.fault_path, 'w', encoding='utf-8')
            faulthandler.enable(file=self.fault_file, all_threads=True)
            atexit.register(self.on_exit)
        except Exception:
            pass
        # Ctrl+C and a normal quit report nothing: chain the SIGINT handler (the app's KeyboardInterrupt flow is
        # unchanged), and hook the end of the main thread, which runs before threads are joined and atexit handlers
        try:
            prev = signal.getsignal(signal.SIGINT)
            if callable(prev):
                self.sigint_hook = prev
                signal.signal(signal.SIGINT, self.on_sigint)
        except Exception:
            pass
        try:
            getattr(threading, '_register_atexit', atexit.register)(self.on_shutdown)
        except Exception:
            pass
        from lib.lang import legends
        msg = legends['msg_crash_reports_on']
        print(msg)
        return True

    def sig_type(self, exc:BaseException)->str:
        # an OSError's Windows error code is part of what failed: raised at the same line, WinError 126 (a DLL missing)
        # and WinError 1114 (a DLL failing its initialization) are different bugs, both filed as crash report
        # d5c773c53f18e682 while only the type and the frames made the fingerprint
        winerror = getattr(exc, 'winerror', None) if isinstance(exc, OSError) else None
        return f'{type(exc).__qualname__}[{winerror}]' if winerror else type(exc).__qualname__

    def report(self, where:str|None=None, session:Any=None, exc_info:tuple|None=None, kind:str='exception', wait:bool=False)->None:
        exc_type, exc, tb = exc_info if exc_info else sys.exc_info()
        if not self.url or not isinstance(exc, Exception) or exc_type.__module__ == 'gradio.exceptions' or getattr(exc, '_e2a_reported', False):
            return
        if self.quitting(exc) or self.disk_full(exc) or self.app_control_blocked(exc) or self.hf_offline(exc) or self.foreign_import(exc) or self.unmet_requirement(exc) or self.edited_package(exc) or self.edited_hook(exc):
            return
        try:
            exc._e2a_reported = True
        except Exception:
            pass
        try:
            if not session and tb is not None:
                caller = tb.tb_frame.f_locals
                session = caller.get('session') if hasattr(caller.get('session'), 'get') else getattr(caller.get('self'), 'session', None)
            chain, cur = [], exc
            while cur is not None and len(chain) < 8 and all(cur is not c for c in chain):
                chain.append(cur)
                cur = cur.__cause__ or (None if cur.__suppress_context__ else cur.__context__)
            root = chain[-1]
            frames = traceback.extract_tb(tb)
            root_frames = frames if root is exc else traceback.extract_tb(root.__traceback__)
            sig = [self.sig_type(exc)] + [f'{os.path.basename(f.filename)}:{f.name}' for f in frames]
            if root is not exc:
                sig += [self.sig_type(root)] + [f'{os.path.basename(f.filename)}:{f.name}' for f in root_frames]
            fingerprint = hashlib.sha1('|'.join(sig).encode('utf-8')).hexdigest()[:16]
            with self.lock:
                if fingerprint in self.sent or len(self.sent) >= self.max_per_run:
                    return
                self.sent.add(fingerprint)
            info = {}
            if session and hasattr(session, 'get') and session.get('id'):
                info = {k: session.get(k) for k in self.session_keys if session.get(k) is None or isinstance(session.get(k), (str, int, float, bool))}
                voice = session.get('voice')
                voice_path = os.path.abspath(voice) if isinstance(voice, str) else ''
                try:
                    builtin = bool(voice_path) and os.path.commonpath((voice_path, self.voices_dir)) == self.voices_dir
                except ValueError:
                    builtin = False
                info['voice'] = os.path.relpath(voice_path, self.voices_dir) if builtin else '<custom>' if voice not in [None, '', 'None'] else None
                info['custom_model'] = bool(session.get('custom_model'))
                ebook = session.get('ebook') or session.get('ebook_src')
                info['ebook_ext'] = os.path.splitext(ebook)[1].lower() if isinstance(ebook, str) else None
                meta = session.get('metadata') or {}
                with self.lock:
                    for value in [session.get(k) for k in self.redact_keys if not (k == 'voice' and builtin)] + [meta.get('title'), meta.get('creator')]:
                        if isinstance(value, str) and value.strip() not in ['', 'None']:
                            for v in [value, os.path.basename(value), os.path.splitext(os.path.basename(value))[0]]:
                                if len(v) >= 6 and v not in self.redact:
                                    self.redact.append(v)
                    self.redact = sorted(self.redact[-64:], key=len, reverse=True)
            text = ''.join(traceback.format_exception(exc_type, exc, tb))
            if len(text) > self.max_traceback:
                text = f'{text[:self.max_traceback // 2]}\n... [truncated] ...\n{text[-self.max_traceback // 2:]}'
            last = root_frames[-1] if root_frames else None
            payload = dict(
                app='ebook2audiobook', version=self.version, kind=kind, created=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                fingerprint=fingerprint, where=where, location=f'{os.path.basename(last.filename)}:{last.lineno} {last.name}' if last else None,
                error_type=exc_type.__qualname__, error_message=str(exc)[:self.max_message],
                root_type=type(root).__qualname__, root_message=str(root)[:self.max_message],
                traceback=text, session=info
            )
            # read on the crashing thread, before the caller's cleanup frees VRAM; the slow probes run in send()
            try:
                runtime = self.gpu_state(info.get('device'))
            except Exception as e:
                runtime = dict(error=f'{type(e).__name__}: {str(e)[:200]}')
            # here too, not in send(): the caller unloads the engine right after, which stops its workers
            if any(isinstance(e, MemoryError) or self.host_oom_re.search(str(e)) for e in chain):
                runtime['ram'] = self.ram_state()
            with self.lock:
                events = list(self.events)
            if events:
                runtime['events'] = events
            if runtime:
                payload['runtime'] = runtime
            if wait:
                self.send(payload)
            else:
                threading.Thread(target=self.send, args=(payload,), name='e2a-bug-report').start()
        except Exception:
            pass
        finally:
            del exc, tb

    def scrub(self, value:Any)->Any:
        if isinstance(value, dict):
            return {k: self.scrub(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [self.scrub(v) for v in value]
        if not isinstance(value, str):
            return value
        value = self.rules[0][0].sub(self.rules[0][1], value)
        for v in list(self.redact):
            value = value.replace(v, '<private>')
        for pattern, new in self.rules[1:]:
            value = pattern.sub(new, value)
        return value

    def read_device_info(self)->dict:
        try:
            with open(os.path.join(self.app_root, '.device_info.json'), 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {}

    def build_id(self)->str|None:
        # the commit this app runs, short as in the docker image tags: VERSION.txt moves with releases only, every
        # commit pushed in between carries the same version, and a report of an already fixed bug could not tell a
        # build without the fix from one where the fix failed (bug 976b42dd9492ac2a: gradio http_server ImportError
        # from 26.12.1 builds with and without it). A git clone: read from .git without the git binary (often missing
        # on Windows). Otherwise from .git_archival.txt, which git archive fills in (export-subst: GitHub's zip and
        # tarball downloads) and the docker workflow writes (the docker context leaves .git out)
        try:
            git_dir, common_dir = self.git_dirs()
            if git_dir:
                with open(os.path.join(git_dir, 'HEAD'), 'r', encoding='utf-8') as f:
                    head = f.read().strip()
                if not head.startswith('ref:'):
                    # detached HEAD
                    return head[:9] if self.commit_re.match(head) else None
                ref = head[len('ref:'):].strip()
                branch = ref[len('refs/heads/'):] if ref.startswith('refs/heads/') else ref
                sha = None
                ref_file = os.path.join(common_dir, *ref.split('/'))
                if os.path.isfile(ref_file):
                    with open(ref_file, 'r', encoding='utf-8') as f:
                        sha = f.read().strip()
                elif os.path.isfile(os.path.join(common_dir, 'packed-refs')):
                    # the refs git gc packed: '<sha> <ref>' lines
                    with open(os.path.join(common_dir, 'packed-refs'), 'r', encoding='utf-8') as f:
                        for line in f:
                            parts = line.split()
                            if len(parts) == 2 and parts[1] == ref:
                                sha = parts[0]
                                break
                # none on a branch without a commit yet
                return f'{branch}@{sha[:9]}' if sha and self.commit_re.match(sha) else None
        except Exception:
            pass
        try:
            with open(os.path.join(self.app_root, '.git_archival.txt'), 'r', encoding='utf-8') as f:
                for line in f:
                    key, _, value = line.partition(':')
                    if key.strip() == 'node':
                        value = value.strip()
                        # still $Format:%H$ when the files did not come through git archive (a pip install)
                        return value[:9] if self.commit_re.match(value) else None
        except Exception:
            pass
        return None

    def git_dirs(self)->tuple:
        # the git dir of this clone (HEAD, index) and the common dir holding its refs and config, (None, None) out of a
        # clone. A worktree or a submodule: .git is a file naming the real git dir, and a worktree keeps the branches
        # and the config in the git dir its commondir names
        git_dir = os.path.join(self.app_root, '.git')
        if os.path.isfile(git_dir):
            with open(git_dir, 'r', encoding='utf-8') as f:
                gitdir = f.read().strip()
            git_dir = os.path.join(self.app_root, gitdir[len('gitdir:'):].strip()) if gitdir.startswith('gitdir:') else None
        if not git_dir or not os.path.isfile(os.path.join(git_dir, 'HEAD')):
            return None, None
        common_dir = git_dir
        if os.path.isfile(os.path.join(git_dir, 'commondir')):
            with open(os.path.join(git_dir, 'commondir'), 'r', encoding='utf-8') as f:
                common_dir = os.path.join(git_dir, f.read().strip())
        return git_dir, common_dir

    def git_config(self, common_dir:str)->dict:
        # the clone's config as {'section.subsection.key': value}, read without the git binary (see build_id()): git's
        # own syntax, tab indented keys, quoted subsections ([remote "origin"]), a repeated key's last value wins
        config = {}
        section = ''
        with open(os.path.join(common_dir, 'config'), 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                line = line.strip()
                if not line or line[0] in '#;':
                    continue
                header = re.match(r'\[\s*([\w.-]+)(?:\s+"((?:[^"\\]|\\.)*)")?\s*\]', line)
                if header:
                    section = header.group(1).lower() if header.group(2) is None else f'{header.group(1).lower()}.{header.group(2)}'
                    continue
                key, _, value = line.partition('=')
                config[f'{section}.{key.strip().lower()}'] = value.strip().strip('"')
        return config

    def origin(self)->str|None:
        # where a clone pulls from, the remote its branch tracks (else origin): upstream, fork (another repository on
        # GitHub), mirror (another host: gitee, gitlab...) or local (a path, another clone on this machine). None out of
        # a clone (docker, zip download, pip). The fork's owner and the mirror's host stay out: a GitHub account names a
        # person, the report is anonymous. build_id() names the commit: a fork in step with upstream runs upstream's code
        try:
            git_dir, common_dir = self.git_dirs()
            if not git_dir:
                return None
            config = self.git_config(common_dir)
            with open(os.path.join(git_dir, 'HEAD'), 'r', encoding='utf-8') as f:
                ref = f.read().strip()[len('ref:'):].strip()
            branch = ref[len('refs/heads/'):] if ref.startswith('refs/heads/') else None
            remote = config.get(f'branch.{branch}.remote', 'origin') if branch else 'origin'
            url = (config.get(f'remote.{remote}.url') or config.get('remote.origin.url') or '').strip()
            if not url:
                return None
            if url.lower().startswith('file://'):
                return 'local'
            # scheme://[user[:token]@]host[:port]/owner/name, else scp-like [user@]host:owner/name with a host of 2
            # characters at least (C:\ and D:/ are Windows paths). No match: a path
            match = re.match(r'^[a-z][a-z0-9+.-]*://(?:[^@/]*@)?([^/:]*)(?::\d*)?(/.*)?$', url, re.IGNORECASE) or re.match(r'^(?:[^@/]*@)?([^/:\\]{2,}):(.*)$', url)
            if match is None:
                return 'local'
            host = match.group(1).lower()
            path = (match.group(2) or '').strip('/').lower()
            path = path[:-len('.git')] if path.endswith('.git') else path
            # github in the host: www.github.com, ssh.github.com and ~/.ssh/config aliases (github-work:owner/name)
            if 'github' not in host:
                return 'mirror'
            return 'upstream' if path == self.upstream_repo else 'fork'
        except Exception:
            return None

    def modified(self)->list|None:
        # the tracked python files changed in this clone, edited, deleted or left in a merge conflict: build_id() names
        # the commit, not the code that ran. Crash report c6ec3a36ed76b215: SyntaxError at utils.py line 961 on
        # main@5130b9c5e, whose utils.py compiles, the line edited in by hand. Read from .git/index without the git
        # binary (see build_id()): a file whose size and mtime match its entry is unchanged (git's own shortcut), any
        # other is hashed as a blob, its CRLF checkout (core.autocrlf on Windows) too. Only *.py: pip rewrote the
        # egg-info, tracked until 26.12.30. A file skip-worktree (sparse checkout) or assume-unchanged is not looked at.
        # Out of a clone: the official docker image's manifest (manifest_modified()), None without one
        try:
            git_dir, common_dir = self.git_dirs()
            if not git_dir:
                return self.manifest_modified()
            algo = 'sha256' if self.git_config(common_dir).get('extensions.objectformat', '').lower() == 'sha256' else 'sha1'
            hash_len = hashlib.new(algo).digest_size
            with open(os.path.join(git_dir, 'index'), 'rb') as f:
                data = f.read()
            if data[:4] != b'DIRC':
                return None
            version, count = struct.unpack('>II', data[4:12])
            if version not in [2, 3, 4]:
                return None
            # an entry: ctime, mtime, dev, ino, mode, uid, gid, size (32 bits each), object id, 16 bits of flags, then 16
            # bits of extended flags in v3+ when flags has 0x4000, then the path
            fixed = 40 + hash_len + 2
            changed, pos, path = set(), 12, b''
            for _ in range(count):
                mtime, = struct.unpack('>I', data[pos + 8:pos + 12])
                mode, = struct.unpack('>I', data[pos + 24:pos + 28])
                size, = struct.unpack('>I', data[pos + 36:pos + 40])
                oid = data[pos + 40:pos + 40 + hash_len]
                flags, = struct.unpack('>H', data[pos + fixed - 2:pos + fixed])
                start = pos + fixed
                extended = 0
                if version >= 3 and flags & 0x4000:
                    extended, = struct.unpack('>H', data[start:start + 2])
                    start += 2
                if version == 4:
                    # the previous path less N bytes (N an offset varint) plus this NUL-terminated suffix, no padding
                    byte = data[start]
                    start += 1
                    strip = byte & 0x7f
                    while byte & 0x80:
                        byte = data[start]
                        start += 1
                        strip = ((strip + 1) << 7) + (byte & 0x7f)
                    end = data.index(b'\0', start)
                    path = path[:len(path) - strip] + data[start:end]
                    pos = end + 1
                else:
                    # NUL padded to a multiple of 8 bytes from the entry start, one NUL at least
                    end = data.index(b'\0', start)
                    path = data[start:end]
                    pos += (end - pos + 8) & ~7
                name = path.decode('utf-8', errors='replace')
                # 0x8000 assume-unchanged, extended 0x4000 skip-worktree and 0x2000 intent-to-add; regular files only
                if not name.endswith('.py') or flags & 0x8000 or extended & 0x6000 or mode & 0o170000 != 0o100000:
                    continue
                # stage 1 to 3: a merge conflict
                if (flags >> 12) & 3:
                    changed.add(name)
                    continue
                file = os.path.join(self.app_root, *name.split('/'))
                try:
                    st = os.lstat(file)
                    if st.st_size & 0xffffffff == size and int(st.st_mtime) == mtime:
                        continue
                    with open(file, 'rb') as f:
                        content = f.read()
                except OSError:
                    changed.add(name)
                    continue
                if self.blob_differs(content, algo, oid):
                    changed.add(name)
            return self.listed(changed)
        except Exception:
            return None

    def manifest_modified(self)->list|None:
        # the tracked python files changed in the official docker image, which has no .git (the docker context leaves it
        # out): Docker-Build.yml writes the commit's blob ids to .git_ls_files.txt (git ls-files -s), next to
        # .git_archival.txt. Crash report 959fd2ffc02828be: gr.File(info=...) at lib/gradio.py line 195 on 2141366fa,
        # whose line has no info=, reading 2 legends no commit ever had, sent with modified: -. Every file is hashed (no
        # index, no size and mtime to trust). A file missing is left out: .dockerignore keeps tools/ out of the image.
        # Only the workflow writes the manifest, from its clean checkout, never the Dockerfile: a docker build of a tree
        # edited beforehand would take the edits as its baseline. A build without it (a local one) stays None
        try:
            with open(os.path.join(self.app_root, '.git_ls_files.txt'), 'r', encoding='utf-8') as f:
                lines = f.read().splitlines()
        except OSError:
            return None
        changed = set()
        for line in lines:
            # '<mode> <object id> <stage>\t<path>', a path git had to quote ("...") left out
            info, _, name = line.partition('\t')
            parts = info.split()
            if len(parts) != 3 or parts[0] not in ['100644', '100755'] or parts[2] != '0' or not name.endswith('.py') or name.startswith('"'):
                continue
            try:
                oid = bytes.fromhex(parts[1])
            except ValueError:
                continue
            algo = 'sha256' if len(oid) == 32 else 'sha1'
            try:
                with open(os.path.join(self.app_root, *name.split('/')), 'rb') as f:
                    content = f.read()
            except FileNotFoundError:
                continue
            except OSError:
                changed.add(name)
                continue
            if self.blob_differs(content, algo, oid):
                changed.add(name)
        return self.listed(changed)

    def blob_differs(self, content:bytes, algo:str, oid:bytes)->bool:
        # the file's content is not the git blob oid, as checked out or with its CRLF line ends (core.autocrlf on Windows)
        return all(hashlib.new(algo, b'blob %d\0' % len(c) + c).digest() != oid for c in {content, content.replace(b'\r\n', b'\n')})

    def listed(self, changed:set)->list:
        # modified()'s files sorted, the first max_modified, the rest counted
        changed = sorted(changed)
        return changed[:self.max_modified] + ([f'... {len(changed) - self.max_modified} more'] if len(changed) > self.max_modified else [])

    def package_versions(self)->dict:
        packages = {}
        for name in self.packages:
            try:
                packages[name] = metadata.version(name)
            except Exception:
                pass
        try:
            for dist in metadata.distributions():
                name = re.sub(r'[-_.]+', '-', (dist.metadata['Name'] or '').lower())
                if self.native_re.match(name):
                    packages[name] = dist.version
        except Exception:
            pass
        return packages

    def system_info(self)->dict:
        if self.system is None:
            ram_gb = None
            try:
                import psutil
                ram_gb = round(psutil.virtual_memory().total / 1024**3, 1)
            except Exception:
                pass
            self.system = dict(
                platform=platform.platform(), machine=platform.machine(), python=platform.python_version(),
                build=self.build_id(), origin=self.origin(), modified=self.modified(), script_mode=self.script_mode,
                in_docker=os.environ.get('IN_DOCKER') == '1' or os.path.exists('/.dockerenv'),
                cpu_count=os.cpu_count(), ram_gb=ram_gb, device_info={}, gpus=self.gpu_list(),
                env={k: os.environ[k] for k in self.env_keys if os.environ.get(k)}, packages={}
            )
        # read again at every report: the first call is often install()'s thread sending an earlier run's native crash
        # log, before check_device_info() rewrites .device_info.json and before the device step and
        # install_python_packages() install or swap packages. Cached from there, a later report of the same process
        # listed the env as it was before that start's installs (crash report fde84426e3e1c1ec: argostranslate, gradio
        # and numpy without a version, lib.core had already imported gradio). A new dict: a report thread may hold the last one
        self.system = dict(self.system, device_info=self.read_device_info(), packages=self.package_versions())
        return self.system

    def gpu_list(self)->list:
        # the GPUs the OS sees, whatever torch thinks. Windows: name and driver version. Linux: vendor, PCI id and
        # kernel driver (nvidia-smi adds the NVIDIA driver version at crash time)
        gpus = []
        try:
            if sys.platform == 'win32':
                cmd = ['powershell', '-NoProfile', '-NonInteractive', '-Command', "Get-CimInstance Win32_VideoController | ForEach-Object { [string]$_.PNPDeviceID + '|' + $_.Name + ' | driver ' + $_.DriverVersion }"]
                out = subprocess.run(cmd, capture_output=True, text=True, errors='replace', timeout=20).stdout
                adapters = [line.strip().partition('|')[::2] for line in out.splitlines() if line.strip()]
                # a GPU sits on PCI, a GPU without its driver too ("Microsoft Basic Display Adapter", worth seeing).
                # Remote desktop and virtual display drivers (OrayIddDriver, RayLink, Parsec, RDP, Virtual Display
                # Driver...) are ROOT\, SWD\, USB\ or VMBUS\ devices: left out, unless the machine has nothing else (a VM)
                gpus = [desc.strip() for pnp, desc in adapters if pnp.upper().startswith('PCI\\')] or [desc.strip() for pnp, desc in adapters]
            elif sys.platform.startswith('linux'):
                vendors = {'0x10de': 'NVIDIA', '0x1002': 'AMD', '0x8086': 'Intel'}
                for card in sorted(glob.glob('/sys/class/drm/card*')):
                    if not re.fullmatch(r'card\d+', os.path.basename(card)):
                        continue
                    def read(name:str)->str:
                        try:
                            with open(os.path.join(card, 'device', name), 'r') as f:
                                return f.read().strip()
                        except OSError:
                            return '?'
                    vendor = read('vendor')
                    driver = os.path.basename(os.path.realpath(os.path.join(card, 'device', 'driver')))
                    gpus.append(f"{vendors.get(vendor, vendor)} {vendor[2:]}:{read('device')[2:]} | driver {driver}")
        except Exception as e:
            gpus.append(f'{type(e).__name__}: {str(e)[:200]}')
        return gpus[:8]

    def gpu_state(self, device:str|None)->dict:
        # crash-time view of the torch already loaded here. Never imports torch nor creates a GPU context:
        # a torch that cannot import is one of the crashes this has to report
        torch = sys.modules.get('torch')
        state = {}
        if torch is None:
            return state
        def grab(key:str, fn)->None:
            try:
                value = fn()
                if value is not None:
                    state[key] = value
            except Exception as e:
                text = str(e).strip()
                driver_log = self.cuda_driver_log_re.search(text)
                if driver_log and driver_log.group(1).strip():
                    # the error line and the driver's own words, torch's help lines between them left out
                    text = f"{text.splitlines()[0][:200]} | driver: {' '.join(driver_log.group(1).split())}"
                    state[key] = f'{type(e).__name__}: {text[:800]}'
                else:
                    state[key] = f'{type(e).__name__}: {text[:200]}'
        def gb(n:int)->float:
            return round(n / 1024**3, 2)
        grab('cudnn', lambda: torch.backends.cudnn.version())
        cuda = getattr(torch, 'cuda', None)
        if cuda is not None and cuda.is_initialized():
            def cuda_device()->str:
                props = cuda.get_device_properties(cuda.current_device())
                arch = getattr(props, 'gcnArchName', '') if getattr(torch.version, 'hip', None) else f'sm_{props.major}{props.minor}'
                return f'{props.name} {arch} ({cuda.current_device() + 1} of {cuda.device_count()})'
            grab('device', cuda_device)
            grab('vram_free_total_gb', lambda: [gb(n) for n in cuda.mem_get_info()])
            grab('torch_alloc_reserved_peak_gb', lambda: [gb(cuda.memory_allocated()), gb(cuda.memory_reserved()), gb(cuda.max_memory_allocated())])
        xpu = getattr(torch, 'xpu', None)
        if xpu is not None and getattr(xpu, 'is_initialized', lambda: False)():
            grab('device', lambda: xpu.get_device_name())
            grab('torch_alloc_reserved_peak_gb', lambda: [gb(xpu.memory_allocated()), gb(xpu.memory_reserved()), gb(xpu.max_memory_allocated())])
        if device == 'mps' and getattr(torch, 'mps', None) is not None:
            grab('mps_alloc_driver_gb', lambda: [gb(torch.mps.current_allocated_memory()), gb(torch.mps.driver_allocated_memory())])
        return state

    def note(self, text:str, ram:bool=False)->None:
        # one line in the native crash log, read back only when the process dies: what was running (the engine loading)
        # and with ram=True the memory left then, which faulthandler's dump does not say. A note written after one of
        # its records means the process went on: that exception was a first-chance one it survived
        if self.fault_file is None or self.fault_file.closed:
            return
        try:
            if ram:
                text = f"{text} | ram {json.dumps(self.ram_state(), separators=(',', ':'))}"
            for key, value in self.facts.items():
                text = f'{text} | {key} {value}'
            with self.lock:
                # flushed at once: faulthandler writes to the same descriptor, past what is already there
                self.fault_file.write(f"{self.note_prefix}{text.replace(chr(10), ' ')}\n")
                self.fault_file.flush()
        except Exception:
            pass

    def event(self, text:str)->None:
        # a failure the process went on after, which a later report would not show: a native GPU package that could not
        # start or died mid-sentence before the next one was tried (crash report 3548dba2432446c8 showed only the last
        # package, the CUDA ones that failed before it were left out). Kept in English, the user's alert is localized
        line = f"{datetime.now(timezone.utc).strftime('%H:%M:%S')} {text.replace(chr(10), ' ')}"[:self.max_message]
        with self.lock:
            self.events = self.events[-(self.max_events - 1):] + [line]

    def fact(self, key:str, value:str)->None:
        # a startup fact every later note() carries (the GPU probe verdict, whether the XPU guard is on): a native crash
        # reaches the report through the last note written before it only, and the env the next launch reports is its own
        self.facts[key] = value.replace(chr(10), ' ')

    def ram_state(self)->dict:
        # host RAM at a failed CPU allocation: the system's, the commit limit (Windows refuses an allocation once RAM +
        # pagefile are committed, even with RAM shown free) and e2a's share with its workers (voice conversion server,
        # engine venv workers), to tell a leak in e2a from a machine short of RAM. Other programs are not named
        state = {}
        def gb(n:int)->float:
            return round(n / 1024**3, 2)
        try:
            import psutil
            vm = psutil.virtual_memory()
            state['available_total_gb'] = [gb(vm.available), gb(vm.total)]
            if sys.platform == 'win32':
                import ctypes
                class MemoryStatusEx(ctypes.Structure):
                    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + [(name, ctypes.c_ulonglong) for name in ('ullTotalPhys', 'ullAvailPhys', 'ullTotalPageFile', 'ullAvailPageFile', 'ullTotalVirtual', 'ullAvailVirtual', 'ullAvailExtendedVirtual')]
                status = MemoryStatusEx()
                status.dwLength = ctypes.sizeof(MemoryStatusEx)
                if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                    state['commit_available_limit_gb'] = [gb(status.ullAvailPageFile), gb(status.ullTotalPageFile)]
            else:
                swap = psutil.swap_memory()
                state['swap_free_total_gb'] = [gb(swap.free), gb(swap.total)]
            def usage(proc:Any)->int:
                mem = proc.memory_info()
                # Windows: private bytes are what the commit limit counts
                return getattr(mem, 'private', 0) or mem.rss
            proc = psutil.Process()
            own = usage(proc)
            workers = []
            for child in proc.children(recursive=True):
                try:
                    script = next((os.path.basename(arg) for arg in child.cmdline()[1:] if arg.endswith('.py')), '')
                    workers.append((usage(child), f'{child.name()} {script}'.strip()))
                except psutil.Error:
                    pass
            workers.sort(reverse=True)
            state['e2a_gb'] = gb(own)
            state['workers_gb'] = [f'{name}: {gb(n)}' for n, name in workers[:8]]
            state['e2a_total_gb'] = gb(own + sum(n for n, _ in workers))
        except Exception as e:
            state['error'] = f'{type(e).__name__}: {str(e)[:200]}'
        return state

    def runtime_info(self, payload:dict)->dict:
        # crash-time diagnostics, gathered off the crashing thread: what a remote machine cannot be asked afterwards
        runtime = payload.pop('runtime', None) or {}
        text = f"{payload.get('error_message') or ''}\n{payload.get('root_message') or ''}"
        smi = self.smi_state()
        if smi:
            runtime['nvidia_smi'] = smi
        if sys.platform == 'win32':
            target = self.dll_target(text, payload.get('traceback') or '')
            if target:
                runtime['dll_probe'] = self.dll_probe(target)
            elif self.reinit_error_re.search(text):
                runtime['cpu'] = self.cpu_features()
        if self.gpu_error_re.search(text):
            runtime['gpu_selftest'] = self.gpu_selftest(payload)
        return runtime

    def smi_state(self)->dict:
        # every process' VRAM, not only torch's, and the driver version: on NVIDIA the first suspects of a GPU crash
        exe = shutil.which('nvidia-smi')
        if not exe:
            return {}
        def query(arg:str)->list:
            res = subprocess.run([exe, arg, '--format=csv,noheader,nounits'], capture_output=True, text=True, errors='replace', timeout=10)
            return [[p.strip() for p in line.split(',')] for line in res.stdout.strip().splitlines()] if res.returncode == 0 else []
        state = {}
        try:
            fields = '--query-gpu=name,driver_version,memory.used,memory.total,utilization.gpu'
            rows = query(f'{fields},compute_cap') or query(fields)
            state['gpus'] = [f'{r[0]} | driver {r[1]} | {r[2]}/{r[3]} MiB used | {r[4]}% busy' + (f' | cc {r[5]}' if len(r) > 5 else '') for r in rows if len(r) >= 5][:8]
            apps = [r[1] for r in query('--query-compute-apps=pid,used_memory') if len(r) >= 2]
            if apps:
                state['compute_apps'] = f'{len(apps)} process(es), {sum(int(a) for a in apps if a.isdigit())} MiB'
        except Exception as e:
            state['error'] = f'{type(e).__name__}: {str(e)[:200]}'
        return state

    def gpu_selftest(self, payload:dict)->dict|str:
        # the same tiny workload in a fresh interpreter. Passing there: the GPU stack is sound and the crash comes
        # from this process' state (VRAM, a sticky error). Failing there: driver, libraries or install. Runs once
        # per process, later reports reuse the result
        with self.selftest_lock:
            if self.selftest is None:
                device = (payload.get('session') or {}).get('device') or (self.system or {}).get('device_info', {}).get('name') or ''
                dev = 'xpu' if device == 'xpu' else 'mps' if device == 'mps' else 'cuda'
                try:
                    env = dict(os.environ, DISABLE_SITECUSTOMIZE='1')
                    res = subprocess.run([sys.executable, '-I', '-c', self.selftest_code, dev], capture_output=True, text=True, errors='replace', timeout=self.selftest_timeout, env=env)
                    line = next((l for l in reversed(res.stdout.splitlines()) if l.startswith('{')), None)
                    self.selftest = json.loads(line) if line else f'no result (exit {res.returncode}): {res.stderr.strip()[-300:]}'
                except subprocess.TimeoutExpired:
                    self.selftest = f'timeout after {self.selftest_timeout}s'
                except Exception as e:
                    self.selftest = f'{type(e).__name__}: {str(e)[:200]}'
            return self.selftest

    def dll_target(self, text:str, trace:str)->str|None:
        # the DLL / extension Windows failed to load: named by torch's loader ('Error loading "...dll"'), or found
        # next to the module whose import raised 'DLL load failed while importing X'
        m = self.dll_error_re.search(text)
        if m:
            return m.group(1)
        m = self.pyd_error_re.search(text)
        files = re.findall(r'File "([^"]+)", line \d+', trace)
        if m and files:
            hits = glob.glob(os.path.join(os.path.dirname(files[-1]), f'{m.group(1)}*.pyd'))
            return hits[0] if hits else None
        return None

    def dll_probe(self, start:str)->dict:
        # WinError 126 names the file being loaded, not the dependency that is missing: walk the import tables of
        # the package's own DLLs to name it. Files are only read; a dependency not on disk is looked up the way the
        # loader would, as a data file (no code runs, no dependency is followed)
        name = os.path.basename(start)
        if not os.path.isfile(start):
            return dict(dll=name, missing=[f'{name} (the file itself)'])
        # the package's own DLL dirs (torch\lib, onnxruntime\capi...): dependencies found there are walked too
        own = {os.path.normcase(os.path.dirname(start))}
        parts = os.path.normpath(start).split(os.sep)
        idx = next((i for i, p in enumerate(parts) if p.lower() in ['site-packages', 'dist-packages']), None)
        if idx is not None and idx + 2 < len(parts):
            own |= {os.path.normcase(os.path.dirname(p)) for p in glob.glob(os.path.join(os.sep.join(parts[:idx + 2]), '**', '*.dll'), recursive=True)}
        dirs = sorted(own) + [os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32'), os.path.dirname(sys.executable)] + os.environ.get('PATH', '').split(os.pathsep)
        missing, unreadable, seen, queue = [], [], set(), [start]
        while queue and len(seen) < 256:
            path = queue.pop(0)
            try:
                deps = self.pe_imports(path)
            except Exception as e:
                unreadable.append(f'{os.path.basename(path)} ({type(e).__name__}: {str(e)[:120]})')
                continue
            for dep in deps:
                key = dep.lower()
                if key in seen or key.startswith(('api-ms-win-', 'ext-ms-')):
                    continue
                seen.add(key)
                found = next((p for p in (os.path.join(d, dep) for d in dirs if d) if os.path.isfile(p)), None)
                if found is None and not self.dll_loadable(dep):
                    missing.append(f'{dep} (needed by {os.path.basename(path)})')
                elif found is not None and os.path.normcase(os.path.dirname(found)) in own:
                    queue.append(found)
        return dict(dll=name, package_dlls=sum(len(glob.glob(os.path.join(d, '*.dll'))) for d in own), missing=missing or None, unreadable=unreadable or None, cpu=self.cpu_features(), vc_runtime=self.vc_runtime())

    def vc_runtime(self)->dict:
        # a DLL failing its initialization with nothing missing can be an outdated VC++ runtime: an msvcp140.dll older than
        # what torch was built with loads, and c10.dll then dies in it (WinError 1114). Per runtime DLL its version and the
        # copy this process got, the one any later load of that name gets too ('loaded'), else the copy it would get
        state = {}
        for name in self.vc_runtime_dlls:
            loaded = self.module_path(name)
            path = loaded or self.search_dll(name)
            state[name] = f"{self.dll_version(path) or 'no version'} | {path}{' (loaded)' if loaded else ''}" if path else 'not found'
        return state

    def module_path(self, name:str|None)->str|None:
        # the file of a module loaded in this process (name None: the running .exe), None when it is not loaded
        try:
            import ctypes
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.GetModuleHandleW.restype = ctypes.c_void_p
            kernel32.GetModuleHandleW.argtypes = [ctypes.c_wchar_p]
            kernel32.GetModuleFileNameW.restype = ctypes.c_uint32
            kernel32.GetModuleFileNameW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_uint32]
            handle = kernel32.GetModuleHandleW(name)
            if not handle:
                return None
            buf = ctypes.create_unicode_buffer(32768)
            return buf.value if kernel32.GetModuleFileNameW(handle, buf, len(buf)) else None
        except Exception:
            return None

    def search_dll(self, name:str)->str|None:
        # the file a load by bare name takes while nothing of that name is loaded yet, as torch's import does it
        # (LOAD_LIBRARY_SEARCH_DEFAULT_DIRS, PATH not searched): the folder of the running python.exe (not a venv's
        # launcher), the DLL dirs torch adds (torch\lib, Library\bin), then System32
        exe = self.module_path(None) or sys.executable
        purelib = sysconfig.get_paths().get('purelib') or ''
        dirs = [os.path.dirname(exe), os.path.join(purelib, 'torch', 'lib'), os.path.join(sys.exec_prefix, 'Library', 'bin'), os.path.join(sys.base_exec_prefix, 'Library', 'bin'), os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32')]
        return next((p for p in (os.path.join(d, name) for d in dirs if d) if os.path.isfile(p)), None)

    def dll_version(self, path:str)->str|None:
        # a PE file's version (14.29.30133.0) from the VS_FIXEDFILEINFO of its VS_VERSION_INFO resource. The file is
        # only read: loading it to ask Windows would make that copy the one this process keeps for the name
        try:
            import mmap
            with open(path, 'rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
                key = 'VS_VERSION_INFO\0'.encode('utf-16-le')
                pos = data.find(key)
                if pos < 0:
                    return None
                # dwSignature 0xFEEF04BD after the key, on the next 32-bit boundary
                sig = data.find(b'\xbd\x04\xef\xfe', pos + len(key), pos + len(key) + 8)
                if sig < 0:
                    return None
                ms, ls = struct.unpack('<II', data[sig + 8:sig + 16])
            return f'{ms >> 16}.{ms & 0xffff}.{ls >> 16}.{ls & 0xffff}'
        except Exception:
            return None

    def cpu_features(self)->str:
        # a DLL whose initialization fails with nothing missing is often code built for a newer CPU (numpy >= 2.4 needs
        # x86-64-v2: SSE4.2, POPCNT; crash report 2d0ce596e20805a1): the CPU and what Windows says it runs
        try:
            import ctypes
            present = ctypes.windll.kernel32.IsProcessorFeaturePresent
            # PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38, PF_AVX_INSTRUCTIONS_AVAILABLE 39, PF_AVX2_INSTRUCTIONS_AVAILABLE 40
            features = ', '.join(f"{name} {'yes' if present(pf) else 'no'}" for name, pf in (('sse4.2', 38), ('avx', 39), ('avx2', 40)))
            return f'{platform.processor() or platform.machine()} | {features}'
        except Exception as e:
            return f'{type(e).__name__}: {str(e)[:120]}'

    def dll_loadable(self, dep:str)->bool:
        # LOAD_LIBRARY_AS_DATAFILE | LOAD_LIBRARY_SEARCH_DEFAULT_DIRS: the process' DLL search (os.add_dll_directory
        # dirs included) without running the DLL nor resolving its own imports
        try:
            import ctypes
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.LoadLibraryExW.restype = ctypes.c_void_p
            kernel32.LoadLibraryExW.argtypes = [ctypes.c_wchar_p, ctypes.c_void_p, ctypes.c_uint32]
            kernel32.FreeLibrary.argtypes = [ctypes.c_void_p]
            handle = kernel32.LoadLibraryExW(dep, None, 0x00000002 | 0x00001000)
            if handle:
                kernel32.FreeLibrary(handle)
                return True
        except Exception:
            pass
        return False

    def pe_imports(self, path:str)->list:
        # DLL names in a PE file's import table (delay-loaded imports excluded: they cannot fail a load). Raises on
        # a truncated file, e.g. an install interrupted mid-copy
        with open(path, 'rb') as f:
            size = os.fstat(f.fileno()).st_size
            def read(offset:int, length:int)->bytes:
                f.seek(offset)
                data = f.read(length)
                if len(data) < length:
                    raise ValueError(f'truncated at {size} bytes')
                return data
            pe = struct.unpack('<I', read(0x3C, 4))[0]
            if read(pe, 4) != b'PE\0\0':
                raise ValueError('not a PE file')
            sections, opt_size = struct.unpack('<2xH12xH2x', read(pe + 4, 20))
            opt = pe + 24
            magic = struct.unpack('<H', read(opt, 2))[0]
            rva = struct.unpack('<I', read(opt + (112 if magic == 0x20b else 96) + 8, 4))[0]
            table = [struct.unpack('<8xIIII', read(opt + opt_size + i * 40, 24)) for i in range(sections)]
            end = max((raw + rsize for _, _, rsize, raw in table), default=0)
            if end > size:
                raise ValueError(f'truncated: {size} of {end} bytes')
            if not rva:
                return []
            def offset(addr:int)->int:
                for vsize, va, rsize, raw in table:
                    if va <= addr < va + max(vsize, rsize):
                        return raw + addr - va
                raise ValueError(f'rva {addr:#x} outside sections')
            names, pos = [], offset(rva)
            for _ in range(1024):
                desc = struct.unpack('<5I', read(pos, 20))
                if not any(desc):
                    break
                f.seek(offset(desc[3]))
                names.append(f.read(256).split(b'\0', 1)[0].decode('ascii', 'replace'))
                pos += 20
            return names

    def quitting(self, exc:BaseException)->bool:
        # Ctrl+C or the app quitting: what fails from then on is a side effect (children killed by the same Ctrl+C,
        # threads torn down with the interpreter), not a bug
        if self.interrupted or self.exiting or sys.is_finalizing() or not threading.main_thread().is_alive():
            return True
        # uninstalled while still running: the app keeps going from memory and fails on what was deleted under it
        if not os.path.isfile(os.path.join(self.app_root, 'app.py')):
            return True
        cur, depth = exc, 0
        while cur is not None and depth < 8:
            if isinstance(cur, (KeyboardInterrupt, SystemExit)) or (isinstance(cur, subprocess.CalledProcessError) and cur.returncode in self.interrupt_codes):
                return True
            if self.stdio_gone(cur):
                return True
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return False

    def stdio_gone(self, exc:BaseException)->bool:
        # the terminal (or the program reading the output through a pipe) was closed: print() itself raises,
        # BrokenPipeError / EPIPE on POSIX, EINVAL on Windows (ERROR_NO_DATA, the pipe is being closed), EBADF once the
        # handle behind stdout is gone (console window closed under the running app, Windows ERROR_INVALID_HANDLE),
        # EIO on a POSIX tty hung up while the process lives on (SSH session dropped, terminal window closed, the app
        # started with & or disown and its shell gone: the kernel then fails every write to that tty).
        # The main process never closes nor redirects fd 1/2 itself (only the engine workers do, in their own process)
        if not isinstance(exc, OSError) or not (isinstance(exc, BrokenPipeError) or exc.errno in (errno.EPIPE, errno.EINVAL, errno.EBADF, errno.EIO)):
            return False
        frames = traceback.extract_tb(exc.__traceback__)
        line = (frames[-1].line or '').strip() if frames else ''
        return line.startswith('print(') or '.stdout.write(' in line or '.stderr.write(' in line

    # Windows code integrity: an App Control policy (WDAC) or Smart App Control refusing a file, mostly an unsigned one
    app_control_codes = (4551, 4556, 4557, 4558, 4559, 4560)

    def app_control_blocked(self, exc:BaseException)->bool:
        # the user's Windows refusing the file, not a bug. "DLL load failed while importing X: <text>" carries no error
        # code, only Windows' own text for it in the system language: compared with the texts FormatError() gives here
        if sys.platform != 'win32':
            return False
        texts = []
        try:
            import ctypes
            for code in self.app_control_codes:
                text = ctypes.FormatError(code).strip().rstrip('.')
                if len(text) > 15 and '<' not in text:
                    texts.append(text)
        except Exception:
            pass
        cur, depth = exc, 0
        while cur is not None and depth < 8:
            if isinstance(cur, OSError) and getattr(cur, 'winerror', None) in self.app_control_codes:
                return True
            message = str(cur)
            if any(text in message for text in texts):
                return True
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return False

    def hf_offline(self, exc:BaseException)->bool:
        # HF_HUB_OFFLINE set by the user (e2a never sets it): huggingface_hub refused to download a model not on disk yet,
        # the user's choice, not a bug. Its OfflineModeIsEnabled anywhere in the chain, whatever library asked for the file
        cur, depth = exc, 0
        while cur is not None and depth < 8:
            if type(cur).__name__ == 'OfflineModeIsEnabled' and type(cur).__module__.startswith('huggingface_hub'):
                return True
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return False

    def disk_full(self, exc:BaseException)->bool:
        # a full disk is the user's machine, not a bug: OSError ENOSPC anywhere in the chain
        # (Windows ERROR_DISK_FULL and ERROR_HANDLE_DISK_FULL map to it too)
        cur, depth = exc, 0
        while cur is not None and depth < 8:
            if isinstance(cur, OSError) and cur.errno == errno.ENOSPC:
                return True
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return False

    def own_path(self, path:str)->bool:
        # a file of e2a or of the python running it: the app, the interpreter's prefixes and its standard library and
        # site-packages, or any site-packages / dist-packages folder (a venv, conda, the system's, nix's per package
        # store paths). Not resolved through symlinks: nix links every package of its python env from another store path
        path = os.path.normcase(os.path.abspath(path))
        if re.search(r'[\\/](?:site|dist)-packages(?:[\\/]|$)', path, re.IGNORECASE):
            return True
        roots = [self.app_root, sys.prefix, sys.base_prefix, sys.exec_prefix, sys.base_exec_prefix]
        try:
            roots += [v for k, v in sysconfig.get_paths().items() if k in ('stdlib', 'platstdlib')]
        except Exception:
            pass
        for root in roots:
            root = os.path.normcase(os.path.abspath(root)) if root else ''
            # a filesystem or drive root holds everything
            if not root or os.path.dirname(root) == root:
                continue
            try:
                if os.path.commonpath((path, root)) == root:
                    return True
            except ValueError:
                pass
        return False

    def foreign_import(self, exc:BaseException)->bool:
        # an import failing on a module loaded from a folder outside e2a and its python (crash report 9f3cc56992eba0e3:
        # "cannot import name 'etree' from 'lxml'", an lxml folder of the user's ahead of site-packages on sys.path, most
        # likely through PYTHONPATH): the user's setup, not a bug. Says so once per folder, the folder named
        cur, depth = exc, 0
        while cur is not None and depth < 8:
            path = getattr(cur, 'path', None) if isinstance(cur, ImportError) else None
            if isinstance(path, str) and path and not self.own_path(path):
                with self.lock:
                    first = path not in self.foreign
                    self.foreign.add(path)
                if first:
                    try:
                        from lib.lang import legends
                        msg = legends['msg_crash_report_foreign_module'].format(module=cur.name or os.path.basename(path), path=path)
                        print(msg)
                    except Exception:
                        pass
                return True
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return False

    def site_frames(self, exc:BaseException)->list:
        # (file, its top-level module) of the chain's frames in a site-packages / dist-packages folder, each file once
        frames, cur, depth = [], exc, 0
        while cur is not None and depth < 8:
            for frame in traceback.extract_tb(cur.__traceback__):
                m = self.site_top_re.search(frame.filename or '')
                if m and all(frame.filename != path for path, _ in frames):
                    frames.append((frame.filename, m.group(1).split('.', 1)[0]))
            cur, depth = cur.__cause__ or cur.__context__, depth + 1
        return frames

    def edited_package(self, exc:BaseException)->bool:
        # a frame of the failing call in a package file that is not the one its release installed (crash reports
        # 3c977a818dc09fce, 8db687f7c2d2ffe6: transformers/generation/utils.py edited by hand between two runs, its lines
        # 2 further than 4.44.2's): the user's change, not a bug. The file's hash against the one its RECORD lists. Left
        # alone: files RECORD lists without a hash (.pyc) or not at all (sitecustomize.py, see edited_hook()), and
        # packages without a RECORD (a distro's dist-packages). e2a edits no package's .py file: the libgomp links
        # (Jetson) and execstack flags (sitecustomize.py) it writes are shared libraries, never a frame.
        # The fix said comes without uv's cache: uv links the files from it (hardlinks on Linux and Windows), an edit
        # made in place reaches the cached copy, and a reinstall from the cache links the edited file back. A package of
        # the device step (dependency_skip_re) or with a local version (+cu128, +vulkan) comes from e2a's own indexes and
        # wheels, not from PyPI: no command for it. Says so once per file
        try:
            from lib.classes.device_installer import DeviceInstaller
            top_dists = metadata.packages_distributions()
        except Exception:
            return False
        records = {}
        for path, top in self.site_frames(exc):
            for name in top_dists.get(top, []):
                try:
                    if name not in records:
                        dist = metadata.distribution(name)
                        root = dist.locate_file('')
                        records[name] = (dist, {os.path.normcase(os.path.normpath(os.path.join(root, str(f)))): f for f in dist.files or [] if f.hash})
                    dist, entries = records[name]
                    entry = entries.get(os.path.normcase(os.path.abspath(path)))
                    if entry is None or entry.hash.mode not in hashlib.algorithms_available:
                        continue
                    digest = hashlib.new(entry.hash.mode)
                    with open(path, 'rb') as f:
                        for chunk in iter(lambda: f.read(1 << 20), b''):
                            digest.update(chunk)
                    if base64.urlsafe_b64encode(digest.digest()).rstrip(b'=').decode('ascii') == entry.hash.value:
                        continue
                    dist_name = DeviceInstaller.pkg_head(dist.metadata['Name'] or name)
                    dist_version = dist.version
                except Exception:
                    continue
                with self.lock:
                    first = path not in self.edited
                    self.edited.add(path)
                if first:
                    try:
                        from lib.lang import legends
                        if DeviceInstaller.dependency_skip_re.match(dist_name) or '+' in dist_version:
                            msg = legends['msg_crash_report_edited_device_package'].format(file=path, dist=dist_name, version=dist_version)
                        else:
                            cmd = [DeviceInstaller.find_uv() or 'uv', 'pip', 'install', '--python', sys.executable, '--no-cache', '--no-deps', '--reinstall-package', dist_name, f'{dist_name}=={dist_version}']
                            command = subprocess.list2cmdline(cmd) if os.name == 'nt' else shlex.join(cmd)
                            msg = legends['msg_crash_report_edited_package'].format(file=path, dist=dist_name, version=dist_version, command=command)
                        print(msg)
                    except Exception:
                        pass
                return True
        return False

    def edited_hook(self, exc:BaseException)->bool:
        # a frame of the failing call in a site-packages sitecustomize.py that is not e2a's components/sitecustomize.py:
        # the user's change, not a bug (crash report 881a2a3cf4448572: a torch.batch_norm wrapper no commit ever had, sent
        # with modified: -). No RECORD lists the hook, edited_package() cannot tell. Edited is different and newer: the
        # launcher (check_sitecustomized) copies e2a's hook with its date, and again only when e2a's is newer, so it never
        # puts an edited one back. Different but not newer is the hook of another e2a version (e2a started without its
        # launcher, a store giving every file the same date): still reported. Says so once per file
        hook_src = os.path.join(self.app_root, 'components', 'sitecustomize.py')
        for path, top in self.site_frames(exc):
            if top != 'sitecustomize':
                continue
            try:
                with open(hook_src, 'rb') as f, open(path, 'rb') as g:
                    if f.read() == g.read():
                        continue
                if os.stat(path).st_mtime_ns <= os.stat(hook_src).st_mtime_ns:
                    continue
            except OSError:
                continue
            with self.lock:
                first = path not in self.edited
                self.edited.add(path)
            if first:
                try:
                    from lib.lang import legends
                    msg = legends['msg_crash_report_edited_hook'].format(file=path)
                    print(msg)
                except Exception:
                    pass
            return True
        return False

    def unmet_requirement(self, exc:BaseException)->bool:
        # a package of the failing call older than the floor another package of that call declares for it (crash reports
        # b664bafc4badc651, 3c977a818dc09fce, 8db687f7c2d2ffe6: coqui-tts 0.28.0 needs transformers>=4.57, its
        # GPT2InferenceModel leaves prepare_inputs_for_generation and can_generate() to transformers 4.45+, and 4.44.2 ran
        # it; the two later reports with transformers/generation/utils.py edited by hand in between): the env, not a bug.
        # Every native start raises such a floor (install_python_packages(), install_missing_dependencies()), so the env
        # changed after it or the start skipped it. Still reported: the device step's own builds (dependency_skip_re:
        # torch family, GPU runtimes, onnxruntime builds) and what requirements.txt pins, their version is e2a's choice,
        # and a device package at or above e2a's own floor (transformers_min), whose cap (transformers_caps) may be at
        # work. Says so once per package, version and requirer
        try:
            from packaging.requirements import Requirement
            from packaging.version import Version
            from lib.classes.device_installer import DeviceInstaller
            top_dists = metadata.packages_distributions()
        except Exception:
            return False
        dists = {DeviceInstaller.pkg_head(dist) for _, top in self.site_frames(exc) for dist in top_dists.get(top, [])}
        if len(dists) < 2:
            return False
        own_floors = {'transformers': DeviceInstaller.transformers_min}
        pinned = DeviceInstaller.pinned_heads()
        for dist in sorted(dists):
            try:
                requires = metadata.requires(dist) or []
            except Exception:
                continue
            for line in requires:
                try:
                    req = Requirement(line)
                    pkg = DeviceInstaller.pkg_head(req.name)
                    if pkg == dist or pkg not in dists or pkg in pinned or DeviceInstaller.dependency_skip_re.match(pkg):
                        continue
                    # the base requirements only: an extra's ('cpu', 'languages') may not have been asked for
                    if req.marker is not None and not req.marker.evaluate({'extra': ''}):
                        continue
                    floors = [Version(spec.version.removesuffix('.*')) for spec in req.specifier if spec.operator in ('>=', '>', '~=', '==')]
                    installed = Version(metadata.version(pkg))
                    # a cap passed (installed above every floor) is not this case
                    if not floors or req.specifier.contains(installed, prereleases=True) or installed > max(floors):
                        continue
                    if pkg in DeviceInstaller.device_pkgs and (pkg not in own_floors or installed >= Version(own_floors[pkg])):
                        continue
                    dist_version = metadata.version(dist)
                except Exception:
                    continue
                key = (pkg, str(installed), dist)
                with self.lock:
                    first = key not in self.unmet
                    self.unmet.add(key)
                if first:
                    try:
                        from lib.lang import legends
                        msg = legends['msg_crash_report_unmet_requirement'].format(dist=dist, dist_version=dist_version, req=f'{pkg}{req.specifier}', pkg=pkg, version=installed)
                        print(msg)
                    except Exception:
                        pass
                return True
        return False

    def windows_fault(self, path:str)->dict|None:
        # the crash Windows Error Reporting logged for the process that wrote this faulthandler log (Application log,
        # event 1000): the module it faulted in, its version, the offset and the exception code, which faulthandler's
        # dump never says. {} when the log was read and that process did not crash, None when it cannot be told
        if sys.platform != 'win32':
            return None
        try:
            from xml.etree import ElementTree
            def stamp(t:float)->str:
                return datetime.fromtimestamp(t, timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
            pid = int(os.path.basename(path)[13:-4])
            stat = os.stat(path)
            # from the log's creation (an older process with the same pid is not it) to a while after its last record
            query = f"*[System[Provider[@Name='Application Error'] and EventID=1000 and TimeCreated[@SystemTime>='{stamp(getattr(stat, 'st_birthtime', stat.st_ctime) - 5)}' and @SystemTime<='{stamp(stat.st_mtime + 600)}']]]"
            res = subprocess.run(['wevtutil', 'qe', 'Application', f'/q:{query}', '/f:xml', '/c:50'], capture_output=True, timeout=15)
            if res.returncode != 0:
                return None
            raw = res.stdout
            text = raw.decode('utf-16', errors='replace') if raw[:2] == b'\xff\xfe' or raw[1:2] == b'\x00' else raw.decode('utf-8', errors='replace')
            ns = '{http://schemas.microsoft.com/win/2004/08/events/event}'
            # named fields on recent Windows 11, the same ones in this order without names before
            order = ['AppName', 'AppVersion', 'AppTimeStamp', 'ModuleName', 'ModuleVersion', 'ModuleTimeStamp', 'ExceptionCode', 'FaultingOffset', 'ProcessId']
            for event in ElementTree.fromstring(f'<Events>{text}</Events>').iter(f'{ns}Event'):
                data = event.findall(f'{ns}EventData/{ns}Data')
                fields = {(d.get('Name') or (order[i] if i < len(order) else str(i))): (d.text or '').strip() for i, d in enumerate(data)}
                try:
                    if int(fields.get('ProcessId', ''), 16) != pid:
                        continue
                except ValueError:
                    continue
                return dict(
                    module=fields.get('ModuleName') or '?', module_version=fields.get('ModuleVersion') or '?',
                    offset=fields.get('FaultingOffset') or '?', code=f"0x{fields.get('ExceptionCode', '').lower().removeprefix('0x')}"
                )
            return {}
        except Exception:
            return None

    def send_native(self, payload:dict, path:str, title:str, sig:list, native_thread:bool)->None:
        # a native crash log left by an earlier run, checked against what Windows logged of that process. faulthandler's
        # vectored handler logs the first-chance exceptions a native library catches itself too (driver probes...): with
        # no crash logged for the process and no Python frame in the faulting thread, it is one of those. The process went
        # on and was closed later without writing a note after it (an idle GUI whose window was closed): nothing to send
        fault = self.windows_fault(path)
        if fault is not None and not fault and native_thread:
            try:
                os.remove(path)
            except OSError:
                pass
            return
        if fault:
            # 'v' glued to the version: a bare dotted 4-part version (ze_loader.dll 1.21.6.0) is what the <ip> rule matches
            line = f"faulting module (Windows Application log, event 1000): {fault['module']} v{fault['module_version']}, offset {fault['offset']}, exception {fault['code']}"
            payload['fingerprint'] = hashlib.sha1('|'.join([title, fault['module']] + sig).encode('utf-8')).hexdigest()[:16]
            if native_thread:
                payload['location'] = f"{fault['module']}+{fault['offset']}"
        elif fault is not None:
            line = 'Windows Application log: no crash logged for this process, it may have survived this first-chance exception'
        else:
            line = None
        if line:
            payload['traceback'] = f"{line}\n\n{payload['traceback']}"
        self.send(payload, path)

    def send(self, payload:dict, path:str|None=None)->None:
        if path is None:
            # a child killed by Ctrl+C can fail a worker thread before the main thread runs the SIGINT handler:
            # give that handler a moment, then drop the report if Ctrl+C came. Reports queued before a normal
            # quit still go out (their threads are joined at exit)
            try:
                time.sleep(self.grace)
            except KeyboardInterrupt:
                return
            if self.interrupted:
                return
        try:
            system = self.system_info()
            # a native crash from an earlier run (path set) has no runtime state left to read: this process is new
            runtime = self.runtime_info(payload) if path is None else {}
            payload['system'] = dict(system, runtime=runtime) if runtime else system
            if path is None and self.interrupted:
                return
            body = json.dumps(self.scrub(payload), ensure_ascii=False).encode('utf-8')
            req = urllib.request.Request(self.url, data=body, method='POST', headers={'Content-Type': 'application/json; charset=utf-8', 'User-Agent': f"ebook2audiobook/{self.version}"})
            if self.ctx is None:
                try:
                    import certifi
                    self.ctx = ssl.create_default_context(cafile=certifi.where())
                except Exception:
                    self.ctx = ssl.create_default_context()
            try:
                with urllib.request.urlopen(req, timeout=self.timeout, context=self.ctx) as resp:
                    status = resp.status
            except urllib.error.HTTPError as e:
                status = e.code
            if path is not None and 200 <= status < 500 and status not in [408, 429]:
                os.remove(path)
            if 200 <= status < 300:
                from lib.lang import legends
                msg = legends['msg_crash_report_sent'].format(fingerprint=payload['fingerprint'], location=payload.get('location') or '')
                print(msg)
        except Exception:
            pass

    def on_uncaught(self, exc_type:type, exc:BaseException, tb:Any)->None:
        self.sys_hook(exc_type, exc, tb)
        self.report(None, None, (exc_type, exc, tb), 'uncaught', True)

    def on_thread(self, args:Any)->None:
        self.thread_hook(args)
        self.report(f'thread {args.thread.name}' if args.thread else None, None, (args.exc_type, args.exc_value, args.exc_traceback), 'thread')

    def on_sigint(self, signum:int, frame:Any)->None:
        # Ctrl+C means quit: report nothing more, and drop the native crash log so a crash while exiting (CUDA
        # teardown...) is not sent at the next start either. Then the previous handler (KeyboardInterrupt) as before
        self.interrupted = True
        self.on_exit()
        self.sigint_hook(signum, frame)

    def on_shutdown(self)->None:
        # the main thread ended: a normal quit. Same as Ctrl+C for what is raised from now on, but reports already
        # queued are still sent
        self.on_exit()

    def on_exit(self)->None:
        # idempotent: Ctrl+C, end of the main thread and atexit all land here
        self.exiting = True
        try:
            faulthandler.disable()
            if self.fault_file is not None and not self.fault_file.closed:
                self.fault_file.close()
            if self.fault_path and os.path.exists(self.fault_path):
                os.remove(self.fault_path)
        except Exception:
            pass

bug_reporter = BugReporter()
