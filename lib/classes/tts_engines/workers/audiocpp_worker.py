# Runs on e2a's own python but imports nothing from e2a, worker_helpers.py beside it aside (stdlib only).
# Driven by SubprocessPipe(keep_alive=True).
# Starts the native audiocpp_server (0xShug0/audio.cpp) with a one-model config on a free 127.0.0.1 port, keeps it
# loaded for the session and stops it on EOF, which frees its VRAM. One worker per e2a audio.cpp engine, all of them on
# the same server package.
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "samplerate": n, "backend": "...", "port": n} once /health answers (lazy_load off:
#             the TTS model is resident before the server listens)
#             {"ready": false, "error": "..."} then exit 1 if it could not start
#   stdin  -> {"op": "tts", "text", "language" ("" = the model detects it), "voice" (a voice file or None), "voice_id"
#              (built-in voice, optional), "file", "options" ({name: value}, optional)}
#             --clone: the voice file is the model's reference; otherwise the model speaks with voice_id and a voice
#             file converts its output with the --vc-model (Seed-VC)
#   stdin  -> --vc-only (the VC stage of e2a's built-in voice engines, VoiceConversion): --model/--family is the VC model
#             and the only op is {"op": "vc", "source" (the wav to convert), "voice" (the voice file), "file"}
#             --vc-task s2s (the voice isolator of VoiceExtractor): no voice, the only op is {"op": "s2s", "source", "file"},
#             sent in --s2s-chunk windows: {"progress": done / total} lines (0..1) come before its reply
#   stdin  -> --music (the interludes of InterludeGenerator): --model/--family is the music model and the only op is
#             {"op": "music", "text" (the style prompt), "duration" (seconds), "file", "options" ({name: value}, optional)},
#             {"progress": 0..1} lines before its reply
#   stdout <- {"ok": true, "file": "..."}
#             {"ok": false, "error": "...", "oom": bool, "server_exited": bool, "runaway": bool}
#             runaway: the model never reached its end on that text, every try (e2a splits the text then)
#   EOF on stdin -> the server is stopped, exit 0
import io, os, sys, re, json, time, wave, math, array, base64, shutil, signal, socket, argparse, platform, tempfile, threading, subprocess
import urllib.request, urllib.error
from worker_helpers import exit_on_sigint, stdout_to_stderr

# a native abort prints its cause first, then a backtrace: glibc's "<binary>(+0x2b72dc) [0x61b9153e82dc]" frames, or gdb's
# ("#3  0x... in ...", "[New LWP ...]") when ggml finds gdb. Frames go to e2a's log only: the error tail kept the last
# 5 lines, all of them frames, and the CUDA error or GGML_ASSERT before them was lost (crash reports 193ad03cba77121c,
# 3548dba2432446c8, 0d14b6a31d71a603)
backtrace_line = re.compile(r'\((?:[^()\s]*\+0x[0-9a-fA-F]+)?\)\s*\[0x[0-9a-fA-F]+\]$|^\[0x[0-9a-fA-F]+\]$|^#\d+\s|^0x[0-9a-fA-F]+ in |^\d+\t|^\[New LWP |^\[New Thread |^\[Thread debugging |^\[Inferior \d|^Using host libthread_db ')

# Windows NTSTATUS a native server dies with, by name. 0xc0000409 is the fail-fast abort() ends in, and so does an
# uncaught C++ exception (vulkan-hpp's vk::DeviceLostError...), for which MSVC prints no what(): a death with nothing
# printed reads as that (crash report 403420e07188f51f)
ntstatus_names = {0xC0000005: 'access violation', 0xC000001D: 'illegal instruction', 0xC00000FD: 'stack overflow', 0xC0000135: 'DLL not found', 0xC0000374: 'heap corruption', 0xC0000409: 'abort / uncaught C++ exception'}

# a backend out of memory, lowercase: Metal "Insufficient Memory (00000008:kIOGPUCommandBufferCallbackErrorOutOfMemory)",
# CUDA "out of memory", Vulkan "ErrorOutOfDeviceMemory" / "VK_ERROR_OUT_OF_DEVICE_MEMORY", ggml "failed to allocate"
oom_marks = ('out of memory', 'outofmemory', 'outofdevicememory', 'out_of_device_memory', 'insufficient memory', 'insufficient_memory', 'failed to allocate')

def exit_label(code:int|None)->str:
    # the server's exit code as a cause: a POSIX signal by name (-9 SIGKILL: the kernel's OOM killer, -6 SIGABRT: a
    # GGML_ASSERT or CUDA error abort, -11 SIGSEGV), a Windows NTSTATUS in hex with its name when known
    if code is not None and code < 0:
        try:
            return f'{code} {signal.Signals(-code).name}'
        except ValueError:
            pass
    if code is not None and code >= 0xC0000000:
        return f'{code:#010x}' + (f' {ntstatus_names[code]}' if code in ntstatus_names else '')
    return str(code)

def main()->int:
    exit_on_sigint()
    proto = stdout_to_stderr()
    parser = argparse.ArgumentParser()
    parser.add_argument('--server', required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--family', required=True)
    parser.add_argument('--backend', choices=['cpu', 'cuda', 'vulkan', 'metal'], default='cpu')
    # the backend's kernels ("backend_impl" of the server config, CPU: optimized_v1), empty = audio.cpp's default ones. A
    # server that does not start with them starts again with the default ones
    parser.add_argument('--backend-impl', default='')
    parser.add_argument('--load-options', default='{}')
    parser.add_argument('--session-options', default='{}')
    parser.add_argument('--request-options', default='{}')
    parser.add_argument('--ref-min', type=float, default=3.2)
    parser.add_argument('--ref-max', type=float, default=10.0)
    parser.add_argument('--ref-text', choices=['none', 'optional', 'required'], default='none')
    parser.add_argument('--ref-fallback', default='{}')
    parser.add_argument('--asr-model', default='')
    parser.add_argument('--asr-family', default='qwen3_asr')
    parser.add_argument('--language-option', action='store_true')
    parser.add_argument('--clone', action='store_true')
    parser.add_argument('--speaker-label', action='store_true')
    parser.add_argument('--vc-model', default='')
    parser.add_argument('--vc-family', default='seed_vc')
    parser.add_argument('--vc-route', default='')
    # the VC model's task in the server: vc (Seed-VC, Chatterbox), svc (SoulX-Singer), s2s (voice isolator, no voice)
    parser.add_argument('--vc-task', choices=['vc', 'svc', 's2s'], default='vc')
    parser.add_argument('--vc-options', default='{}')
    # s2s: the window and overlap of the model's own offline rendering (voice isolator: 12 s, 2 s), --samplerate its rate
    parser.add_argument('--s2s-chunk', type=float, default=12.0)
    parser.add_argument('--s2s-overlap', type=float, default=2.0)
    parser.add_argument('--vc-only', action='store_true')
    parser.add_argument('--music', action='store_true')
    parser.add_argument('--samplerate', type=int, default=24000)
    args = parser.parse_args()
    server_dir = os.path.dirname(os.path.abspath(args.server))
    work_dir = tempfile.mkdtemp(prefix='e2a_audiocpp_')
    # the package folder is shared by every audio.cpp engine: one pid file per family
    pid_file = os.path.join(server_dir, f'.e2a_server_{args.family}.pid')
    # transcripts outlive the worker: a voice already transcribed never loads the ASR model again
    transcripts_file = os.path.join(server_dir, '.e2a_transcripts.json')
    ref_fallback = json.loads(args.ref_fallback)
    request_defaults = json.loads(args.request_options)
    # tries of a sentence whose sampling went astray: generation ran to max_tokens before the model's end code, or every
    # candidate token came out invalid (Higgs: "sampler failed to select a codebook token")
    eoc_attempts = 3
    runaway_errors = ('reached max_tokens', 'failed to select a codebook token')
    asr_wanted = args.clone and args.ref_text != 'none' and bool(args.asr_model)
    vc_wanted = not args.clone and bool(args.vc_model)
    # ggml's CPU pool (also the CPU side of GPU backends): physical cores on x86 (SMT siblings slow ggml down), all elsewhere
    threads = max(1, (os.cpu_count() or 2) // (2 if platform.machine().lower() in ('x86_64', 'amd64') else 1))
    # --vc-only: the model is the VC one (same id as the lazy VC entry below), resident before the server listens. --music:
    # streaming mode, the only one that tells how far the generation is (one event per audio frame)
    models = [{'id': 'e2a-vc' if args.vc_only else 'e2a', 'family': args.family, 'path': os.path.abspath(args.model), 'task': args.vc_task if args.vc_only else 'gen' if args.music else 'tts', 'mode': 'streaming' if args.music else 'offline'}]
    for key, value in (('load_options', json.loads(args.load_options)), ('session_options', json.loads(args.session_options)), ('default_request_options', request_defaults)):
        if value:
            models[0][key] = value
    if asr_wanted:
        # lazy: loaded on the first transcription only, unloaded right after it
        models.append({'id': 'e2a-asr', 'family': args.asr_family, 'path': os.path.abspath(args.asr_model), 'task': 'asr', 'mode': 'offline', 'lazy': True})
    if vc_wanted:
        # lazy: loaded with the first sentence spoken in a picked voice, then kept for the session
        models.append({'id': 'e2a-vc', 'family': args.vc_family, 'path': os.path.abspath(args.vc_model), 'task': args.vc_task, 'mode': 'offline', 'lazy': True})
    # max_loaded_models 0: loading the ASR or VC model must not evict the TTS one. busy_timeout_ms 0: this worker sends one
    # request at a time, nothing to wait for
    config = {'host': '127.0.0.1', 'port': 0, 'backend': args.backend, 'threads': threads, 'lazy_load': False, 'max_loaded_models': 0, 'busy_timeout_ms': 0, 'models': models}
    if args.backend_impl:
        config['backend_impl'] = args.backend_impl
    popen_kw = {}
    if sys.platform.startswith('linux'):
        # the kernel kills the server if this worker dies (SIGKILL, native crash): no orphan holding VRAM
        def pdeathsig()->None:
            import ctypes
            ctypes.CDLL('libc.so.6', use_errno=True).prctl(1, signal.SIGKILL)   # PR_SET_PDEATHSIG
        popen_kw['preexec_fn'] = pdeathsig
    elif sys.platform == 'win32':
        popen_kw['creationflags'] = 0x08000000   # CREATE_NO_WINDOW
    elif sys.platform == 'darwin' and os.path.exists(pid_file):
        # no parent-death signal on macOS: a server left by a killed worker is stopped on the next start
        try:
            with open(pid_file, 'r') as f:
                old_pid = int(f.read().strip())
            comm = subprocess.run(['ps', '-p', str(old_pid), '-o', 'comm='], capture_output=True, text=True, errors='replace').stdout.strip()
            if comm.endswith('audiocpp_server'):
                os.kill(old_pid, signal.SIGKILL)
        except Exception:
            pass
    job = None
    kernel32 = None
    if sys.platform == 'win32':
        # a Job Object closed with this worker kills the server (KILL_ON_JOB_CLOSE)
        try:
            import ctypes
            from ctypes import wintypes
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.CreateJobObjectW.restype = wintypes.HANDLE
            kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
            kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
            kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
            class BASIC(ctypes.Structure):
                _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64), ('LimitFlags', wintypes.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t), ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', wintypes.DWORD), ('Affinity', ctypes.c_size_t), ('PriorityClass', wintypes.DWORD), ('SchedulingClass', wintypes.DWORD)]
            class IO(ctypes.Structure):
                _fields_ = [(n, ctypes.c_uint64) for n in ('ReadOperationCount', 'WriteOperationCount', 'OtherOperationCount', 'ReadTransferCount', 'WriteTransferCount', 'OtherTransferCount')]
            class EXTENDED(ctypes.Structure):
                _fields_ = [('BasicLimitInformation', BASIC), ('IoInfo', IO), ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t), ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]
            info = EXTENDED()
            info.BasicLimitInformation.LimitFlags = 0x2000   # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
            job = kernel32.CreateJobObjectW(None, None)
            if job:
                kernel32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info))   # JobObjectExtendedLimitInformation
        except Exception as e:
            job = None
            sys.stderr.write(f'audiocpp worker: no job object guard ({e})\n')
    state = {'tail': [], 'readers': [], 'warned': set(), 'oom': None}
    def drain(stream)->None:
        # stdout and stderr both go on to e2a's log; read to the end or a full pipe blocks the server
        for raw in iter(stream.readline, b''):
            line = raw.decode('utf-8', errors='replace').rstrip()
            # a server warning comes back on every request that meets its cause (Seed-VC without libsoxr: several per
            # sentence, one per resampling): once per worker is enough
            if line.startswith('[warning]'):
                if line in state['warned']:
                    continue
                state['warned'].add(line)
            sys.stderr.write(line + '\n')
            # the CPU-backend notice printed at every start and backtrace frames are no cause: keep them out of the error tail
            if not line.startswith('audio.cpp is optimized for CUDA') and not backtrace_line.search(line):
                state['tail'] = (state['tail'] + [line])[-15:]
            # an HTTP 500 names only the stage that failed ("DramaBox prompt connector graph compute failed"): the backend's
            # out of memory line printed during the request is its cause
            if any(mark in line.lower() for mark in oom_marks):
                state['oom'] = line
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # never through a proxy: HTTP_PROXY would catch 127.0.0.1
    server = None
    def stop_server()->None:
        if server is not None and server.poll() is None:
            server.terminate()
            try:
                # it ends the request it runs first: not waited for on a cancelled interlude (--music)
                server.wait(timeout=2 if args.music else 10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=5)
        if sys.platform == 'darwin' and os.path.exists(pid_file):
            try:
                os.unlink(pid_file)
            except OSError:
                pass
        shutil.rmtree(work_dir, ignore_errors=True)
    # SubprocessPipe ends with terminate() only if EOF did not work: still stop the server on the way out
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    try:
        for attempt in range(5):
            # audiocpp_server takes no port 0 (1..65535) and prints its configured port, not the bound one: probe a free
            # port here. One taken in between fails the bind (after the model load), then the next attempt takes another
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
                probe.bind(('127.0.0.1', 0))
                config['port'] = probe.getsockname()[1]
            config_file = os.path.join(work_dir, 'server.json')
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f)
            state['tail'] = []
            try:
                # cwd = the package: the server's contract lookup finds the model_specs/ shipped with this exact binary
                server = subprocess.Popen([args.server, '--config', config_file, '--no-ui'], cwd=server_dir, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **popen_kw)
            except Exception as e:
                proto.write(json.dumps({'ready': False, 'error': f'cannot start audiocpp_server: {type(e).__name__}: {e}'}) + '\n')
                return 1
            if job:
                from ctypes import wintypes
                kernel32.AssignProcessToJobObject(job, wintypes.HANDLE(int(server._handle)))
            elif sys.platform == 'darwin':
                try:
                    with open(pid_file, 'w') as f:
                        f.write(str(server.pid))
                except Exception:
                    pass
            state['readers'] = [threading.Thread(target=drain, args=(stream,), daemon=True) for stream in (server.stdout, server.stderr)]
            for reader in state['readers']:
                reader.start()
            base = f"http://127.0.0.1:{config['port']}"
            # the listening banner goes to a block-buffered stdout and shows only at exit: poll /health instead
            while server.poll() is None:
                try:
                    with opener.open(base + '/health', timeout=2) as r:
                        if r.status == 200:
                            break
                except Exception:
                    pass
                time.sleep(0.25)
            if server.poll() is None:
                break
            time.sleep(0.2)   # let drain() collect the last lines
            if not any('could not bind' in line for line in state['tail']):
                if not config.pop('backend_impl', None):
                    break
                # kernels this build or CPU does not have ("implementation 'optimized_v1' is unavailable on this
                # build/device"), or any other start they fail: the default ones, always there
                sys.stderr.write(f"audiocpp worker: no start with the {args.backend_impl} kernels ({' | '.join(line for line in state['tail'][-2:] if line.strip())}), default ones used\n")
        if server.poll() is not None:
            tail = ' | '.join(l for l in state['tail'] if l.strip())
            proto.write(json.dumps({'ready': False, 'error': f'audiocpp_server exited ({exit_label(server.poll())}): {tail}'}) + '\n')
            return 1
        # /health answered: the tail starts over, a later death is told by what the server printed while serving, its
        # load lines are no cause (crash report 403420e07188f51f, zonos2: the alert named its ready line as one)
        state['tail'] = []
        def post(path:str, body:dict, timeout:float)->bytes:
            request = urllib.request.Request(base + path, data=json.dumps(body).encode('utf-8'), headers={'Content-Type': 'application/json'})
            try:
                with opener.open(request, timeout=timeout) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                detail = e.read().decode('utf-8', errors='replace')
                try:
                    detail = json.loads(detail)['error']['message']
                except Exception:
                    pass
                raise RuntimeError(f'{path}: HTTP {e.code} {detail[:400]}')
            except Exception as e:
                # the endpoint a lost connection happened on tells which model part died
                e._e2a_request = path
                raise
        try:
            with open(transcripts_file, 'r', encoding='utf-8') as f:
                # an empty transcript is no transcript: one saved by an older worker is transcribed again, else the voice
                # stayed unusable for good with a required transcript (reverb: "no transcript for the reference clip")
                transcripts = {k: v for k, v in json.load(f).items() if isinstance(v, str) and v.strip()}
        except Exception:
            transcripts = {}
        refs = {}
        def reference(voice:str)->tuple:
            # e2a voices run 1-5 min, the models clone from a few seconds: one clip per voice file (path + mtime), from the
            # first voiced 10 ms window, cut at the latest pause between ref_min and ref_max (never inside a word).
            # Returns (clip path, its transcript or None)
            key = f'{os.path.abspath(voice)}:{os.path.getmtime(voice)}:{args.ref_min}:{args.ref_max}'
            if key in refs:
                return refs[key]
            sr = 24000
            src = os.path.join(work_dir, f'ref_{len(refs)}_src.wav')
            dst = os.path.join(work_dir, f'ref_{len(refs)}.wav')
            # any format e2a accepts -> mono 16-bit (ffmpeg is on e2a's PATH); the server resamples per model
            run = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', voice, '-t', '120', '-ac', '1', '-ar', str(sr), '-sample_fmt', 's16', src], capture_output=True, text=True, errors='replace')
            if run.returncode != 0:
                raise RuntimeError(f'ffmpeg cannot read {voice}: {run.stderr.strip()[-300:]}')
            with wave.open(src, 'rb') as w:
                pcm = array.array('h', w.readframes(w.getnframes()))
            os.unlink(src)
            if sys.byteorder == 'big':
                pcm.byteswap()
            win = sr // 100
            db = [10 * math.log10(max(sum(s * s for s in pcm[i:i + win]) / win, 1e-3) / 1073741824.0) for i in range(0, len(pcm) - win + 1, win)]
            if not db:
                raise RuntimeError(f'{voice} is too short for a voice reference')
            peak = max(db)
            voiced = [i for i, d in enumerate(db) if d > peak - 35.0]
            first = max(0, voiced[0] - 5)
            last = min(len(db), voiced[-1] + 5)
            lo = first + int(args.ref_min * 100)
            hi = min(len(db), first + int(args.ref_max * 100))
            if last <= hi or lo >= hi:
                end = min(last, hi)
            else:
                # the latest pause: a window within 6 dB of the quietest one (pauses sit 20+ dB under speech), so the
                # clip stays as long as the window allows
                floor = min(db[lo:hi])
                end = max(i for i in range(lo, hi) if db[i] <= floor + 6.0)
            clip = pcm[first * win:end * win]
            fade = min(len(clip), win)
            for i in range(fade):
                clip[len(clip) - fade + i] = int(clip[len(clip) - fade + i] * (fade - 1 - i) / fade)
            if sys.byteorder == 'big':
                clip.byteswap()
            with wave.open(dst, 'wb') as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(sr)
                w.writeframes(clip.tobytes())
            text = None
            if asr_wanted:
                text_key = f'{key}:{os.path.basename(args.asr_model)}'
                # why there is no transcript, carried by the error of the engines that cannot clone without one
                asr_error = None
                if text_key not in transcripts:
                    # Qwen3-ASR reads 16 kHz mono; automatic language (the voice's language is not the book's)
                    dst_16k = os.path.join(work_dir, f'ref_{len(refs)}_16k.wav')
                    run = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', dst, '-ac', '1', '-ar', '16000', '-sample_fmt', 's16', dst_16k], capture_output=True, text=True, errors='replace')
                    if run.returncode != 0:
                        raise RuntimeError(f'ffmpeg cannot resample {dst}: {run.stderr.strip()[-300:]}')
                    sys.stderr.write(f'audiocpp worker: transcribing the reference clip of {os.path.basename(voice)}\n')
                    try:
                        heard = (json.loads(post('/v1/audio/transcriptions', {'model': 'e2a-asr', 'audio': dst_16k}, 1800)).get('text') or '').strip()
                        if heard:
                            transcripts[text_key] = heard
                            try:
                                with open(transcripts_file, 'w', encoding='utf-8') as f:
                                    json.dump(transcripts, f, ensure_ascii=False, indent=1)
                            except Exception as e:
                                sys.stderr.write(f'audiocpp worker: cannot save transcripts ({e})\n')
                        else:
                            # not cached either: the next worker tries again
                            asr_error = f'{os.path.basename(args.asr_model)} heard no speech in it'
                            sys.stderr.write(f'audiocpp worker: transcription empty ({asr_error})\n')
                    except Exception as e:
                        # not cached: the next worker tries again. Meanwhile optional = no transcript, required = fallback
                        asr_error = f'transcription failed: {type(e).__name__}: {e}'
                        sys.stderr.write(f'audiocpp worker: {asr_error}\n')
                    finally:
                        # the ASR model is done for this voice: give its memory back to the TTS model
                        try:
                            post('/v1/tasks/unload_models', {'model_ids': ['e2a-asr']}, 120)
                        except Exception as e:
                            sys.stderr.write(f'audiocpp worker: cannot unload the ASR model ({e})\n')
                    os.unlink(dst_16k)
                text = transcripts.get(text_key) or None
                if text is None and args.ref_text == 'required' and not ref_fallback:
                    raise RuntimeError(f'no transcript for the reference clip of {voice}: {args.family} cannot clone without one' + (f' ({asr_error})' if asr_error else ''))
            refs[key] = (dst, text)
            return refs[key]
        # no route = the family's default (seed_vc: v2_vc); options: the VC model's request options (SoulX-Singer:
        # auto_pitch_shift)
        vc_route = {'route': args.vc_route} if args.vc_route else {}
        vc_options = json.loads(args.vc_options)
        if vc_options:
            vc_route['options'] = vc_options
        vc_op = 's2s' if args.vc_task == 's2s' else 'vc'

        def read_pcm(path:str, dst:str)->array.array:
            # any audio (float WAV included) -> mono 16-bit at --samplerate, as samples
            run = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', str(args.samplerate), '-sample_fmt', 's16', dst], capture_output=True, text=True, errors='replace')
            if run.returncode != 0:
                raise RuntimeError(f'ffmpeg cannot read {path}: {run.stderr.strip()[-300:]}')
            with wave.open(dst, 'rb') as w:
                pcm = array.array('h', w.readframes(w.getnframes()))
            if sys.byteorder == 'big':
                pcm.byteswap()
            return pcm

        def write_pcm(pcm:array.array, dst:str)->None:
            if sys.byteorder == 'big':
                pcm = array.array('h', pcm)
                pcm.byteswap()
            with wave.open(dst, 'wb') as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(args.samplerate)
                w.writeframes(pcm.tobytes())

        def s2s(source:str, dst:str)->None:
            # the offline voice isolator renders --s2s-chunk windows overlapping --s2s-overlap: the same windows go one per
            # request, so e2a's bar follows them, and are joined with a linear crossfade over each overlap
            src = read_pcm(source, os.path.join(work_dir, 's2s_source.wav'))
            size = max(1, int(args.s2s_chunk * args.samplerate))
            overlap = min(size - 1, max(0, int(args.s2s_overlap * args.samplerate)))
            starts = [0]
            while starts[-1] + size < len(src):
                starts.append(starts[-1] + size - overlap)
            out = array.array('h')
            chunk_in = os.path.join(work_dir, 's2s_chunk_in.wav')
            chunk_out = os.path.join(work_dir, 's2s_chunk_out.wav')
            for done, start in enumerate(starts, 1):
                write_pcm(src[start:start + size], chunk_in)
                result = json.loads(post('/v1/tasks/run', {'model': 'e2a-vc', 'request': {'audio': chunk_in}}, 1800))
                if not result.get('audio'):
                    raise RuntimeError(f"{args.family} returned no audio: {str(result)[:200]}")
                with open(chunk_out, 'wb') as f:
                    f.write(base64.b64decode(result['audio']))
                part = read_pcm(chunk_out, os.path.join(work_dir, 's2s_chunk_pcm.wav'))
                # the window's length exactly, so the next one still lines up
                expected = min(size, len(src) - start)
                part = part[:expected]
                if len(part) < expected:
                    part.extend([0] * (expected - len(part)))
                fade = min(len(out) - start, len(part))
                for i in range(fade):
                    t = (i + 1) / (fade + 1)
                    out[start + i] = int(round(out[start + i] * (1.0 - t) + part[i] * t))
                out.extend(part[fade:])
                proto.write(json.dumps({'progress': round(done / len(starts), 4)}) + '\n')
            write_pcm(out, dst)

        def music(text:str, duration:float, options:dict, dst:str)->None:
            # one server-sent event per generated frame, its audio in it: the progress is the audio received so far. The
            # last event carries the whole take
            body = {'model': 'e2a', 'stream_format': 'sse', 'request': {'text': text, 'options': {**options, 'duration_sec': duration}}}
            request = urllib.request.Request(base + '/v1/tasks/stream', data=json.dumps(body).encode('utf-8'), headers={'Content-Type': 'application/json'})
            result = None
            done = shown = 0.0
            try:
                with opener.open(request, timeout=1800) as r:
                    for raw in r:
                        if not raw.startswith(b'data: {'):
                            continue
                        event = json.loads(raw[6:])
                        if event.get('type') == 'error':
                            raise RuntimeError(f"/v1/tasks/stream: {str((event.get('error') or {}).get('message'))[:400]}")
                        if event.get('type') == 'task.stream.done':
                            result = event.get('result') or {}
                            break
                        audio = (event.get('event') or {}).get('audio')
                        if audio:
                            with wave.open(io.BytesIO(base64.b64decode(audio)), 'rb') as w:
                                done += w.getnframes() / w.getframerate()
                            if done / duration - shown >= 0.01:
                                shown = min(1.0, done / duration)
                                proto.write(json.dumps({'progress': round(shown, 4)}) + '\n')
            except urllib.error.HTTPError as e:
                raise RuntimeError(f"/v1/tasks/stream: HTTP {e.code} {e.read().decode('utf-8', errors='replace')[:400]}")
            if not (result or {}).get('audio'):
                raise RuntimeError(f'{args.family} returned no audio: {str(result)[:200]}')
            with open(dst, 'wb') as f:
                f.write(base64.b64decode(result['audio']))
        proto.write(json.dumps({'ready': True, 'samplerate': args.samplerate, 'backend': args.backend, 'backend_impl': config.get('backend_impl', ''), 'port': config['port']}) + '\n')
        while True:
            raw = sys.stdin.buffer.readline()
            if not raw:
                break
            try:
                req = json.loads(raw)
            except Exception as e:
                proto.write(json.dumps({'ok': False, 'error': f'bad request: {e}', 'oom': False}) + '\n')
                continue
            if req.get('op') != (vc_op if args.vc_only else 'music' if args.music else 'tts'):
                proto.write(json.dumps({'ok': False, 'error': f"unknown op {req.get('op')!r}", 'oom': False}) + '\n')
                continue
            state['oom'] = None
            try:
                if server.poll() is not None:
                    tail = ' | '.join(l for l in state['tail'][-5:] if l.strip())
                    raise RuntimeError(f'audiocpp_server exited ({exit_label(server.poll())})' + (f': {tail}' if tail else ''))
                if args.music:
                    music(req['text'], float(req['duration']), dict(req.get('options') or {}), req['file'])
                    proto.write(json.dumps({'ok': True, 'file': req['file']}) + '\n')
                    continue
                if args.vc_only and vc_op == 's2s':
                    s2s(os.path.abspath(req['source']), req['file'])
                    proto.write(json.dumps({'ok': True, 'file': req['file']}) + '\n')
                    continue
                if args.vc_only:
                    # the source file -> the voice file's reference clip (Seed-VC resamples both itself)
                    clip, _ = reference(req['voice'])
                    result = json.loads(post('/v1/tasks/run', {'model': 'e2a-vc', 'request': {'audio': os.path.abspath(req['source']), 'voice_ref': clip, **vc_route}}, 1800))
                    if not result.get('audio'):
                        raise RuntimeError(f"voice conversion returned no audio: {str(result)[:200]}")
                    with open(req['file'], 'wb') as f:
                        f.write(base64.b64decode(result['audio']))
                    proto.write(json.dumps({'ok': True, 'file': req['file']}) + '\n')
                    continue
                text = req['text']
                if args.speaker_label:
                    # VibeVoice reads only "Speaker N:" script lines
                    text = 'Speaker 1: ' + ' '.join(text.split())
                body = {'model': 'e2a', 'input': text, 'response_format': 'wav'}
                options = dict(req.get('options') or {})
                convert_to = None
                if req.get('language'):
                    body['language'] = req['language']
                    if args.language_option:
                        # e.g. index_tts2: the language is only read from the request options
                        options.setdefault('language', req['language'])
                if req.get('voice_id'):
                    options.setdefault('voice_id', req['voice_id'])
                if req.get('voice'):
                    clip, ref_text = reference(req['voice'])
                    if args.clone:
                        body['voice_ref'] = {'type': 'path', 'path': clip}
                        if ref_text:
                            body['reference_text'] = ref_text
                        elif args.ref_text == 'required':
                            # e.g. qwen3_tts: speaker embedding only (x_vector_only_mode) instead of the transcript prompt
                            options = {**ref_fallback, **options}
                    elif vc_wanted:
                        convert_to = clip
                if options:
                    body['options'] = options
                # an AR model that misses its end code samples on to max_tokens (Higgs: "reached max_tokens before EOC")
                # and the conversion would stop on that sentence: no seed sent = a new random one per try
                sampled = 'seed' not in options and 'seed' not in request_defaults
                for attempt in range(1, (eoc_attempts if sampled else 1) + 1):
                    try:
                        audio = post('/v1/audio/speech', body, 1800)
                        break
                    except RuntimeError as e:
                        if not any(s in str(e) for s in runaway_errors) or not sampled:
                            raise
                        if attempt >= eoc_attempts:
                            raise RuntimeError(f'{e} ({attempt} tries)') from e
                        sys.stderr.write(f'audiocpp worker: {args.family} sampling went astray ({str(e).split(" HTTP 500 ", 1)[-1][:80]}), try {attempt + 1}/{eoc_attempts} with a new seed\n')
                if not audio.startswith(b'RIFF'):
                    raise RuntimeError(f'not a WAV reply: {audio[:200]!r}')
                if convert_to:
                    # built-in voice -> the picked voice (Seed-VC resamples both itself)
                    vc_src = os.path.join(work_dir, 'vc_source.wav')
                    with open(vc_src, 'wb') as f:
                        f.write(audio)
                    result = json.loads(post('/v1/tasks/run', {'model': 'e2a-vc', 'request': {'audio': vc_src, 'voice_ref': convert_to, **vc_route}}, 1800))
                    if not result.get('audio'):
                        raise RuntimeError(f"voice conversion returned no audio: {str(result)[:200]}")
                    audio = base64.b64decode(result['audio'])
                # written as served (PCM or float WAV): e2a reads it with soundfile
                with open(req['file'], 'wb') as f:
                    f.write(audio)
                reply = {'ok': True, 'file': req['file']}
            except Exception as e:
                # no retry here: e2a's convert() returns False and core.py unloads the engine, which closes
                # stdin and ends this process (and the server with it)
                request = getattr(e, '_e2a_request', None)
                error = f'{type(e).__name__} on {request}: {e}' if request else f'{type(e).__name__}: {e}'
                # a server that aborted mid-request shows up as a lost connection: give it a moment to be reaped,
                # then tell e2a so it can restart or leave that package
                try:
                    server.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    pass
                if server.poll() is not None and 'audiocpp_server exited' not in error:
                    # the lost connection ("RemoteDisconnected") tells nothing: the cause is in the server's last lines
                    # (CUDA error, GGML_ASSERT) and its exit code, carried after the ' | ' the engine reads its alert from
                    for reader in state['readers']:
                        reader.join(timeout=1)
                    tail = ' | '.join(l for l in state['tail'][-5:] if l.strip())
                    error += f' | audiocpp_server exited ({exit_label(server.poll())})' + (f': {tail}' if tail else '')
                if state['oom'] and state['oom'] not in error:
                    # last, so the engine's alert (_crash_cause) names it
                    error += f" | {state['oom']}"
                lowered = error.lower()
                reply = {'ok': False, 'error': error, 'oom': any(mark in lowered for mark in oom_marks), 'server_exited': server.poll() is not None, 'runaway': any(s in error for s in runaway_errors)}
            proto.write(json.dumps(reply) + '\n')
        return 0
    finally:
        stop_server()

if __name__ == '__main__':
    sys.exit(main())
