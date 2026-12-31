import os, sys, time, errno, shutil, tarfile, threading, gc, ctypes, tempfile, trainer.io, regex as re

from typing import Any, Iterator, TYPE_CHECKING
from contextlib import contextmanager
from pathlib import Path
from lib.classes.vram_detector import VRAMDetector
from lib.classes.bug_reporter import bug_reporter
from lib.classes.models_storage import models_used
from lib.classes.tts_engines.common.audio import normalize_audio, get_audiolist_duration, is_audio_data_valid
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.tts_engines.common.voice_conversion import VoiceConversion
from lib.classes.tts_engines.common.knnvc import KnnVC
from lib.classes.tts_engines.common.hf_download import hf_download
from lib import *
from lib.lang import legends

_lock = threading.Lock()
_miopen_lock = threading.Lock()
trainer.io._WEIGHTS_ONLY = False

if TYPE_CHECKING:
    import torch
    from torch import Tensor
    from torch.nn import Module
    from torchaudio.transforms import Resample

# GPU faults that lose the device context of this process (CUDA/HIP sticky errors, Level Zero device lost): every later
# kernel, copy or allocation on that GPU fails with the same error until the process exits. CUDA reports them at the
# next call it checks, so the traceback names an innocent op (XTTS: the GELU of its GPT2). In-process engines (XTTS,
# Bark...), the voice tools and onnxruntime share that context: each new conversion on the GPU failed again, at load
# or at the first sentence, with the same opaque error until ebook2audiobook was restarted
gpu_fault_re = re.compile(r'illegal memory access|illegal instruction|misaligned address|unspecified launch failure|device-side assert|hardware stack error|uncorrectable ECC|invalid program counter|launch timed out|UR_RESULT_ERROR_DEVICE_LOST', re.IGNORECASE)
gpu_fault_state:dict = {'error': None}

def gpu_context_lost()->str|None:
    # the error of a CUDA / ROCm GPU this process used and can no longer even query, None when it answers. A GPU never
    # used here is not initialized by the probe
    cuda = getattr(sys.modules.get('torch'), 'cuda', None)
    if cuda is None or not cuda.is_initialized():
        return None
    try:
        cuda.mem_get_info()
    except Exception as e:
        text = str(e).strip()
        return text.splitlines()[0][:200] if text else type(e).__name__
    return None

def gpu_fault(e:BaseException|None, device:str)->str|None:
    # an exception chain holding a GPU fault raised in this process: the first one is kept for the life of the process
    # and the alert asking to restart comes back. Worker engines return their errors as text, never through here.
    # Any other GPU library error (cuBLAS / cuDNN status, CUDA error) is one too when the GPU no longer answers this
    # process: crash report e2fbc2b6372990ff, XTTS on Windows, CUBLAS_STATUS_INTERNAL_ERROR in the GPT's
    # cublasLtMatmulAlgoGetHeuristic(), then mem_get_info() "CUDA error: out of memory" with 2.4 GB peak in torch,
    # 4.7 of 24 GB used and a fresh process given 22.7 GB free
    fault = None
    gpu_error = None
    seen = set()
    while e is not None and id(e) not in seen:
        seen.add(id(e))
        text = str(e).strip()
        if gpu_fault_re.search(text):
            # the deepest match is torch's own error, without the prefixes the engine wrappers add
            fault = text.splitlines()[0][:200]
        elif bug_reporter.gpu_error_re.search(text):
            gpu_error = text.splitlines()[0][:200]
        e = e.__cause__ or e.__context__
    if fault is None and gpu_error is not None and gpu_context_lost() is not None:
        fault = gpu_error
    if fault is None:
        return None
    if gpu_fault_state['error'] is None:
        gpu_fault_state['error'] = fault
    return gpu_fault_alert(device)

def gpu_fault_alert(device:str)->str|None:
    # the alert for a conversion on a torch GPU device of a process whose GPU context is lost, None otherwise. CPU and
    # Vulkan (native engines in their own process, XTTS voice conversion on CPU) keep working in this process
    if gpu_fault_state['error'] is None or device in [devices['CPU']['proc'], devices['VULKAN']['proc']]:
        return None
    return legends['error_gpu_fault'].format(error=gpu_fault_state['error'], device=device.upper())

# out of memory, of torch (CUDA/ROCm/XPU allocators, cuDNN/cuBLAS workspaces, the CPU allocator), of a Jetson's NvMap (torch
# then often dies on its own NVML_SUCCESS assert) or of a native server (oom_marks of workers/audiocpp_worker.py, SIGKILL:
# the kernel's OOM killer)
out_of_memory_re = re.compile(r'out of memory|OutOfMemory|MemoryError|can.t allocate memory|failed to allocate|insufficient.memory|CUDNN_STATUS_ALLOC_FAILED|CUBLAS_STATUS_ALLOC_FAILED|OUT_?OF_?DEVICE_?MEMORY|NvMapMemAlloc|NVML_SUCCESS == r|-9 SIGKILL', re.IGNORECASE)

def out_of_memory(error:Any)->bool:
    # error: an exception or its text (the workers return theirs as text)
    return out_of_memory_re.search(f'{type(error).__name__}: {error}') is not None

def onnx_error_text(e:BaseException)->str:
    # DirectML's errors end with Windows' own text, in the system language and its ANSI codepage. onnxruntime hands them to
    # python as UTF-8: on a non-English Windows a UnicodeDecodeError takes the place of the error (crash report
    # c9b6113ac30159d9: byte 0xf9, the "ù" of an Italian Windows). It still holds the whole text. Only for an error raised
    # by onnxruntime: the bytes of any other UnicodeDecodeError can be the user's ebook
    if isinstance(e, UnicodeDecodeError):
        text = e.object.decode('mbcs' if sys.platform == systems['WINDOWS'] else 'cp1252', errors='replace')
    else:
        text = f'{type(e).__name__}: {e}'
    return ' '.join(text.split())

class DmlSession:
    # the onnxruntime session of a Piper voice on DirectML (TTSUtils._try_dml()), with the CPU one PiperVoice.load() made: a
    # DirectML session that loads can still fail at any sentence (GPU hung or removed, out of memory, an op the driver
    # refuses). That run is done again on the CPU, and the voice stays there
    # set at the first failure, for the life of the process: Piper is loaded again at each conversion, and a hung GPU
    # would hang (and reset the display) once more each time
    failed = False

    def __init__(self, dml:Any, cpu:Any)->None:
        self.dml = dml
        self.cpu = cpu

    def run(self, output_names:list|None, input_feed:dict, run_options:Any=None)->list:
        if self.dml is None:
            return self.cpu.run(output_names, input_feed, run_options)
        try:
            return self.dml.run(output_names, input_feed, run_options)
        except Exception as e:
            error = onnx_error_text(e)
        bug_reporter.event(f'DirectML failed in Piper, retried on CPU: {error}')
        # raises when the model or its input is at fault: DirectML is not
        result = self.cpu.run(output_names, input_feed, run_options)
        self.dml = None
        DmlSession.failed = True
        msg = legends['msg_piper_directml_failed'].format(e=error)
        print(msg)
        return result

class NonFiniteLogits(RuntimeError):
    # raised by TTSUtils._finite_logits_guard() in place of torch.multinomial()'s own check: a plain error that leaves
    # the GPU context of the process usable
    pass

def format_timestamp(seconds:float)->str:
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f'{int(h):02}:{int(m):02}:{s:06.3f}'

def is_block_spoken(block:dict)->bool:
    # kept, and its split left something to speak: a text edited to signs only (* * *, …) has no sentence to convert
    return bool(block['keep'] and block['text'].strip()) and any(c.isalnum() for s in block.get('sentences') or [] for c in str(s))

