"""
Global environment initialization hook.
Executed automatically on Python startup before user code.
Use this for lightweight, idempotent environment patches.

This version is guaranteed build-safe for:
- PyTorch source builds
- CMake / pip toolchains
- Jetson CUDA environments

It replaces torchaudio.load ONLY if/when torchaudio is imported (avoids torchcodec
DLL load failures on PyTorch ROCm/Windows builds).
It configures PyTorch safe globals for Coqui-TTS compatibility.
It lets torch 2.16+ load the checkpoints saved in the format before PyTorch 1.6 with weights_only=True
(every stanza model), as torch 2.15 does.
It makes torch.xpu report no device when E2A_XPU_UNUSABLE=1 (Intel GPU torch xpu
cannot run on: its device count is a Windows access violation).
It makes torch.cuda report no device when E2A_CUDA_UNUSABLE=1 or E2A_ROCM_UNUSABLE=1
(NVIDIA / AMD GPUs torch cannot run on: their GPU test failed, hung or killed the process).
It clears the executable stack flag of torch's libraries on glibc 2.41+ before torch loads them
(ROCm libamdhip64.so: 'cannot enable executable stack as shared object requires').
"""

import sys, os, importlib
import importlib.machinery
from types import ModuleType

# Enable debug logging via:
#   export DEBUG_SITECUSTOMIZE=1
debug = os.environ.get('DEBUG_SITECUSTOMIZE') == '1'
def warn(msg: str)->None:
    if debug:
        print(f'[sitecustomize] {msg}')

# ────────────────────────────────────────────────────────
# SAFETY MODE → skip entirely during PyTorch/CMake builds
# (but DO NOT exit Python — just skip logic)
# ────────────────────────────────────────────────────────
inactive = any(os.environ.get(v) == '1' for v in [
    'TORCH_BUILD', 'PYTORCH_BUILD', 'DISABLE_SITECUSTOMIZE'
])

if inactive:
    warn('inactive (torch build or manual disable)')
    patch_enabled = False
else:
    patch_enabled = True

# ─────────────────────────────────────────────────────
# Patch definitions (lazy applied only after modules load)
# ─────────────────────────────────────────────────────
def patch_torchaudio(mod: ModuleType)->None:
    """Replace torchaudio.load with a soundfile-backed shim."""
    if getattr(getattr(mod, 'load', None), '__name__', '') == '_load_via_soundfile':
        return
    try:
        import soundfile as sf
        import torch
    except ImportError as e:
        warn(f'torchaudio.load patch skipped: {e!r}')
        return

    def _load_via_soundfile(uri, frame_offset:int=0, num_frames:int=-1,
                            normalize:bool=True, channels_first:bool=True,
                            **_ignored):
        start = int(frame_offset) if frame_offset else 0
        frames = -1 if (num_frames is None or num_frames<0) else int(num_frames)
        dtype = 'float32' if normalize else 'int16'
        data, sr = sf.read(uri, start=start, frames=frames,
                           dtype=dtype, always_2d=True)
        tensor = torch.from_numpy(data)
        if channels_first:
            tensor = tensor.T.contiguous()
        return tensor, sr

    mod.load = _load_via_soundfile
    warn('patched torchaudio.load → soundfile (bypass torchcodec)')

def patch_torch_xpu(mod: ModuleType)->None:
    """No XPU device, without asking the SYCL runtime, once DeviceInstaller set E2A_XPU_UNUSABLE=1.

    It does when detect_gpu.py, in its own process, found torch xpu cannot run on the Intel GPU (unsupported iGPU,
    driver too old). There torch.xpu.device_count() falls back to torch._C._xpu_getDeviceCount() when Level Zero
    Sysman fails, and the SYCL runtime dies enumerating the GPU: a Windows access violation no except catches.
    Third-party code asks it on its own, CPU sessions included: transformers at import (masking_utils ->
    is_torch_xpu_available). torch.xpu.is_available() and torch.accelerator.device_count()/is_available() read
    these attributes of the module, so they answer from here too."""
    if os.environ.get('E2A_XPU_UNUSABLE') != '1':
        return
    xpu = getattr(mod, 'xpu', None)
    if xpu is None or getattr(xpu.device_count, '__name__', '') == '_no_xpu_device_count':
        return

    def _no_xpu_device_count()->int:
        return 0

    def _no_xpu_is_available()->bool:
        return False

    xpu.device_count = _no_xpu_device_count
    xpu.is_available = _no_xpu_is_available
    warn('torch.xpu reports no device (E2A_XPU_UNUSABLE=1)')

