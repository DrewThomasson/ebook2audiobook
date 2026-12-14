# lib/classes/tts_engines/common/mps_workarounds.py
import sys, functools, platform, itertools
from typing import Any, Callable

# coqui-tts' tortoise diffusion module and its numpy schedule lookup
coqui_tortoise_diffusion = ('TTS.tts.layers.tortoise.diffusion', '_extract_into_tensor')

def _extract_as_float32(extract):
    @functools.wraps(extract)
    def _extract(arr, timesteps, broadcast_shape):
        import torch
        res = torch.from_numpy(arr).to(dtype=torch.float32).to(device=timesteps.device)[timesteps]
        while len(res.shape) < len(broadcast_shape):
            res = res[..., None]
        return res.expand(broadcast_shape)
    _extract._e2a_float32_compat = True
    return _extract

def patch_coqui_diffusion_float64()->int:
    """Makes coqui-tts' tortoise _extract_into_tensor() cast its schedule to float32 before it leaves the host.
    GaussianDiffusion keeps betas, alphas_cumprod & co as float64 numpy arrays (and p_mean_variance() builds more of them
    on the fly), and _extract_into_tensor() does from_numpy(arr).to(device)[timesteps].float(): the float64 tensor reaches
    the device first, which MPS refuses (no float64) and the first ddim step dies (crash report 952d238d1a6963ea).
    Casting the 1-D table first is bit for bit the original: float64 -> float32 rounds element by element, so cast then
    gather equals gather then cast, on cuda and cpu as well. Applied on every device so the output never depends on it.
    Module level and idempotent: safe at every engine load. Only touched once the tortoise diffusion module is imported.
    Remove it once coqui-tts casts before the move.
    Returns the number of functions wrapped by this call"""
    module_name, func_name = coqui_tortoise_diffusion
    module = sys.modules.get(module_name)
    extract = getattr(module, func_name, None)
    if extract is None or getattr(extract, '_e2a_float32_compat', False):
        return 0
    setattr(module, func_name, _extract_as_float32(extract))
    return 1

def mps_conv_limited()->bool:
    # torch's MPS convolution (aten/src/ATen/native/mps/operations/Convolution.mm) refuses any output dimension over
    # 65536 on macOS < 15.1, not only the channels: NotImplementedError "Output channels > 65536 not supported at the
    # MPS device", raised inside the MPS kernel, so PYTORCH_ENABLE_MPS_FALLBACK never sees it. A convolution over more
    # than 65536 samples of waveform hits it: 4.1 s at 16 kHz, 2.7 s at 24 kHz. torch 2.15 lets the forward conv1d
    # through, conv_transpose1d (HiFi-GAN's upsampling) still not
    if sys.platform != 'darwin':
        return False
    try:
        version = tuple(int(n) for n in platform.mac_ver()[0].split('.')[:2])
    except ValueError:
        return False
    return version < (15, 1)

def _on_mps(value:Any)->bool:
    import torch
    return torch.is_tensor(value) and value.device.type == 'mps'

def _to(value:Any, device:'torch.device')->Any:
    import torch
    if torch.is_tensor(value):
        return value.to(device)
    if isinstance(value, (tuple, list)):
        return type(value)(_to(v, device) for v in value)
    return value

def _first_state(module:'torch.nn.Module|None')->Any:
    # its first parameter, else its first buffer: a spectrogram front-end has no weight, only its pre-emphasis filter,
    # window and mel bank buffers
    if module is None:
        return None
    return next(itertools.chain(module.parameters(), module.buffers()), None)

def _run_on_cpu(call:Callable, module:'torch.nn.Module|None')->Callable:
    # call() runs on CPU whenever one of its inputs, or the module it belongs to, is on MPS. The module moves to CPU at
    # that call, not at the patch: _check_xtts_builtin_speakers() loads XTTS on CPU and moves it to MPS afterwards,
    # and that engine.to() takes the module along. The result goes back to the device of the first input
    @functools.wraps(call)
    def call_on_cpu(*args:Any, **kwargs:Any)->Any:
        import torch
        inputs = [v for v in (*args, *kwargs.values()) if torch.is_tensor(v)]
        state = _first_state(module)
        if not any(_on_mps(t) for t in inputs) and not _on_mps(state):
            return call(*args, **kwargs)
        if state is not None and state.device.type != 'cpu':
            # outside inference mode: weights moved inside it are inference tensors, which a later forward outside
            # inference mode refuses
            with torch.inference_mode(False):
                module.cpu()
        cpu = torch.device('cpu')
        result = call(*_to(args, cpu), **{k: _to(v, cpu) for k, v in kwargs.items()})
        return _to(result, inputs[0].device if inputs else cpu)
    call_on_cpu._e2a_mps_cpu_routed = True
    return call_on_cpu