def build_vtt_file(session:dict, vtt_path:str=None, block_indices:set=None, offsets:dict=None, durations:dict=None)->tuple:
    # durations: pre-measured {realpath: seconds} from get_audiolist_duration(), to skip re-probing the files
    try:
        from tqdm import tqdm
        if offsets is None:
            offsets = {}
        progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
        msg = legends['msg_vtt_started']
        print(msg)
        if progress_bar is not None:
            progress_bar(0.0, desc=msg)
        if vtt_path is None:
            vtt_path = os.path.join(session['process_dir'], Path(session['final_name']).stem + '.vtt')
        audio_sentences_dir = Path(session['sentences_dir'])
        blocks = session['blocks_current']['blocks']
        audio_files = []
        sentences_to_use = []
        sentence_block_indices = []
        sentence_indices = []
        for i, block in enumerate(blocks):
            if not is_block_spoken(block):
                continue
            if block_indices is not None and i not in block_indices:
                continue
            block_dir = audio_sentences_dir / getattr(sys.modules.get('lib.core'), 'get_sanitized', str)(str(block['id']))
            if not block_dir.is_dir():
                error = legends['error_missing_audio_dir'].format(block=i, id=block['id'], dir=block_dir)
                return False, error
            block_sentences = block.get('sentences', [])
            for sentence_idx, sentence in enumerate(block_sentences):
                if not any(c.isalnum() for c in str(sentence)):
                    continue
                audio_file = block_dir / f'{sentence_idx}.{default_audio_proc_format}'
                if not audio_file.is_file():
                    error = legends['error_missing_audio_file'].format(block=i, id=block['id'], sentence=sentence_idx, file=audio_file)
                    return False, error
                audio_files.append(audio_file)
                sentences_to_use.append(sentence)
                sentence_block_indices.append(i)
                sentence_indices.append(sentence_idx)
        audio_files_length = len(audio_files)
        sentences_total_time = 0.0
        vtt_blocks = []
        chapter_cues = set()
        msg = legends['msg_get_durations']
        print(msg)
        if progress_bar is not None:
            progress_bar(0.0, desc=msg)
        if durations is None:
            durations = get_audiolist_duration([str(p) for p in audio_files])
        msg = legends['msg_create_vtt_blocks']
        print(msg)
        if progress_bar is not None:
            progress_bar(0.0, desc=msg)
        with tqdm(total=audio_files_length, unit='files') as t:
            for idx, file in enumerate(audio_files):
                start_time = sentences_total_time
                duration = durations.get(os.path.realpath(file), 0.0)
                end_time = start_time + duration
                sentences_total_time = end_time
                block_idx = sentence_block_indices[idx]
                block_offset = offsets.get(block_idx, 0.0)
                start = format_timestamp(start_time + block_offset)
                end = format_timestamp(end_time + block_offset)
                text = re.sub(
                    r'\s+',
                    ' ',
                    SML_TAG_PATTERN.sub('', str(sentences_to_use[idx]))
                ).strip()
                # WebVTT cue id "block <block index> sentence <sentence index>": where the sentence is in e2a, for
                # tools/check_audiobook_hallucinations.py. Players and the audiobook editor read it as a plain cue id
                if block_idx not in chapter_cues:
                    # one marker cue per block/chapter: the player draws clickable ticks from these (see render_chapter_marks()
                    # in lib/header.js); they match the embedded chapter tags of the m4b/mp3 exports. The 0.5s span keeps
                    # findCue()'s binary search able to catch them right after a seek. The title is the block's TOC title
                    # when the ebook has one (same as the embedded tags), else its first sentence; kept on one line so a
                    # blank line in an edited title can't end the cue early
                    chapter_cues.add(block_idx)
                    chapter_title = ' '.join(str(blocks[block_idx].get('title') or '').split()) or text
                    vtt_blocks.append(f'chapter {block_idx}\n{start} --> {format_timestamp(min(start_time + block_offset + 0.5, sentences_total_time + block_offset))}\n{chapter_title[:80]}\n')
                vtt_blocks.append(f'block {block_idx} sentence {sentence_indices[idx]}\n{start} --> {end}\n{text}\n')
                if session['is_gui_process']:
                    total_progress = (t.n + 1) / audio_files_length
                    progress_bar(
                        progress=total_progress,
                        desc=f'Writing vtt idx {idx}'
                    )
                t.update(1)
        msg = legends['msg_write_vtt']
        print(msg)
        if progress_bar is not None:
            progress_bar(1.0, desc=msg)
        with open(vtt_path, 'w', encoding='utf-8') as f:
            f.write('WEBVTT\n\n')
            f.write('\n'.join(vtt_blocks))
        return True, None
    except Exception as e:
        error = f'build_vtt_file(): {e}'
        return False, error

def tqdm_progress(label:str)->Any:
    # gr.Progress(track_tqdm=True) for a model load. The bars a library draws there (coqui's downloads: no desc, one update
    # per KiB) showed as a bare percentage, and each update queued one more progress message that the browser replayed in
    # order: a background tab kept crawling through the load long after the conversion had started. Bars with no desc
    # show label instead, and reach gradio at most every interface_progress_interval seconds, or when one completes
    import gradio as gr
    class TqdmProgress(gr.Progress):
        def __init__(self)->None:
            super().__init__(track_tqdm=True)
            self.pushed = 0.0
        def tqdm(self, iterable:Any, desc:str|None=None, total:int|float|None=None, unit:str='steps', _tqdm:Any=None)->Any:
            return super().tqdm(iterable, desc or label, total, unit, _tqdm)
        def _progress_callback(self)->Any:
            callback = gr.Progress._progress_callback()
            if callback is None:
                return None
            def throttled(iterables:list)->None:
                now = time.monotonic()
                last = iterables[-1] if iterables else None
                done = last is not None and bool(last.length) and last.index is not None and last.index >= last.length
                if done or now - self.pushed >= interface_progress_interval:
                    self.pushed = now
                    callback(iterables)
            return throttled
    return TqdmProgress()

# libsndfile's SF_ERR_SYSTEM, soundfile's LibsndfileError.code when the OS refused the file
sndfile_system_error = 2
# the OS refusing a write for lack of room: bytes or inodes (ENOSPC both) or the user's quota (EDQUOT, POSIX only)
disk_full_errnos = {errno.ENOSPC, getattr(errno, 'EDQUOT', errno.ENOSPC)}

def sndfile_os_error(path:str, e:BaseException)->OSError|None:
    # the OSError behind libsndfile's bare "System error." (crash report 47b2639ddb37fd5a): soundfile keeps libsndfile's
    # error code, not the errno, so a folder removed, inodes or a quota used up, a read-only remount and too many open
    # files all read the same. The same open again gives the errno, None when it succeeds now or e is another error
    if getattr(e, 'code', None) != sndfile_system_error:
        return None
    try:
        os.close(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o666))
    except OSError as os_error:
        return os_error
    try:
        os.remove(path)
    except OSError:
        pass
    return None