def patch_torch_cuda(mod: ModuleType)->None:
    """No CUDA / ROCm device once DeviceInstaller set E2A_CUDA_UNUSABLE=1 (a CUDA torch) or E2A_ROCM_UNUSABLE=1 (a ROCm
    torch, also torch.cuda).

    It does when detect_gpu.py, in its own process, found torch cannot run on the GPUs: the runtime lists them, but
    their GPU test fails, hangs or kills the process natively (a GPU no ROCm supports, run under an
    HSA_OVERRIDE_GFX_VERSION of another ISA family). Third-party code picks 'cuda' on its own whenever
    torch.cuda.is_available() says yes, CPU sessions included: it answers from here instead. Each flag hides only the
    torch it was set for."""
    cuda = getattr(mod, 'cuda', None)
    hip = getattr(getattr(mod, 'version', None), 'hip', None)
    if cuda is None or os.environ.get('E2A_ROCM_UNUSABLE' if hip else 'E2A_CUDA_UNUSABLE') != '1':
        return
    if getattr(cuda.device_count, '__name__', '') == '_no_cuda_device_count':
        return

    def _no_cuda_device_count()->int:
        return 0

    def _no_cuda_is_available()->bool:
        return False

    cuda.device_count = _no_cuda_device_count
    cuda.is_available = _no_cuda_is_available
    warn(f"torch.cuda reports no device ({'E2A_ROCM_UNUSABLE' if hip else 'E2A_CUDA_UNUSABLE'}=1)")

PT_GNU_STACK = 0x6474e551
PF_X = 0x1

def get_glibc_version()->tuple:
    # the running glibc as (major, minor), () on another libc or OS (os.confstr: AttributeError on Windows,
    # ValueError on macOS)
    try:
        name, _, version = (os.confstr('CS_GNU_LIBC_VERSION') or '').partition(' ')
        if name == 'glibc':
            return tuple(int(x) for x in version.split('.')[:2])
    except (AttributeError, ValueError, OSError):
        pass
    return ()

def get_execstack_flags(path:str)->tuple|None:
    """(file offset, byte order) of the p_flags of a PT_GNU_STACK asking for an executable stack, None when the file
    is no ELF or asks for none. Reads the ELF header and the program header table only."""
    import struct
    with open(path, 'rb') as f:
        header = f.read(64)
        if len(header) < 52 or header[:4] != b'\x7fELF' or header[4] not in (1, 2) or header[5] not in (1, 2):
            return None
        is_64 = header[4] == 2
        endian = '<' if header[5] == 1 else '>'
        if is_64:
            if len(header) < 64:
                return None
            phoff = struct.unpack_from(f'{endian}Q', header, 32)[0]
            phentsize, phnum = struct.unpack_from(f'{endian}HH', header, 54)
            flags_pos, entry_min = 4, 56
        else:
            phoff = struct.unpack_from(f'{endian}I', header, 28)[0]
            phentsize, phnum = struct.unpack_from(f'{endian}HH', header, 42)
            flags_pos, entry_min = 24, 32
        if phentsize < entry_min or phnum == 0:
            return None
        f.seek(phoff)
        table = f.read(phentsize * phnum)
    for entry in range(0, len(table) - entry_min + 1, phentsize):
        if struct.unpack_from(f'{endian}I', table, entry)[0] == PT_GNU_STACK:
            p_flags = struct.unpack_from(f'{endian}I', table, entry + flags_pos)[0]
            return (phoff + entry + flags_pos, endian) if p_flags & PF_X else None
    return None

def clear_execstack(lib_dir:str)->None:
    """Clear the executable stack flag of the shared objects in lib_dir, on glibc 2.41+ only.

    glibc 2.41 dlopen() no longer makes the stack executable for a library whose PT_GNU_STACK asks for it, it fails
    instead: 'cannot enable executable stack as shared object requires: Invalid argument'. The torch ROCm wheels
    (2.4.1+rocm6.0...) ship libamdhip64.so with that flag, set by an assembly object built without .note.GNU-stack,
    so import torch dies on Debian trixie (the docker image), Ubuntu 25.04+, Fedora 42+, Arch... glibc 2.42 has an
    opt-out (GLIBC_TUNABLES=glibc.rtld.execstack=2), 2.41 none: the flag is cleared in the file, as execstack -c
    or patchelf --clear-execstack do. A file is rewritten only when flagged, so once per install."""
    if get_glibc_version() < (2, 41):
        return
    try:
        names = os.listdir(lib_dir)
    except OSError:
        return
    for name in names:
        if '.so' not in name:
            continue
        lib_path = os.path.join(lib_dir, name)
        if os.path.islink(lib_path) or not os.path.isfile(lib_path):
            continue
        tmp_path = None
        try:
            found = get_execstack_flags(lib_path)
            if found is None:
                continue
            import shutil, struct, tempfile
            offset, endian = found
            # a patched copy renamed over the library: a uv hardlink to its cache keeps the original, and so does a
            # process that has it loaded already. Two processes doing it at once both rename the same patched file
            fd, tmp_path = tempfile.mkstemp(prefix=f'.{name}.', dir=lib_dir)
            os.close(fd)
            shutil.copy2(lib_path, tmp_path)
            with open(tmp_path, 'r+b') as f:
                f.seek(offset)
                p_flags = struct.unpack(f'{endian}I', f.read(4))[0]
                f.seek(offset)
                f.write(struct.pack(f'{endian}I', p_flags & ~PF_X))
            os.replace(tmp_path, lib_path)
            tmp_path = None
            print(f'[sitecustomize] {lib_path}: executable stack flag cleared (glibc 2.41+ refuses to load it)')
        except OSError as e:
            # read-only install: torch's import fails next with the glibc error, this line says why
            print(f'[sitecustomize] {lib_path}: requires an executable stack glibc 2.41+ refuses, and its flag could not be cleared: {e}')
        finally:
            if tmp_path is not None:
                try:
                    os.unlink(tmp_path)
                except OSError:
                    pass