# waveform stages known by class: Tortoise's vocoder, Bark's encodec (transformers) encoder and decoder
coqui_waveform_classes = ('UnivNetGenerator', 'EncodecEncoder', 'EncodecDecoder')

def _is_waveform_stage(module:'torch.nn.Module')->bool:
    return (
        (hasattr(module, 'resblocks') and hasattr(module, 'ups'))    # HiFi-GAN generators
        or type(module).__name__ in coqui_waveform_classes
    )

def _spectrogram_frontend(module:'torch.nn.Module')->'torch.nn.Module|None':
    # a speaker encoder computing its own spectrogram: its torch_spec (PreEmphasis conv1d + mel), not the encoder.
    # coqui-tts 0.28 BaseTTS registers speaker_manager.encoder as the model's first submodule (speaker_encoder) and
    # BaseTrainerModel.device is its first parameter: the encoder moved to CPU turned YourTTS' device to CPU, so
    # synthesize() built its inputs on CPU for an emb_l still on MPS (crash report 3c5fbf029ca91160)
    import torch.nn as nn
    spec = getattr(module, 'torch_spec', None)
    return spec if isinstance(spec, nn.Module) else None

def _route_to_cpu(owner:Any, name:str, module:'torch.nn.Module|None'=None)->int:
    call = getattr(owner, name, None)
    if call is None or getattr(call, '_e2a_mps_cpu_routed', False):
        return 0
    setattr(owner, name, _run_on_cpu(call, module))
    return 1

def patch_coqui_convs_for_mps(engine:Any)->Any:
    """macOS < 15.1 (mps_conv_limited()): the Coqui stages convolving over a waveform run on CPU, the rest of the engine
    stays on MPS (XTTS's GPT among them). Crash report a2e4e39435f25528: XTTS get_conditioning_latents() on macOS 14.8.5
    - HiFi-GAN generators (XTTS hifigan_decoder, VITS / YourTTS / fairseq waveform_decoder): their output is the
      waveform, so every sentence longer than 2.7 s
    - the spectrogram front-end (torch_spec) of speaker encoders computing their own: its PreEmphasis is a conv1d over
      the reference clip, which XTTS feeds whole. The encoder's weights stay on MPS: coqui derives the model's device
      from its first parameter, the speaker encoder's in YourTTS
    - XTTS get_speaker_embedding(): its resample to 16 kHz, a conv1d over the clip too, runs before that encoder
    - Tortoise's UnivNet vocoder: its output is the waveform
    - Bark's encodec decoder (every sentence) and encoder (voice cloning, the clip at 24 kHz). Its HuBERT is built at
      each cloning, bark.py _generate_voice_cpu_safe() puts it on CPU itself
    - a Synthesizer's separate vocoder (GlowTTS, Tacotron2), whatever its kind
    The engine's device (its first parameter: XTTS / Bark / Tortoise GPT, VITS text encoder) stays on MPS.
    Per call, from where the tensors are: an engine on CPU runs as before. Idempotent: safe at every engine load.
    Remove it once macOS < 15.1 is no longer supported"""
    if not mps_conv_limited():
        return engine
    import torch.nn as nn
    routed = 0
    syn = getattr(engine, 'synthesizer', None)
    for root in (engine, syn):
        if not isinstance(root, nn.Module):
            continue
        for _, module in root.named_modules():
            if _is_waveform_stage(module):
                routed += _route_to_cpu(module, 'forward', module)
            spec = _spectrogram_frontend(module)
            if spec is not None:
                routed += _route_to_cpu(spec, 'forward', spec)
    vocoder = getattr(syn, 'vocoder_model', None)
    if isinstance(vocoder, nn.Module):
        routed += _route_to_cpu(vocoder, 'inference', vocoder)
    if isinstance(engine, nn.Module) and hasattr(engine, 'hifigan_decoder'):
        routed += _route_to_cpu(engine, 'get_speaker_embedding')
    if routed:
        msg = f'[MPS Workaround] macOS {platform.mac_ver()[0]} < 15.1: {routed} Coqui waveform stage(s) run on CPU'
        print(msg)
    return engine