class TTSUtils:

    # Engines without a voice-conversion stage (bark, tortoise, yourtts, xtts)
    # never assign these; shared helpers may still read them.
    engine_zs = None
    tts_zs_key = None
    vc_alerted = False
    # voice file -> the one _check_xtts_builtin_speakers() gave for it, per engine instance (set by _set_voice())
    converted_voices = None
    # _cudnn_usable()'s verdict, once per process: None until probed
    cudnn_usable = None

    def _cudnn_usable(self, torch:Any)->bool:
        # cuDNN loads lazily: a libcudnn the driver or the GPU cannot run (a CUDA 13 build on a 535 driver, an arch a
        # newer cuDNN dropped) imports fine and fails at the first convolution with CUDNN_STATUS_NOT_INITIALIZED (bug
        # report a0b81438513a4c90: XTTS get_conditioning_latents -> torchaudio resample -> conv1d). torch's own CUDA
        # kernels still run them, slower, on the GPU. Probed on a tiny conv1d; another failure (out of memory, a sticky
        # CUDA error) is not cuDNN's and leaves it on, probed again at the next load
        if TTSUtils.cudnn_usable is None:
            try:
                torch.backends.cudnn.enabled = True
                torch.nn.functional.conv1d(torch.randn(1, 1, 256, device='cuda'), torch.randn(1, 1, 16, device='cuda')).sum().item()
                TTSUtils.cudnn_usable = True
            except RuntimeError as e:
                if not re.search(r'cudnn', str(e), re.IGNORECASE):
                    return True
                TTSUtils.cudnn_usable = False
                try:
                    cudnn_version = torch.backends.cudnn.version()
                except Exception:
                    cudnn_version = '?'
                msg = legends['msg_cudnn_unusable'].format(version=cudnn_version, e=str(e).strip().splitlines()[0])
                print(msg)
        return TTSUtils.cudnn_usable

    @staticmethod
    def _crash_cause(error:str)->str:
        # a native server's death reply ("RemoteDisconnected on /tts/generate: ... | <server> exited (-6 SIGABRT): line |
        # line | ...") as the alert shows it: the exception name and request, then the line naming the cause (CUDA error,
        # what(), GGML_ASSERT, out of memory), else the last line, else the exit status when the server printed nothing
        if ' | ' not in error:
            return error
        pieces = error.split(' | ')
        cause = next((p for p in reversed(pieces[1:]) if re.search(r'error:|what\(\):|GGML_ASSERT|out of memory', p, flags=re.I)), pieces[-1])
        return f"{error.split(': ', 1)[0]}: {cause.strip()}"

    def _alert_vc(self, vc_model:str)->None:
        # a voice file on an engine without built-in voice cloning: a TTS_VOICE_CONVERSION model clones it on every sentence
        # (task "vc" converts the engine's output, task "tts" speaks the sentence again). Told once per conversion
        # (core.py convert_chapters2audio() resets session['vc_alert']), once per session for the sentence previews, each
        # of which loads a new engine. The engine's own flag spares the session proxy on later sentences.
        # kNN-VC (a CPU device, or a GPU one no audio.cpp package runs on): the cloned voice loses quality, the user is
        # advised to keep the engine's own voice (the voice list's Internal entry) as much as possible
        if self.vc_alerted:
            return
        self.vc_alerted = True
        if self.session.get('vc_alert'):
            return
        self.session['vc_alert'] = True
        if vc_model == default_vc_model_cpu.rsplit('/', 1)[-1]:
            msg = legends['msg_vc_knnvc_degraded'].format(engine=self.session['tts_engine'], vc_model=vc_model, internal=legends['gr_voice_list_default'])
        else:
            msg = legends['msg_vc_slower'].format(engine=self.session['tts_engine'], vc_model=vc_model, internal=legends['gr_voice_list_default'])
        show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
        if show_alert is not None:
            show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
        else:
            print(msg)

    def _build_vtt_file(self, all_sentences:list)->bool:
        # create_vtt() in the engine classes builds the per-preview vtt from the sentences just
        # synthesized into session['sentences_dir'] (the audiobook-wide vtt with chapter markers
        # is written by core.py calling build_vtt_file() directly)
        built, error = build_vtt_file(self.session)
        if not built:
            print(error)
        return bool(built)

    def cleanup_memory(self)->None:
        import torch
        gc.collect()
        if hasattr(torch, 'clear_autocast_cache'):
            torch.clear_autocast_cache()
        try:
            if torch.cuda.is_initialized():
                torch.cuda.synchronize()
                torch.cuda.empty_cache()
                torch.cuda.ipc_collect()
        except Exception:
            pass
        try:
            if hasattr(torch, 'xpu') and torch.xpu.is_initialized():
                torch.xpu.synchronize()
                torch.xpu.empty_cache()
        except Exception:
            pass
        try:
            if hasattr(torch, 'mps') and torch.backends.mps.is_available():
                torch.mps.synchronize()
                torch.mps.empty_cache()
        except Exception:
            pass
        if sys.platform == systems['LINUX']:
            try:
                libc = ctypes.CDLL('libc.so.6')
                libc.malloc_trim(0)
            except Exception:
                pass
        elif sys.platform == systems['MACOS']:
            try:
                libsystem = ctypes.CDLL('/usr/lib/libSystem.B.dylib')
                libsystem.malloc_zone_pressure_relief.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
                libsystem.malloc_zone_pressure_relief(None, 0)
            except Exception:
                pass

    def _try_dml(self, engine:Any, checkpoint_path:str)->None:
        if DmlSession.failed:
            return
        try:
            import onnxruntime as ort
            if 'DmlExecutionProvider' not in ort.get_available_providers():
                return
            sess_options = ort.SessionOptions()
            sess_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            sess_options.intra_op_num_threads = 1
            providers = [('DmlExecutionProvider', {"device_id": 0}), 'CPUExecutionProvider']
            sess = ort.InferenceSession(str(checkpoint_path), sess_options=sess_options, providers=providers)
            active = sess.get_providers()
            on_gpu = 'DmlExecutionProvider' in active
            if on_gpu:
                # DmlSession falls back instead of onnxruntime, which does it on some errors only
                sess.disable_fallback()
                engine.session = DmlSession(sess, engine.session)
            msg = legends['msg_piper_directml_on'].format(providers=active) if on_gpu else legends['msg_piper_directml_off'].format(providers=active)
            print(msg)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            if progress_bar is not None:
                progress_bar((1, 2), desc=msg)
        except Exception as e:
            error = f'_try_dml(): DirectML GPU path unavailable ({onnx_error_text(e)}); ONNX will run on CPU.'
            print(error)

    def _load_piper_g2pw(self, engine:Any)->None:
        # piper's pinyin voices (zho) read the characters with g2pW, which piper sets up by itself at the first sentence, its
        # model in the current folder unless PiperVoice.load() gets a download_dir. Set up here with the voice instead:
        # - piper extracts the archive while it downloads: a connection cut halfway leaves a truncated g2pw.onnx it takes for
        #   complete, and every later start fails on it (INVALID_PROTOBUF). Here it is downloaded and extracted aside, then
        #   moved in place whole ('version' is the last file of the archive)
        # - g2pW's own config starts 2 DataLoader processes at every sentence, each one importing torch again where they are
        #   spawned (Windows, macOS): 5 s per sentence. Without them the phonemes are the same, in less than 0.1 s
        from piper.config import PhonemeType
        if engine.config.phoneme_type != PhonemeType.PINYIN:
            return
        from piper.phonemize_chinese import ChinesePhonemizer
        g2pw_dir = os.path.join(engine.download_dir, 'g2pW')
        if not os.path.isfile(os.path.join(g2pw_dir, 'version')):
            msg = legends['msg_loading_model'].format(model='g2pW')
            print(msg)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            # a hidden folder: models_storage never takes it for a model. Kept when the download fails, which resumes there
            part_dir = os.path.join(engine.download_dir, '.g2pW.part')
            archive = hf_download(progress_bar, msg, repo_id='rhasspy/piper-checkpoints', repo_type='dataset', filename='zh/zh_CN/_resources/g2pw.tar.gz', local_dir=part_dir)
            extract_dir = os.path.join(part_dir, 'g2pW')
            shutil.rmtree(extract_dir, ignore_errors=True)
            with tarfile.open(archive) as t:
                t.extractall(extract_dir, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
            shutil.rmtree(g2pw_dir, ignore_errors=True)
            os.replace(extract_dir, g2pw_dir)
            shutil.rmtree(part_dir, ignore_errors=True)
        models_used(g2pw_dir)
        phonemizer = ChinesePhonemizer(g2pw_dir)
        phonemizer.g2p.num_workers = 0
        engine._chinese_phonemizer = phonemizer

    def _check_onnx_cuda(self, engine:Any)->None:
        # onnxruntime-gpu loads a CUDA session on any GPU and fails at the first node it runs when its build has no kernel
        # for it (crash report 2507e1f4700cebf8: a Quadro M4000, sm_52, with onnxruntime-gpu 1.26.0, whose Linux build
        # starts at sm_60, failed at the first sentence). The shortest input (BOS, PAD, EOS) runs every node once: the load
        # stops here with the reason. Any other error is left to the conversion, as before
        if 'CUDAExecutionProvider' not in engine.session.get_providers():
            return
        try:
            engine.phoneme_ids_to_audio(engine.phonemes_to_ids([]))
        except Exception as e:
            if not re.search(r'cudaErrorNoKernelImageForDevice|no kernel image is available', str(e)):
                return
            import onnxruntime as ort
            gpu, cc = 'GPU', '?'
            try:
                import torch
                gpu = torch.cuda.get_device_name(0)
                cc = '{}.{}'.format(*torch.cuda.get_device_capability(0))
            except Exception:
                pass
            error = legends['error_onnx_cuda_arch_unsupported'].format(version=getattr(ort, '__version__', '?'), gpu=gpu, cc=cc)
            raise RuntimeError(error) from e

    def _model_size_bytes(self, model:Any)->int:
        total = 0
        try:
            for p in model.parameters():
                total += p.numel() * p.element_size()
        except Exception:
            pass
        try:
            for b in model.buffers():
                total += b.numel() * b.element_size()
        except Exception:
            pass
        return total

    def _loaded_tts_size_gb(self, loaded_tts:dict[str, 'Module'])->float:
        total_bytes = 0
        for model in loaded_tts.values():
            try:
                total_bytes += self._model_size_bytes(model)
            except Exception:
                pass
        gb = total_bytes / (1024 ** 3)
        return round(gb, 2)

    def _load_xtts_builtin_list(self)->dict:
        try:
            import torch
            if len(xtts_builtin_speakers_list) > 0:
                return xtts_builtin_speakers_list
            # byte progress in the terminal and the GUI while it downloads (once, the GUI message only then)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            msg = legends['msg_zonos2_models'].format(engine=TTS_ENGINES['XTTS'], files='speakers_xtts.pth')
            speakers_path = hf_download(progress_bar, msg, repo_id=default_engine_settings[TTS_ENGINES['XTTS']]['repo'], filename='speakers_xtts.pth', cache_dir=tts_dir)
            loaded = torch.load(speakers_path, weights_only=False)
            if not isinstance(loaded, dict):
                error = legends['error_xtts_speakers_format'].format(type=type(loaded))
                raise TypeError(error)
            for name, data in loaded.items():
                if name not in xtts_builtin_speakers_list:
                    xtts_builtin_speakers_list[name] = data
            return xtts_builtin_speakers_list
        except Exception as e:
            error = f'self._load_xtts_builtin_list() failed: {e}'
            raise RuntimeError(error)

    def _apply_gpu_policy(self, enough_vram:bool, seed:int)->'torch.dtype':
        import torch
        using_gpu = self.session['device'] != devices['CPU']['proc']
        device = self.session['device']
        #torch.manual_seed(seed)
        has_cuda = hasattr(torch, 'cuda') and torch.cuda.is_available()
        has_mps = hasattr(torch.backends, 'mps') and torch.backends.mps.is_available()
        # torch >= 2.13 enumerates XPU through Level Zero Sysman (pyzes -> ctypes
        # zesInit). A loader older than the Sysman-init split has no zesInit symbol
        # (Debian bookworm ships level-zero 1.8.12), so this probe raises
        # AttributeError out of ctypes instead of returning False, and takes
        # TTSManager -> convert_chapters2audio() down with it.
        # XPU sessions only: on an Intel GPU torch xpu cannot run on (UHD 770 iGPU, old
        # driver) the probe is a Windows access violation, which no except catches, and
        # it ran on CPU conversions too.
        has_xpu = False
        if device == devices['XPU']['proc']:
            try:
                has_xpu = hasattr(torch, 'xpu') and torch.xpu.is_available()
            except Exception as e:
                error = f'[_apply_gpu_policy] XPU probe failed ({e!r}), treating as no XPU'
                print(error)
        is_rocm = bool(getattr(torch.version, 'hip', None))
        is_cuda = bool(getattr(torch.version, 'cuda', None)) and not is_rocm
        quality_mode = bool(using_gpu and enough_vram)
        amp_dtype = torch.float32  # float32 means: caller should NOT wrap in autocast
        # Matmul precision. 'medium'/'high' do NOT only affect CUDA TF32: on the CPU
        # path they set the oneDNN internal GEMM dtype, and on aarch64 that turns on
        # the ACL fast-math (bf16) kernels. That is reduced precision sneaking into a
        # nominally fp32 run, and it is what degrades the XTTS GPT logits on Jetson.
        # 'highest' == true IEEE fp32. TF32 stays under the explicit allow_tf32 flags.
        try:
            torch.set_float32_matmul_precision('highest')
        except Exception:
            pass
        # Explicit oneDNN/ACL knob (torch >= 2.7). 'ieee' == no bf16/tf32 downcast.
        mkldnn = getattr(torch.backends, 'mkldnn', None)
        for name in ('matmul', 'conv', 'rnn'):
            sub = getattr(mkldnn, name, None)
            if sub is not None and hasattr(sub, 'fp32_precision'):
                try:
                    sub.fp32_precision = 'ieee'
                except Exception:
                    pass
        if not using_gpu:
            return amp_dtype
        if has_cuda:
            # --- CUDA health check: force lazy init, fail fast on a broken context ---
            try:
                #torch.cuda.manual_seed_all(seed)
                torch.cuda.current_device()
            except Exception as e:
                error = f'[_apply_gpu_policy] CUDA init failed ({e!r}), falling back to FP32'
                print(error)
                return torch.float32
            # --- Device info (fetched once) ---
            try:
                cc = torch.cuda.get_device_capability(0)
                cc_major = cc[0]
            except Exception:
                cc = (0, 0)
                cc_major = 0
            # Detect Jetson (ARM + CUDA)
            is_jetson = False
            try:
                import platform
                is_jetson = is_cuda and platform.machine() in ('aarch64', 'arm64')
            except Exception:
                is_jetson = False
            # AMP dtype. bf16 is off the table by policy. fp16 has a 5-bit exponent,
            # so the XTTS GPT2 autoregressive decoder overflows to ±inf, softmax turns
            # that into NaN and torch.multinomial() raises. Volta (sm_72 Xavier) and
            # Pascal have no safe reduced-precision path for that loop, so the CUDA
            # branch stays fp32 unless a caller opts in per-engine.
            amp_dtype = torch.float32
            # cuDNN base config — benchmark=True is bad for TTS (variable-length inputs).
            # NVIDIA only: on ROCm torch.backends.cudnn is MIOpen, its JIT failures are another matter
            if hasattr(torch.backends, 'cudnn'):
                try:
                    torch.backends.cudnn.enabled = self._cudnn_usable(torch) if is_cuda else True
                    torch.backends.cudnn.benchmark = False
                    torch.backends.cudnn.deterministic = False
                except Exception:
                    pass
            # TF32 — Ampere+, non-Jetson, non-ROCm, quality mode only
            tf32_ok = bool(
                is_cuda and not is_jetson and not is_rocm
                and cc_major >= 8 and quality_mode
            )
            # SDP attention — flash is Ampere+, math always on. The Volta (sm_72)
            # mem-efficient kernel is a known NaN source on Jetson, so it is gated
            # to Ampere+ as well; math SDP stays the only path on Xavier.
            if hasattr(torch.backends, 'cuda'):
                try:
                    torch.backends.cuda.enable_flash_sdp(cc_major >= 8)
                    torch.backends.cuda.enable_mem_efficient_sdp(cc_major >= 8)
                    torch.backends.cuda.enable_math_sdp(True)
                except Exception:
                    pass
            # Matmul / cuDNN flags
            if hasattr(torch.backends, 'cuda') and hasattr(torch.backends.cuda, 'matmul'):
                try:
                    torch.backends.cuda.matmul.allow_tf32 = tf32_ok
                    # No reduced-precision accumulation anywhere: amp_dtype is fp32 on
                    # every branch, so these only fire if a caller opts into fp16/bf16
                    # per-engine, and that must not silently lose the fp32 accumulator.
                    torch.backends.cuda.matmul.allow_fp16_reduced_precision_reduction = False
                except Exception:
                    pass
                try:
                    torch.backends.cuda.matmul.allow_bf16_reduced_precision_reduction = False
                except Exception:
                    pass
            if hasattr(torch.backends, 'cudnn'):
                try:
                    torch.backends.cudnn.allow_tf32 = tf32_ok
                except Exception:
                    pass
            return amp_dtype
        # ================= Apple MPS =================
        if has_mps:
            #torch.mps.manual_seed(seed)
            amp_dtype = torch.float32
            return amp_dtype
        # ================= Intel XPU =================
        if has_xpu:
            #try:
            #    torch.xpu.manual_seed_all(seed)
            #except Exception:
            #    try:
            #        torch.xpu.manual_seed(seed)
            #    except Exception:
            #        pass
            return torch.float32
        return amp_dtype

    def _route_speaker_encoder_input(self, model:Any)->None:
        # coqui builds TTS(model_path) with gpu=False, so SpeakerManager.use_cuda stays False while
        # .to(device) moves the registered speaker encoder (YourTTS d-vector) onto the accelerator.
        # compute_embedding_from_clip() then feeds the reference clip from CPU into a GPU encoder.
        # use_cuda cannot express mps/xpu anyway, so send the input to wherever the encoder lives.
        def _on_encoder_device(encoder:'Module')->Any:
            compute_embedding = encoder.compute_embedding
            def compute_embedding_on_device(x:'Tensor', *args:Any, **kwargs:Any)->'Tensor':
                return compute_embedding(x.to(next(encoder.parameters()).device), *args, **kwargs)
            return compute_embedding_on_device
        for _, m in model.named_modules():
            encoder = getattr(getattr(m, 'speaker_manager', None), 'encoder', None)
            if encoder is None or getattr(encoder, '_input_device_routed', False):
                continue
            encoder.compute_embedding = _on_encoder_device(encoder)
            encoder._input_device_routed = True

    @contextmanager
    def _fill_coqui_languages(self)->Iterator[None]:
        from TTS.tts.utils.languages import LanguageManager
        init_from_config = LanguageManager.init_from_config
        engine_langs = default_engine_settings.get(self.session.get('tts_engine'), {}).get('languages', {})
        language = next((code for code in (self.language_iso1, engine_langs.get(self.language)) if code and len(code) == 2), self.language)
        def init_with_languages(config:'BaseTTSConfig')->'LanguageManager':
            if not config.languages:
                dataset_languages = sorted({dataset.get('language') for dataset in config.datasets if dataset.get('language')})
                fallback = config.phoneme_language or language
                config.languages = dataset_languages or ([fallback] if fallback else [])
            return init_from_config(config)
        LanguageManager.init_from_config = staticmethod(init_with_languages)
        try:
            yield
        finally:
            LanguageManager.init_from_config = staticmethod(init_from_config)

    def _purge_partial_coqui_model(self, model_name:str)->None:
        try:
            from TTS.utils.manage import ModelManager
            manager = ModelManager(progress_bar=False)
            items = [(model_name, *manager._set_model_item(model_name))]
            vocoder_name = items[0][1].get('default_vocoder')
            if vocoder_name:
                items.append((vocoder_name, *manager._set_model_item(vocoder_name)))
        except Exception:
            return
        for name, model_item, model_full_name, model in items:
            if 'repo_id' in model_item or model in ['tortoise-v2', 'bark', 'knnvc']:
                continue
            output_path = manager.output_prefix / model_full_name
            if not output_path.is_dir():
                continue
            try:
                manager._find_files(output_path)
            except ValueError:
                msg = legends['msg_partial_model_removed'].format(model=name, path=output_path)
                print(msg)
                shutil.rmtree(output_path, ignore_errors=True)

    def _load_api(self, key:str, model_path:str, device:str)->Any:
        try:
            with _lock:
                from TTS.api import TTS as TTSEngine
                import torch
                import torch.nn as nn
                engine = loaded_tts.get(key)
                target_dev = torch.device(device)
                is_cuda = target_dev.type == 'cuda'
                progress_bar = None
                if not engine:
                    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                    tqdm_token = None
                    if progress_bar is not None:
                        from gradio.context import LocalContext
                        msg = legends['msg_loading_model'].format(model=key)
                        progress_bar((0, 3), desc=msg)
                        tqdm_token = LocalContext.progress.set(tqdm_progress(msg))
                    self._purge_partial_coqui_model(model_path)
                    try:
                        with self._fill_coqui_languages():
                            engine = TTSEngine(model_path)
                    except BaseException:
                        self._purge_partial_coqui_model(model_path)
                        raise
                    finally:
                        if tqdm_token is not None:
                            LocalContext.progress.reset(tqdm_token)
                    load_error = None
                    if progress_bar is not None:
                        msg = legends['msg_moving_model'].format(model=key, device=device)
                        progress_bar((1, 3), desc=msg)
                    try:
                        engine = engine.to(device)
                    except Exception as e:
                        load_error = f'{e}'
                        engine = None
                    if load_error is not None:
                        self.cleanup_memory()
                        raise RuntimeError(f'TTSEngine({model_path}).to({device}) failed: {load_error}')
                if not engine:
                    raise RuntimeError('TTSEngine returned None')
                if progress_bar is not None:
                    msg = legends['msg_checking_weights'].format(model=key, device=device)
                    progress_bar((2, 3), desc=msg)
                for syn_attr in ('synthesizer', 'voice_converter'):
                    syn = getattr(engine, syn_attr, None)
                    if syn is None:
                        continue
                    syn.use_cuda = is_cuda
                    for _, m in syn.named_modules():
                        m.to(device)
                        m.eval()
                        for pname, p in list(m.named_parameters(recurse=False)):
                            if p.device != target_dev:
                                with torch.no_grad():
                                    new_p = nn.Parameter(p.data.to(device), requires_grad=p.requires_grad)
                                setattr(m, pname, new_p)
                        for bname, b in list(m.named_buffers(recurse=False)):
                            if b.device != target_dev:
                                persistent = bname not in m._non_persistent_buffers_set
                                m.register_buffer(bname, b.to(device), persistent=persistent)
                    self._route_speaker_encoder_input(syn)
                # --- UNIVERSAL XPU WORKAROUND ---
                # Automatically finds and patches any Coqui HiFi-GAN vocoder 
                # (XTTS, VITS, YourTTS, etc.) to run on CPU and bypass oneDNN JIT bugs.
                from lib.classes.tts_engines.common.xpu_workarounds import patch_coqui_hifigan_for_xpu
                engine = patch_coqui_hifigan_for_xpu(engine)
                # ----------------------------------
                # MPS on macOS < 15.1: no convolution output over 65536 samples, the waveform stages run on CPU
                from lib.classes.tts_engines.common.mps_workarounds import patch_coqui_convs_for_mps
                engine = patch_coqui_convs_for_mps(engine)
                # coqui-tts' GPT inference (Tortoise here) on transformers >= 5.24: the cache under its new name
                from lib.classes.tts_engines.common.transformers_workarounds import patch_coqui_gpt_cache
                patch_coqui_gpt_cache()
                vram_dict = VRAMDetector().detect_vram(self.session['device'], self.session['script_mode'])
                self.session['free_vram_gb'] = vram_dict.get('free_vram_gb', 0)
                models_loaded_size_gb = self._loaded_tts_size_gb(loaded_tts)
                if self.session['free_vram_gb'] > models_loaded_size_gb:
                    loaded_tts[key] = engine
                if progress_bar is not None:
                    msg = legends['msg_model_loaded'].format(model=key)
                    progress_bar((3, 3), desc=msg)
                return engine
        except Exception as e:
            error = f'_load_api() error: {e}'
            print(error)
            raise

    def _load_checkpoint(self,**kwargs:Any)->Any:
        try:
            with _lock:
                key = kwargs.get('key')
                device = kwargs.get('device', 'cpu')
                engine_name = kwargs.get('tts_engine', None)
                checkpoint_path = kwargs.get('checkpoint_path')
                config_path = kwargs.get('config_path', None)
                vocab_path = kwargs.get('vocab_path', None)
                progress_bar = None
                if engine_name == TTS_ENGINES['PIPER']:
                    from piper import PiperVoice
                    from piper.download_voices import download_voice
                    engine = loaded_tts.get(key, False)
                    if engine:
                        return engine
                    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                    if self.session['custom_model'] is None:
                        if progress_bar is not None:
                            msg = legends['msg_downloading_voice'].format(model=key)
                            progress_bar((0, 2), desc=msg)
                        download_voice(Path(self.model_path).stem, Path(self.model_path))
                    if progress_bar is not None:
                        msg = legends['msg_loading_voice'].format(model=key)
                        progress_bar((1, 2), desc=msg)
                    use_cuda = device == devices['CUDA']['proc']
                    engine = PiperVoice.load(checkpoint_path, config_path=config_path, use_cuda=use_cuda, download_dir=os.path.join(tts_dir, engine_name))
                    self._load_piper_g2pw(engine)
                    if use_cuda:
                        self._check_onnx_cuda(engine)
                    if device == devices['CPU']['proc']:
                        self._try_dml(engine, checkpoint_path)
                    if progress_bar is not None:
                        msg = legends['msg_voice_loaded'].format(model=key)
                        progress_bar((2, 2), desc=msg)
                elif engine_name in tts_engines_from_coqui:
                    import torch
                    import torch.nn as nn
                    engine = loaded_tts.get(key, False)
                    target_dev = torch.device(device)
                    is_cuda = target_dev.type == 'cuda'
                    if not engine:
                        if not checkpoint_path or not os.path.exists(checkpoint_path):
                            error = legends['error_missing_or_invalid'].format(name='checkpoint_path', path=checkpoint_path)
                            raise FileNotFoundError(error)
                        if not config_path or not os.path.exists(config_path):
                            error = legends['error_missing_or_invalid'].format(name='config_path', path=config_path)
                            raise FileNotFoundError(error)
                        progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                        if progress_bar is not None:
                            msg = legends['msg_reading_checkpoint'].format(model=key)
                            progress_bar((0, 3), desc=msg)
                        if engine_name == TTS_ENGINES['XTTS']:
                            from TTS.tts.configs.xtts_config import XttsConfig
                            from TTS.tts.models.xtts import Xtts
                            config = XttsConfig()
                            config.models_dir = tts_dir
                            config.load_json(config_path)
                            engine = Xtts(config)
                            engine.load_checkpoint(
                                config,
                                checkpoint_path = checkpoint_path,
                                vocab_path = vocab_path,
                                eval = True
                            )
                        elif engine_name == TTS_ENGINES['VITS']:
                            from TTS.api import TTS as TTSEngine
                            with self._fill_coqui_languages():
                                engine = TTSEngine(model_path=checkpoint_path, config_path=config_path, progress_bar=False)
                        elif engine_name == TTS_ENGINES['FAIRSEQ']:
                            from TTS.utils.synthesizer import Synthesizer
                            if not vocab_path or not os.path.exists(vocab_path):
                                error = legends['error_missing_or_invalid'].format(name='vocab_path', path=vocab_path)
                                raise FileNotFoundError(error)
                            with self._fill_coqui_languages():
                                syn = Synthesizer(tts_checkpoint=checkpoint_path, use_cuda=False)
                            class _FairseqEngine(nn.Module):
                                def __init__(self, synthesizer:'Synthesizer'):
                                    super().__init__()
                                    self.synthesizer = synthesizer
                                    self.output_sample_rate = synthesizer.output_sample_rate
                                def tts(self, text:str, **_:Any)->Any:
                                    return self.synthesizer.tts(text)
                                def tts_to_file(self, text:str, file_path:str, **_:Any)->str:
                                    wav = self.synthesizer.tts(text)
                                    self.synthesizer.save_wav(wav, file_path)
                                    return file_path
                            engine = _FairseqEngine(syn)
                        else:
                            error = f'_load_checkpoint(): unsupported tts_engine {engine_name}'
                            raise ValueError(error)
                    if engine:
                        if progress_bar is not None:
                            msg = legends['msg_moving_model'].format(model=key, device=device)
                            progress_bar((1, 3), desc=msg)
                        engine.to(device)
                        engine.eval()
                        if progress_bar is not None:
                            msg = legends['msg_checking_weights'].format(model=key, device=device)
                            progress_bar((2, 3), desc=msg)
                        ## Walk the actual weight-bearing module(s).
                        ## XTTS / fairseq shim: engine itself is an nn.Module that owns the params.
                        ## VITS via TTS API: weights live inside engine.synthesizer (TTS class doesn't register it as a submodule).
                        walk_targets = []
                        syn = getattr(engine, 'synthesizer', None)
                        if syn is not None:
                            syn.use_cuda = is_cuda
                            walk_targets.append(syn)
                        else:
                            walk_targets.append(engine)
                        for tgt in walk_targets:
                            for _, m in tgt.named_modules():
                                m.to(device)
                                m.eval()
                                for pname, p in list(m.named_parameters(recurse=False)):
                                    if p.device != target_dev:
                                        with torch.no_grad():
                                            new_p = nn.Parameter(p.data.to(device), requires_grad=p.requires_grad)
                                        setattr(m, pname, new_p)
                                for bname, b in list(m.named_buffers(recurse=False)):
                                    if b.device != target_dev:
                                        persistent = bname not in m._non_persistent_buffers_set
                                        m.register_buffer(bname, b.to(device), persistent=persistent)
                            self._route_speaker_encoder_input(tgt)
                    # --- UNIVERSAL XPU WORKAROUND ---
                    # Automatically finds and patches any Coqui HiFi-GAN vocoder 
                    # (XTTS, VITS, YourTTS, etc.) to run on CPU and bypass oneDNN JIT bugs.
                    from lib.classes.tts_engines.common.xpu_workarounds import patch_coqui_hifigan_for_xpu
                    engine = patch_coqui_hifigan_for_xpu(engine)
                    # ----------------------------------
                    # MPS on macOS < 15.1: no convolution output over 65536 samples, the waveform stages run on CPU
                    from lib.classes.tts_engines.common.mps_workarounds import patch_coqui_convs_for_mps
                    engine = patch_coqui_convs_for_mps(engine)
                    # coqui-tts' GPT inference (XTTS here) on transformers >= 5.24: the cache under its new name
                    from lib.classes.tts_engines.common.transformers_workarounds import patch_coqui_gpt_cache
                    patch_coqui_gpt_cache()
                    vram_dict = VRAMDetector().detect_vram(self.session['device'], self.session['script_mode'])
                    self.session['free_vram_gb'] = vram_dict.get('free_vram_gb', 0)
                    models_loaded_size_gb = self._loaded_tts_size_gb(loaded_tts)
                    if self.session['free_vram_gb'] > models_loaded_size_gb:
                        loaded_tts[key] = engine
                    if progress_bar is not None:
                        msg = legends['msg_model_loaded'].format(model=key)
                        progress_bar((3, 3), desc=msg)
                return engine
        except Exception as e:
            error = f'_load_checkpoint() error: {e}'
            print(error)
            raise

    def _load_engine_zs(self, device:str)->Any:
        try:
            # a CPU device: kNN-VC (default_vc_model_cpu, common/knnvc.py), the audio.cpp models take seconds per second of
            # speech there. Else the model this language gets: one that speaks the text (task "tts") only in its engine's
            # languages, its fallback for the others (VoiceConversion falls back the same way)
            on_cpu = device == devices['CPU']['proc']
            if on_cpu:
                vc_model = default_vc_model_cpu.rsplit('/', 1)[-1]
                # told before the load: kNN-VC's first start downloads WavLM-Large (1.2 GB)
                self._alert_vc(vc_model)
            else:
                vc_cfg = TTS_VOICE_CONVERSION[self.tts_zs_key]
                vc_model = self.tts_zs_key if vc_cfg['task'] == 'vc' or getattr(self, 'language', None) in default_engine_settings[vc_cfg['engine']]['languages'] else vc_cfg['fallback']
            msg = legends['msg_loading_zeroshot'].format(model=vc_model)
            print(msg)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            if progress_bar is not None:
                progress_bar(0.0, desc=msg)
            self.cleanup_memory()
            # under the load lock: two threads of one engine reaching their first voice file at once start one worker
            with _lock:
                engine_zs = loaded_tts.get(self.tts_zs_key, False)
                # a VC worker that died (server crash, killed), or one running another model for this key (the cached one
                # fell back for another language): started again below. A kNN-VC that took over from this GPU device is kept
                serves = getattr(engine_zs, 'vc_model', vc_model) == vc_model or (isinstance(engine_zs, KnnVC) and engine_zs.device_wanted == self.session['device'])
                if isinstance(engine_zs, SubprocessPipe) and (engine_zs.process is None or engine_zs.process.poll() is not None or not serves):
                    loaded_tts.pop(self.tts_zs_key, None)
                    engine_zs.stop()
                    engine_zs = False
                if not engine_zs:
                    # kNN-VC's torch worker on CPU, else default_vc_model on audio.cpp's server (common/voice_conversion.py),
                    # kNN-VC again when no GPU package runs it on this machine: the audio.cpp model on CPU would take seconds
                    # per second of speech. Always cached, whatever the free VRAM: unload_tts_manager() / cleanup_models_cache()
                    # stop it through loaded_tts
                    if on_cpu:
                        engine_zs = KnnVC(self.session)
                    else:
                        try:
                            engine_zs = VoiceConversion(self.session)
                        except VoiceConversion.GpuUnavailable as e:
                            print(f'VoiceConversion: {e}')
                            engine_zs = KnnVC(self.session)
                            msg = legends['msg_vc_knnvc_fallback'].format(engine=self.session['tts_engine'], vc_model=vc_model, device=self.session['device'].upper(), new_vc_model=engine_zs.vc_model)
                            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
                            if show_alert is not None:
                                show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
                            else:
                                print(msg)
                    loaded_tts[self.tts_zs_key] = engine_zs
                # every engine with a voice conversion stage loads it here, on its first sentence that needs it: told with
                # the model it really runs (a GPU device that fell back to kNN-VC included; a CPU one was told above)
                self._alert_vc(getattr(engine_zs, 'vc_model', vc_model))
            if engine_zs:
                self.session['model_zs_cache'] = self.tts_zs_key
                msg = legends['msg_zeroshot_loaded'].format(model=self.tts_zs_key)
                return engine_zs
        except Exception as e:
            error = f'_load_engine_zs() error: {e}'
            raise ValueError(error)

    def _sanitize_sampling_params(self, params:dict)->dict:
        # A zero/negative temperature divides the logits by ~0 and a top_k/top_p of 0
        # masks every candidate: both hand torch.multinomial() an all-inf or all-zero
        # row, which raises the same error fp16 overflow does.
        out:dict = dict(params)
        if 'temperature' in out:
            out['temperature'] = max(float(out['temperature']), 1e-2)
        if 'top_p' in out:
            out['top_p'] = min(max(float(out['top_p']), 1e-3), 1.0)
        if 'top_k' in out:
            out['top_k'] = max(int(out['top_k']), 1)
        if 'repetition_penalty' in out:
            out['repetition_penalty'] = max(float(out['repetition_penalty']), 1.0)
        if 'length_penalty' in out:
            out['length_penalty'] = max(float(out['length_penalty']), 0.1)
        if 'num_beams' in out:
            out['num_beams'] = max(int(out['num_beams']), 1)
        return out

    def _finite_logits_guard(self)->Any:
        # logits_processor for the XTTS GPT's hf generate(). It samples with torch.multinomial(), which checks the
        # probabilities with _assert_async: a RuntimeError on CPU, a device-side assert on CUDA / ROCm, the sticky
        # error that loses the GPU context of the whole process (gpu_fault_re, the alert asking to restart), reported
        # by a later innocent op (crash reports like de318b729a075baa: a GPT2 addmm). _xtts_inference()'s fp32 retry
        # on 'probability tensor' never got it on a GPU. generate() runs custom processors before the temperature /
        # top-k / top-p warpers: a row whose max is not finite (a NaN, a +inf or not one finite logit) gives softmax a
        # NaN, so it raises here before any kernel samples it. One sync per step, generate() syncs per step anyway
        import torch
        from transformers import LogitsProcessorList
        step = [0]

        def finite_logits(input_ids:'torch.LongTensor', scores:'torch.FloatTensor')->'torch.FloatTensor':
            step[0] += 1
            if not bool(torch.isfinite(scores.amax(dim=-1)).all()):
                error = f'GPT gave non-finite logits (nan / inf) at step {step[0]}'
                raise NonFiniteLogits(error)
            return scores

        return LogitsProcessorList([finite_logits])

    def _finite_latents(self, gpt_cond_latent:Any, speaker_embedding:Any)->bool:
        # XTTS get_conditioning_latents(sound_norm_refs=True) divides the voice by its peak: a voice of digital silence
        # (demucs vocals of a clip without speech) or with NaN samples gives NaN latents, then NaN logits at step 1
        import torch
        return bool(torch.isfinite(gpt_cond_latent).all()) and bool(torch.isfinite(speaker_embedding).all())

    def _xtts_latents(self, engine:Any, voice:str)->tuple:
        # engine.get_conditioning_latents(), once more without MIOpen when MIOpen fails (crash report 881a2a3cf4448572:
        # miopenStatusUnknownError in the batch norm of the speaker encoder, RX 7900 XTX on Linux). On ROCm builds
        # torch.backends.cudnn is MIOpen: off routes the ops to native ATen kernels. The global flag and not
        # torch.batch_norm's cudnn_enabled argument: torch picks the backend from the flag alone. For this call only, so
        # MIOpen stays on for the inference that runs after. Retried out of the except: its traceback would keep the
        # failed pass's tensors on the GPU. A failure without MIOpen is raised as is
        import torch
        try:
            return engine.get_conditioning_latents(audio_path=[voice], load_sr=24000, sound_norm_refs=True)
        except RuntimeError as e:
            if 'miopenStatus' not in str(e):
                raise
            error = str(e).strip().splitlines()[0]
        msg = legends['msg_miopen_failed'].format(e=error)
        print(msg)
        bug_reporter.event(f'MIOpen failed in get_conditioning_latents(), retried without it: {error}')
        # the flag is the process's: two sessions retrying at once would restore each other's False
        with _miopen_lock:
            cudnn_enabled = torch.backends.cudnn.enabled
            torch.backends.cudnn.enabled = False
            try:
                return engine.get_conditioning_latents(audio_path=[voice], load_sr=24000, sound_norm_refs=True)
            finally:
                torch.backends.cudnn.enabled = cudnn_enabled

    def _xtts_inference(self, engine:Any, device:str, text:str, gpt_cond_latent:Any, speaker_embedding:Any, params:dict)->dict|bool:
        import torch
        device_type = torch.device(device).type
        dtypes:list = []
        # venv engines (their model runs in a worker, never through _apply_gpu_policy) have no amp_dtype: the
        # builtin voice conversion then runs xtts in fp32
        amp_dtype = getattr(self, 'amp_dtype', torch.float32)
        if amp_dtype != torch.float32:
            dtypes.append(amp_dtype)
        dtypes.append(torch.float32)
        for dtype in dtypes:
            try:
                with torch.no_grad():
                    with torch.autocast(device_type=device_type, dtype=dtype, enabled=(dtype != torch.float32)):
                        result = engine.inference(
                            text=text,
                            language=self.language_iso1,
                            gpt_cond_latent=gpt_cond_latent,
                            speaker_embedding=speaker_embedding,
                            logits_processor=self._finite_logits_guard(),
                            **params,
                        )
            except RuntimeError as e:
                # on CUDA the sampler's own 'probability tensor' error is a device-side assert: only the guard gets here
                msg = str(e).lower()
                if not isinstance(e, NonFiniteLogits) and 'probability tensor' not in msg and 'nan' not in msg and 'inf' not in msg:
                    raise
                error = f'_xtts_inference() {dtype} sampling collapsed ({e}); retrying in float32'
                print(error)
                self.cleanup_memory()
                continue
            wav = result.get('wav') if isinstance(result, dict) else None
            if wav is None:
                error = f'_xtts_inference() {dtype} returned no waveform'
                print(error)
                continue
            if not torch.isfinite(self._tensor_type(wav)).all():
                error = f'_xtts_inference() {dtype} produced non-finite audio; retrying in float32'
                print(error)
                self.cleanup_memory()
                continue
            return result
        return False

    def _voice_in_language(self, voice:str)->tuple:
        # where the voice lives in the TTS language: the same path under voices/<lang> instead of voices/<its lang>
        # (eng→fra, zho→fra...). Voices converted this way are always absolute paths under voices_dir
        lang_dir = 'con-' if self.language == 'con' else self.language  # CON is a reserved name on windows
        voices_root = Path(voices_dir)
        try:
            rel = Path(voice).relative_to(voices_root)
        except ValueError:
            error = f'_voice_in_language() error: {voice} is not under {voices_dir}'
            return None, error
        if len(rel.parts) < 2:
            error = f'_voice_in_language() error: unexpected voice layout for {voice}'
            return None, error
        return str(voices_root.joinpath(lang_dir, *rel.parts[1:])), None

    def _check_xtts_builtin_speakers(self, current_voice:str, speaker:str)->str|bool:
        new_current_voice = ''
        proc_current_voice = ''
        try:
            import torch
            import torchaudio
            import numpy as np
            voice_parts = Path(current_voice).parts
            if (self.language in voice_parts or speaker in default_engine_settings[TTS_ENGINES['BARK']]['voices'] or self.language == 'eng'):
                if os.path.exists(current_voice):
                    return current_voice
            xtts = TTS_ENGINES['XTTS']
            if self.language in default_engine_settings[xtts].get('languages', {}):
                target_voice, error = self._voice_in_language(current_voice)
                if target_voice is None:
                    print(error)
                    return False
                # converted before (the GUI voice preview, an earlier conversion): the same voice the user heard, not a
                # new XTTS take of it (its sampling differs on every run)
                if os.path.exists(target_voice):
                    return target_voice
                default_text_file = os.path.join(voices_dir, self.language, 'default.txt')
                if os.path.exists(default_text_file):
                    msg = legends['msg_converting_builtin_voice'].format(lang=self.language)
                    print(msg)
                    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                    if progress_bar is not None:
                        progress_bar(0.0, desc=msg)
                    key = f'{xtts}-internal'
                    # the XTTS base model converting a voice with its own model (same cache key): already loaded on its
                    # device, it stays there. Moved back to CPU it spoke the whole book on CPU, and reloaded when the
                    # free VRAM had left it out of loaded_tts
                    own_engine = key == self.tts_key
                    default_text = Path(default_text_file).read_text(encoding='utf-8')
                    self.cleanup_memory()
                    engine = loaded_tts.get(key, False) or (self.engine if own_engine else False)
                    if not engine:
                        vram_dict = VRAMDetector().detect_vram(self.session['device'], self.session['script_mode'])
                        self.session['free_vram_gb'] = vram_dict.get('free_vram_gb', 0)
                        models_loaded_size_gb = self._loaded_tts_size_gb(loaded_tts)
                        if self.session['free_vram_gb'] <= models_loaded_size_gb:
                            cached = loaded_tts.pop(self.tts_key, None)
                            if isinstance(cached, SubprocessPipe):
                                # persistent worker: stop it, the reload below starts a new one
                                cached.stop()
                            cached = None
                        hf_repo = default_engine_settings[xtts]['repo']
                        hf_sub = ''
                        config_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f"{hf_sub}{default_engine_settings[xtts]['files'][0]}", cache_dir=self.cache_dir)
                        checkpoint_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f"{hf_sub}{default_engine_settings[xtts]['files'][1]}", cache_dir=self.cache_dir)
                        vocab_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f"{hf_sub}{default_engine_settings[xtts]['files'][2]}", cache_dir=self.cache_dir)
                        engine = self._load_checkpoint(tts_engine=xtts, key=key, checkpoint_path=checkpoint_path, config_path=config_path, vocab_path=vocab_path)
                    if engine:
                        # XTTS is a torch model, the session device is the TTS engine's: a native engine (audio.cpp,
                        # zonos) session can be Vulkan, and torch has no Vulkan device. Moving the latents or XTTS there
                        # segfaults in Tensor.to() (+vulkan wheel, macOS MoltenVK), so Vulkan runs XTTS on CPU, as in
                        # VoiceExtractor and InterludeGenerator. ROCm and Jetson torch are 'cuda'
                        torch_procs = {
                            devices['CUDA']['proc']: devices['CUDA']['proc'],
                            devices['ROCM']['proc']: devices['CUDA']['proc'],
                            devices['JETSON']['proc']: devices['CUDA']['proc'],
                            devices['MPS']['proc']: devices['MPS']['proc'],
                            devices['XPU']['proc']: devices['XPU']['proc'],
                        }
                        device = torch_procs.get(self.session['device'], devices['CPU']['proc'])
                        if speaker in default_engine_settings[xtts]['voices'].keys():
                            gpt_cond_latent, speaker_embedding = self.xtts_speakers[default_engine_settings[xtts]['voices'][speaker]].values()
                        else:
                            gpt_cond_latent, speaker_embedding = self._xtts_latents(engine, current_voice)
                        # speakers_xtts.pth ships CPU tensors and is not guaranteed fp32;
                        # pin both to the compute device in fp32 before the GPT sees them.
                        gpt_cond_latent = self._tensor_type(gpt_cond_latent).to(device=device, dtype=torch.float32)
                        speaker_embedding = self._tensor_type(speaker_embedding).to(device=device, dtype=torch.float32)
                        if not self._finite_latents(gpt_cond_latent, speaker_embedding):
                            error = f'_check_xtts_builtin_speakers() error: non-finite conditioning latents for {speaker}'
                            print(error)
                            return False
                        fine_tuned_params = {
                            key.removeprefix('xtts_'): cast_type(self.session[key])
                            for key, cast_type in {
                                'xtts_temperature': float,
                                #'xtts_codec_temperature': float,
                                'xtts_length_penalty': float,
                                'xtts_num_beams': int,
                                'xtts_repetition_penalty': float,
                                #'xtts_cvvp_weight': float,
                                'xtts_top_k': int,
                                'xtts_top_p': float,
                                'xtts_speed': float,
                                #'xtts_gpt_cond_len': int,
                                #'xtts_gpt_batch_size': int,
                                'xtts_enable_text_splitting': bool
                            }.items()
                            if self.session.get(key) is not None
                        }
                        fine_tuned_params = self._sanitize_sampling_params(fine_tuned_params)
                        # back where it was after: CPU when loaded here, an XTTS cached on its GPU (a session reading with
                        # it) stays there, the XTTS engine reuses it from loaded_tts without moving it
                        try:
                            found_device = next(engine.parameters()).device
                        except Exception:
                            found_device = devices['CPU']['proc']
                        if not own_engine:
                            engine.to(device)
                        try:
                            result = self._xtts_inference(engine, device, default_text.strip(), gpt_cond_latent, speaker_embedding, fine_tuned_params)
                        finally:
                            if not own_engine:
                                engine.to(found_device)
                        if not result:
                            error = f'_check_xtts_builtin_speakers() error: inference produced no usable audio for {speaker} in {self.language}'
                            print(error)
                            return False
                        audio_sentence = result.get('wav')
                        if torch.is_tensor(audio_sentence):
                            audio_sentence = audio_sentence.detach().cpu()
                        if is_audio_data_valid(audio_sentence):
                            sourceTensor = self._tensor_type(audio_sentence)
                            audio_tensor = sourceTensor.clone().detach().unsqueeze(0).cpu()
                            if audio_tensor is not None and audio_tensor.numel() > 0:
                                new_current_voice = target_voice
                                os.makedirs(os.path.dirname(new_current_voice), exist_ok=True)
                                proc_current_voice = new_current_voice.replace('.wav', '_temp.wav')
                                #torchaudio.save(proc_current_voice, audio_tensor, default_engine_settings[xtts]['samplerate'])
                                if not self.audio_save(proc_current_voice, audio_tensor, default_engine_settings[xtts]['samplerate']):
                                    error = f'audio_save() error: cannot save {proc_current_voice}'
                                    print(error)
                                    Path(proc_current_voice).unlink(missing_ok=True)
                                    return False
                                if normalize_audio(proc_current_voice, new_current_voice, default_audio_proc_samplerate, self.session['is_gui_process']):
                                    del audio_sentence, sourceTensor, audio_tensor
                                    Path(proc_current_voice).unlink(missing_ok=True)
                                    gc.collect()
                                    if not own_engine:
                                        self.engine = loaded_tts.get(self.tts_key, False)
                                        if not self.engine:
                                            self.engine = self.load_engine()
                                    return new_current_voice
                                else:
                                    error = 'normalize_audio() error:'
                            else:
                                error = f'No audio waveform found in _check_xtts_builtin_speakers() result: {result}'
                        else:
                            error = f'_check_xtts_builtin_speakers() error: invalid audio for {speaker} in {self.language}'
                    else:
                        error = f'_check_xtts_builtin_speakers() error: {xtts} is False'
                    print(error)
                    return False
                # no translated default.txt: the voice stays in english, as the message says, not a failed conversion
                error = legends['error_translated_default_text'].format(file=default_text_file)
                print(error)
                return current_voice
            else:
                return current_voice
        except Exception as e:
            error = f'_check_xtts_builtin_speakers() error: {e}'
            if new_current_voice:
                Path(new_current_voice).unlink(missing_ok=True)
            if proc_current_voice:
                Path(proc_current_voice).unlink(missing_ok=True)
            print(error)
            return False
        
    def _tensor_type(self,audio_data:Any)->'Tensor':
        import torch
        import numpy as np
        if isinstance(audio_data, torch.Tensor):
            return audio_data
        elif isinstance(audio_data,np.ndarray):
            return torch.from_numpy(audio_data).float()
        elif isinstance(audio_data,list):
            return torch.tensor(audio_data,dtype=torch.float32)
        else:
            raise TypeError(f'_tensor_type() error: Unsupported type for audio_data: {type(audio_data)}')
            
    def _get_resampler(self, orig_sr:int, target_sr:int, device:'torch.device|str'='cpu')->'Resample':
        import torch
        import torchaudio
        dev = torch.device(device) if not isinstance(device, torch.device) else device
        key = (orig_sr, target_sr, str(dev))
        if key not in self.resampler_cache:
            resampler = torchaudio.transforms.Resample(
                orig_freq = orig_sr, new_freq = target_sr
            ).to(dev)
            resampler.eval()
            self.resampler_cache[key] = resampler
        return self.resampler_cache[key]

    def _resample_wav(self, wav_path:str, expected_sr:int)->str:
        import soundfile as sf
        import torch
        data, orig_sr = sf.read(wav_path, dtype='float32', always_2d=True)
        waveform = torch.from_numpy(data.T).contiguous()
        if orig_sr==expected_sr and waveform.size(0)==1:
            return wav_path
        if waveform.size(0)>1:
            waveform = waveform.mean(dim=0, keepdim=True)
        if orig_sr!=expected_sr:
            resampler = self._get_resampler(orig_sr, expected_sr, waveform.device)
            waveform = resampler(waveform)
        wav_tensor = waveform.squeeze(0)
        wav_numpy = wav_tensor.cpu().numpy()
        resample_tmp = os.path.join(self.session['process_dir'],  'tmp')
        os.makedirs(resample_tmp,  exist_ok=True)
        tmp_fh = tempfile.NamedTemporaryFile(dir=resample_tmp,  suffix='.wav',  delete=False)
        tmp_path = tmp_fh.name
        tmp_fh.close()
        sf.write(tmp_path, wav_numpy, expected_sr, subtype='PCM_16')
        return tmp_path

    def _set_voice(self, voice:str|None)->tuple:
        current_voice = (voice if voice is not None else self.models[self.session['fine_tuned']]['voice'])
        if current_voice is None:
            if self.session['custom_model'] is not None:
                voice_file = f"{Path(self.session['custom_model']).stem}.wav"
                current_voice = os.path.join(self.session['custom_model'], voice_file)
        else:
            speaker = Path(current_voice).stem
            xtts = TTS_ENGINES['XTTS']
            # an engine's own speakers (bark npz, piper onnx...) are not voice files to convert. The XTTS built-in ones
            # are, for every engine but XTTS (it speaks them from speakers_xtts.pth in any language, xtts.py
            # _builtin_latents()): voices/eng holds them in english only, _check_xtts_builtin_speakers() speaks them
            # in the TTS language from speakers_xtts.pth
            engine_speakers = {k for engine, settings in default_engine_settings.items() if engine != xtts for k in settings['voices']}
            if self.session['tts_engine'] == xtts:
                engine_speakers.update(default_engine_settings[xtts]['voices'].keys())
            if(
                (speaker not in engine_speakers) and
                (self.session['custom_model_dir'] not in current_voice)
            ):
                # once per voice and engine: a block without its own voice falls back to session['voice'] on every
                # sentence, which core.py convert_chapters2audio() does not rewrite to the converted file
                if self.converted_voices is None:
                    self.converted_voices = {}
                converted_voice = self.converted_voices.get(current_voice)
                if converted_voice is None:
                    converted_voice = self._check_xtts_builtin_speakers(current_voice, speaker)
                    if not converted_voice:
                        error = f"_set_voice() error: Could not create the builtin speaker selected voice in {self.language}"
                        return None, error
                    self.converted_voices[current_voice] = converted_voice
                current_voice = converted_voice
        return current_voice, None

    def _coqui_speakable(self, text:str)->bool:
        # the Coqui model's own tokenizer (its cleaner, phonemizer and vocabulary) keeps at least one symbol of text. A
        # part with letters or digits none of which reach the vocabulary (a word in another script, phonemized to
        # nothing) gave an empty sequence, and the encoder's first convolution died on it: "Kernel size can't be greater
        # than actual input size" (crash report 07a7a42d3a4c36b3, GlowTTS; Tacotron2's encoder alike). Pad, blank, bos
        # and eos are no symbol. A tokenizer that cannot be asked keeps the part
        tokenizer = getattr(getattr(getattr(self.engine, 'synthesizer', None), 'tts_model', None), 'tokenizer', None)
        if tokenizer is None:
            return True
        try:
            chars = tokenizer.characters
            specials = {chars.pad_id, chars.blank_id, chars.bos_id, chars.eos_id}
            return any(token not in specials for token in tokenizer.text_to_ids(text))
        except Exception:
            return True

    def _unspeakable_silence(self)->None:
        # in place of a part _coqui_speakable() turned down: core.py expects an audio file for every sentence with a
        # letter or a digit, and a sentence of such parts only would have none
        import torch
        self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * 0.3)))

    def _split_sentence_on_sml(self, sentence:str)->list[str]:
        parts:list[str] = []
        last = 0
        for m in SML_TAG_PATTERN.finditer(sentence):
            start, end = m.span()
            if start > last:
                text = sentence[last:start]
                if text:
                    parts.append(text)
            parts.append(m.group(0))
            last = end
        if last < len(sentence):
            tail = sentence[last:]
            if tail:
                parts.append(tail)
        return parts

    def _convert_sml(self, sml:str)->tuple:
        import torch
        import numpy as np
        m = SML_TAG_PATTERN.fullmatch(sml)
        if not m:
            error = '_convert_sml SML_TAG_PATTERN error: m is empty'
            return False, error
        tag = m.group('tag')
        close = bool(m.group('close'))
        value = m.group('value')
        assert tag in TTS_SML, f'Unknown SML tag: {tag!r}'
        if tag == 'break':
            silence_time = float(int(np.random.uniform(0.3, 0.5) * 100) / 100)
            self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * silence_time)).clone())
            return True, None
        elif tag == 'pause':
            silence_time = float(value) if value else float(
                int(np.random.uniform(0.6, 1.1) * 100) / 100
            )
            self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * silence_time)).clone())
            return True, None
        elif tag == 'voice':
            if close:
                voice_orig, error = self._set_voice(self.params['block_voice'])
                if voice_orig is None and error is not None:
                    return False, error
                self.params['inline_voice'] = None
                self.params['block_voice'] = self.params['current_voice'] = voice_orig
                return True, None
            if not value:
                error = '_convert_sml() error: voice tag must specify a voice path value'
                return False, error
            inline_voice = os.path.abspath(value)
            if not os.path.exists(inline_voice):
                error = f'_convert_sml() error: voice {inline_voice} does not exist!'
                return False, error
            self.params['inline_voice'] = self.params['current_voice'] = inline_voice
            return True, None
        elif tag == 'emotion':
            if close:
                self.params['inline_emotion'] = None
                return True, None
            # ZONOS2 sliders: [emotion:sad] (full) or a mix [emotion:sad=0.7,angry=0.2], scaled by
            # 1/max(1, sum of |weights|) so a mix never adds up above full; Zonos v0.1 names work through
            # aliases / map (fear, disgust on the valence/arousal axes, neutral/other = plain voice)
            # zonos3 adds its own directions (scared, disgusted, calm, confused) and maps fear/disgust onto them
            tts_engine = self.session.get('tts_engine')
            names = TTS_SML['emotion']['values'] + TTS_SML['emotion'].get('engine_values', {}).get(tts_engine, [])
            aliases = TTS_SML['emotion']['aliases']
            mapping = {**TTS_SML['emotion'].get('map', {}), **TTS_SML['emotion'].get('engine_map', {}).get(tts_engine, {})}
            weights = {}
            for item in [p for p in re.split(r'[,\s]+', (value or '').strip().lower()) if p]:
                key, _, weight = item.partition('=')
                key = aliases.get(key.strip(), key.strip())
                try:
                    if key not in names and key not in mapping:
                        raise ValueError(key)
                    weights[key] = float(weight) if weight else 1.0
                except ValueError:
                    weights = None
                    break
            if not weights:
                # cosmetic tag: a typo must not abort a whole book, keep the current emotion
                print(legends['msg_sml_emotion_ignored'].format(value=value, values=', '.join(names + list(aliases) + list(mapping))))
                return True, None
            scale = 1.0 / max(1.0, sum(abs(w) for w in weights.values()))
            emotion = {}
            for key, w in weights.items():
                for name, v in (mapping[key] if key in mapping else {key: 1.0}).items():
                    emotion[name] = emotion.get(name, 0.0) + v * w * scale
            # an empty dict ([emotion:neutral]) is the plain voice for the passage, not "no tag"
            self.params['inline_emotion'] = {k: round(max(-1.0, min(1.0, v)), 4) for k, v in emotion.items() if abs(v) > 1e-4}
            return True, None
        elif tag == 'ipa':
            if close:
                value = '' # TODO: get the value between tag [ipa] and close [/ipa]
            return True, None
        else:
            error = legends['error_sml_not_recognized']
            return False, error
            
    def audio_save(self, sentence_file, segment_tensor:any, samplerate:int)->bool:
        import soundfile as sf
        formats = {"wav": "FLOAT", "flac": "PCM_24", "ogg": "VORBIS"}
        path = os.fspath(sentence_file)
        fmt = os.path.splitext(path)[1].lstrip('.').lower()
        if fmt not in formats:
            raise ValueError(f'audio_save: format {fmt!r} not in {tuple(formats)}')
        audio_np = segment_tensor.detach().cpu().numpy().squeeze(0)
        # libsndfile truncates silently when the target filesystem fills up mid-write; soundfile then trips its own
        # guard `assert written == len(data)` and raises a bare AssertionError(''), which reaches the bug tracker as
        # an empty 'audio_save(...): '. write to a temp file in the same dir first, so the failure is caught before
        # anything partial is left, and check the free space afterwards: a short write with little space left is a
        # full disk, not a corrupt sample
        # keep the extension: soundfile takes the container format from it when no format is passed
        tmp_path = f'{path}.tmp{os.getpid()}{os.path.splitext(path)[1]}'
        try:
            try:
                sf.write(tmp_path, audio_np, samplerate, subtype=formats[fmt])
            except Exception as e:
                # remove any partial file from a failed write
                if os.path.exists(tmp_path):
                    try:
                        os.remove(tmp_path)
                    except OSError:
                        pass
                folder = os.path.dirname(path)
                # libsndfile reports a full disk as a bare "System error." or as a short write (the AssertionError
                # above). The open refused: its errno says it (no space, inodes or quota used up). A short write: the
                # space left on the target drive (a sentence file is a few MB at most, so below 100 MB the write
                # failed for lack of space)
                os_error = sndfile_os_error(tmp_path, e)
                if os_error is not None:
                    disk_full = os_error.errno in disk_full_errnos
                else:
                    try:
                        disk_full = shutil.disk_usage(folder).free < 100 * 1024 ** 2
                    except OSError:
                        disk_full = False
                if disk_full:
                    raise OSError(errno.ENOSPC, legends['error_disk_full_audio'].format(dir=folder)) from e
                # soundfile's short-write guard raises a bare AssertionError('') (the assert has no message), so
                # f'... {e}' alone reaches the bug tracker as an empty 'audio_save(...): '. Name the exception type
                # and add a hint when it carries no message of its own; str(e) is kept verbatim when it does
                detail = str(e).strip() or f'{type(e).__name__}: libsndfile wrote fewer bytes than expected (disk full, quota, or a truncated/temp filesystem)'
                if os_error is not None:
                    # the folder gone: removed during the conversion, the block's earlier sentences were saved in it
                    cause = f'{folder} no longer exists, removed during the conversion' if os_error.errno == errno.ENOENT and not os.path.isdir(folder) else os_error.strerror
                    detail = f'{detail} ({cause})'
                raise RuntimeError(f'audio_save({path}): {detail}') from e
            os.replace(tmp_path, path)
        except OSError as e:
            # the rename failing is still the save failing: keep the temp file cleanup and the same error classes
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass
            # a quota used up (EDQUOT) is a full disk too: keep it an OSError(ENOSPC) so the caller's disk-full
            # handling (core.py catches errno.ENOSPC) and the bug reporter's still see it
            if e.errno in disk_full_errnos:
                raise OSError(errno.ENOSPC, legends['error_disk_full_audio'].format(dir=os.path.dirname(path))) from e
            raise RuntimeError(f'audio_save({path}): {e}') from e
        return True

    def log_exception(self,where:str, e:Exception)->str:
        import traceback
        traceback.print_exc()
        session = getattr(self, 'session', None)
        bug_reporter.report(f'{where}: {e}', session)
        # a GPU fault here leaves the GPU unusable in this process: kept, so that the conversion ends on the alert
        # asking to restart and the next one stops before loading anything on the GPU
        if session is not None:
            gpu_fault(e, session.get('device'))
        return f'{where}: {e}'

class XttsVoiceConverter(TTSUtils):
    # the voice conversion of TTSUtils._set_voice() with no TTS engine loaded: the first step of a conversion
    # (core.py translate_voice()) speaks an eng voice in the XTTS language before the ebook and the TTS engine

    def __init__(self, session:Any)->None:
        self.session = session
        self.cache_dir = tts_dir
        self.tts_key = None
        self.engine = None
        self.language = session.get('language')
        self.language_iso1 = session.get('language_iso1')
        if session.get('translate_enabled'):
            if session.get('translate'):
                self.language = session['translate']
            if session.get('translate_iso1'):
                self.language_iso1 = session['translate_iso1']
        self.xtts_speakers = self._load_xtts_builtin_list()

    def load_engine(self)->None:
        # no TTS engine to get back after the conversion
        return None

    def convert(self, voice:str)->str|bool:
        return self._check_xtts_builtin_speakers(voice, Path(voice).stem)
