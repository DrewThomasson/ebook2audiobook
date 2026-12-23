# Shared by the workers, which import it from beside them: python puts a script's own folder first on sys.path, and e2a
# starts every worker as a script (SubprocessPipe: <python> -u workers/<engine>_worker.py). It runs inside each torch
# engine's own venv, and on e2a's own python for audiocpp, zonos2, zonos3 and knnvc: standard library only at import,
# nothing from e2a. torch is passed in, as the worker imported it
import os, sys, types, signal, platform, functools, importlib
from typing import Any, Callable, TextIO, BinaryIO

def exit_on_sigint()->None:
    # the terminal sends Ctrl+C to the whole process group: the worker gets it with e2a, and if it comes before e2a's exit
    # closes stdin, KeyboardInterrupt ended the worker with a traceback in e2a's log. It exits quietly instead, at once
    # (ignoring Ctrl+C would leave it running to the end of its request) and through its finally blocks, which further
    # Ctrl+C no longer cut short. 130 = ended by Ctrl+C, as a shell says it (bug_reporter.py's interrupt_codes). Called
    # first in every worker's main()
    def on_sigint(*_:Any)->None:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        sys.exit(130)
    signal.signal(signal.SIGINT, on_sigint)

def stdout_to_stderr()->TextIO:
    # the protocol owns a private copy of fd 1, returned; fd 1 itself is pointed at stderr so upstream's prints, logs,
    # tqdm and C extensions can never write into the reply stream (e2a shows stderr in its log). Called in every
    # worker's main() before anything can print
    proto = os.fdopen(os.dup(1), 'w', encoding='utf-8', buffering=1)
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    return proto

def stdin_to_devnull()->BinaryIO:
    # same for fd 0, the request stream: the protocol owns a private copy, returned, and fd 0 itself reads nothing, so
    # upstream code reading stdin meets EOF instead of eating requests or waiting forever. Called right after
    # stdout_to_stderr() by the workers whose upstream may read it
    requests = os.fdopen(os.dup(0), 'rb')
    null_fd = os.open(os.devnull, os.O_RDONLY)
    os.dup2(null_fd, 0)
    os.close(null_fd)
    return requests

def torch_shims(torch:Any)->None:
    # torch as e2a's device detection left it for this machine, called by every worker right after it imports torch and
    # before anything else does (transformers asks for devices at import, CPU sessions included):
    # - E2A_XPU_UNUSABLE: e2a found torch xpu cannot run on this Intel GPU (unsupported iGPU, driver too old). Its
    #   device count is a Windows access violation in the SYCL runtime, and transformers asks it at import
    # - E2A_CUDA_UNUSABLE / E2A_ROCM_UNUSABLE: e2a found torch cannot run on the NVIDIA / AMD GPUs (their GPU test
    #   failed, hung or killed the probe). Code that picks 'cuda' whenever torch.cuda.is_available() says yes stays on
    #   the CPU. Each flag hides only the torch it was set for
    # e2a's sitecustomize.py in the venv sets both too, but a distro python's own sitecustomize.py comes first and hides
    # the venv's copy
    # - torch built without distributed support (USE_DISTRIBUTED=0: the jetson wheels, e2a's macOS +vulkan builds):
    #   upstream code reaches torch.distributed anyway, where single-process inference only needs its names to exist.
    #   ReduceOp at import (encodec under vocos: F5-TTS, ZipVoice; GPT-SoVITS' module/distrib.py), is_initialized() at
    #   run time (those, and residual_fsq.py: Spark-TTS, ChatTTS' DVAE through vector_quantize_pytorch, whose
    #   torch.distributed.nn also takes group and asks torch.distributed.rpc whether it is available), and the
    #   accelerate / transformers / diffusers imports. A name torch has is left as it is
    if os.environ.get('E2A_XPU_UNUSABLE') == '1' and hasattr(torch, 'xpu'):
        torch.xpu.device_count = lambda: 0
        torch.xpu.is_available = lambda: False
    if os.environ.get('E2A_ROCM_UNUSABLE' if getattr(torch.version, 'hip', None) else 'E2A_CUDA_UNUSABLE') == '1':
        torch.cuda.device_count = lambda: 0
        torch.cuda.is_available = lambda: False
    import torch.distributed as distributed
    if not distributed.is_available():
        try:
            # importable without distributed support, it then reports itself unavailable
            importlib.import_module('torch.distributed.rpc')
        except Exception:
            distributed.rpc = types.SimpleNamespace(is_available=lambda: False)
        for attr, value in (('group', types.SimpleNamespace(WORLD=None)), ('ReduceOp', types.SimpleNamespace(SUM='sum', AVG='avg', PRODUCT='product', MIN='min', MAX='max')), ('is_initialized', lambda: False), ('get_rank', lambda: 0), ('get_world_size', lambda: 1)):
            if not hasattr(distributed, attr):
                setattr(distributed, attr, value)

def mps_conv_on_cpu(torch:Any)->int:
    # torch's MPS convolution refuses any output dimension over 65536 on macOS < 15.1, for a transposed one its input
    # (aten/src/ATen/native/mps/operations/Convolution.mm): NotImplementedError "Output channels > 65536 not supported
    # at the MPS device", raised in the MPS kernel before any work, so PYTORCH_ENABLE_MPS_FALLBACK never sees it. Any
    # convolution over more than 65536 samples of waveform hits it: 1.5 s at 44.1 kHz, 2.7 s at 24 kHz, 4.1 s at 16 kHz
    # (each worker's call says which of its stages). A convolution MPS refuses runs on CPU and its result goes back to
    # MPS; the others stay on MPS. torch.nn.functional is patched, not the modules: nn.Conv1d, nn.ConvTranspose1d and
    # torchaudio look it up at each call. Called on mps before upstream is imported, so a module binding a conv function
    # at import binds this one. Idempotent. Returns the number of functions wrapped
    import torch.nn.functional as F
    state = {'noted': False}
    def on_cpu(conv:Callable)->Callable:
        @functools.wraps(conv)
        def conv_on_cpu(*args:Any, **kwargs:Any)->Any:
            try:
                return conv(*args, **kwargs)
            except NotImplementedError as e:
                x = args[0] if args else kwargs.get('input')
                if not torch.is_tensor(x) or x.device.type != 'mps':
                    raise
                if not state['noted']:
                    state['noted'] = True
                    print(f'[MPS Workaround] macOS {platform.mac_ver()[0]}: a convolution MPS refuses runs on CPU ({e})')
            cpu = lambda v: v.cpu() if torch.is_tensor(v) else v
            return conv(*[cpu(v) for v in args], **{k: cpu(v) for k, v in kwargs.items()}).to(x.device)
        conv_on_cpu._e2a_mps_cpu = True
        return conv_on_cpu
    patched = 0
    for name in ('conv1d', 'conv2d', 'conv_transpose1d', 'conv_transpose2d'):
        conv = getattr(F, name)
        if not getattr(conv, '_e2a_mps_cpu', False):
            setattr(F, name, on_cpu(conv))
            patched += 1
    return patched
