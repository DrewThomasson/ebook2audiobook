# lib/classes/tts_engines/common/mps_workarounds.py
import sys, functools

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
