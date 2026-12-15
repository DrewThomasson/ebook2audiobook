# Shared by the workers, which import it from beside them: python puts a script's own folder first on sys.path, and e2a
# starts every worker as a script (SubprocessPipe: <venv python> -u workers/<engine>_worker.py). It runs inside each
# engine's own venv, never inside e2a's python_env: standard library only at import, nothing from e2a
import platform, functools
from typing import Any, Callable

def mps_conv_on_cpu(torch:Any)->int:
    # torch's MPS convolution refuses any output dimension over 65536 on macOS < 15.1, for a transposed one its input
    # (aten/src/ATen/native/mps/operations/Convolution.mm): NotImplementedError "Output channels > 65536 not supported
    # at the MPS device", raised in the MPS kernel before any work, so PYTORCH_ENABLE_MPS_FALLBACK never sees it. Any
    # convolution over more than 65536 samples of waveform hits it: 1.5 s at 44.1 kHz, 2.7 s at 24 kHz, 4.1 s at 16 kHz
    # (each worker's call says which of its stages). A convolution MPS refuses runs on CPU and its result goes back to
    # MPS; the others stay on MPS. torch.nn.functional is patched, not the modules: nn.Conv1d, nn.ConvTranspose1d and
    # torchaudio look it up at each call. Called on mps before upstream is imported, so a module binding a conv function
    # at import binds this one. torch is passed in, imported by the worker once its own shims are set. Idempotent.
    # Returns the number of functions wrapped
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