def patch_torch(mod: ModuleType)->None:
    """Allowlist Coqui-TTS classes for PyTorch 2.6+ weights_only=True loading."""
    try:
        from TTS.tts.configs.xtts_config import XttsConfig
        if hasattr(mod.serialization, 'add_safe_globals'):
            mod.serialization.add_safe_globals([XttsConfig])
            warn('added XttsConfig to torch safe globals')
    except Exception as e:
        warn(f'failed to add torch safe globals: {e!r}')

def patch_torch_load(mod:ModuleType)->None:
    """torch.load(weights_only=True) of a checkpoint not in the zipfile format, refused since torch 2.16.

    Every stanza model is saved that way (_use_new_zipfile_serialization=False) and stanza loads them all with
    weights_only=True: 'Cannot use weights_only=True with a checkpoint that is not in the zipfile format'. Saving them
    again as zipfile is no way out, stanza checks their md5 and downloads them again. torch 2.16 only added that refusal
    on top of _legacy_load(), which still reads them with the restricted unpickler: nothing but tensors, primitive types
    and the allowlisted classes gets loaded, never code as weights_only=False would. As in torch 2.15, the older .tar
    format stays refused and the sparse tensors are validated."""
    serialization = getattr(mod, 'serialization', None)
    legacy_load = getattr(serialization, '_legacy_load', None)
    restricted = getattr(serialization, '_weights_only_unpickler', None)
    if legacy_load is None or restricted is None or legacy_load.__name__ == '_legacy_load_restricted':
        return
    try:
        if tuple(int(x) for x in str(mod.__version__).split('.')[:2]) < (2, 16):
            return
    except ValueError:
        return
    import tarfile
    from types import SimpleNamespace
    # the refusal compares the module itself: the same unpickler under another object passes it
    unpickler = SimpleNamespace(Unpickler=restricted.Unpickler, load=restricted.load)

    def _legacy_load_restricted(f, map_location, pickle_module, **pickle_load_args):
        if pickle_module is restricted:
            position = f.tell()
            is_tar = tarfile.is_tarfile(f)
            f.seek(position)
            if not is_tar:
                with mod.sparse.check_sparse_tensor_invariants(True):
                    return legacy_load(f, map_location, unpickler, **pickle_load_args)
        return legacy_load(f, map_location, pickle_module, **pickle_load_args)

    serialization._legacy_load = _legacy_load_restricted
    warn('patched torch.load → weights_only=True reads the checkpoints not in the zipfile format')


# ─────────────────────────────────────────────────────
# IMPORT HOOK (activates only when modules load)
# ─────────────────────────────────────────────────────
if patch_enabled:

    class WrappedLoader:
        """Composition-based loader wrapper."""

        def __init__(self, orig):
            self._orig = orig

        def create_module(self, spec):
            if hasattr(self._orig, 'create_module'):
                return self._orig.create_module(spec)
            return None

        def exec_module(self, module):
            name = module.__name__
            if name == 'torch' and getattr(module.__spec__, 'origin', None):
                # before torch/__init__.py loads torch/_C and the libraries in torch/lib
                clear_execstack(os.path.join(os.path.dirname(module.__spec__.origin), 'lib'))
            self._orig.exec_module(module)
            if name == 'torchaudio':
                patch_torchaudio(module)
            elif name == 'torch':
                # first, before patch_torch() runs any third-party import
                patch_torch_xpu(module)
                patch_torch_cuda(module)
                patch_torch_load(module)
                patch_torch(module)

    class LazyPatchHook:

        def find_spec(self, fullname, path, target=None):
            if fullname not in ('torchaudio', 'torch'):
                return None
            spec = importlib.machinery.PathFinder.find_spec(fullname, path)
            if not spec or not spec.loader:
                return spec
            spec.loader = WrappedLoader(spec.loader)
            return spec

    sys.meta_path.insert(0, LazyPatchHook())
else:
    warn('loaded but inactive (no patches applied)')