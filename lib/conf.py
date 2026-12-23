import os, ssl, tempfile, sys, re, json, ipaddress, platform, shutil, functools, subprocess, logging
from pathlib import Path
from typing import Any, Callable

debug_mode = False

DEVICE_SYSTEM = sys.platform

systems = {
    "LINUX": "linux",
    "MACOS": "darwin",
    "WINDOWS": "win32"
}

archs = {
    "AMD64": "amd64",
    "X86_64": "x86_64",
    "AARCH64": "aarch64",
    "ARM64": "arm64"
}

cli_options = [
    '--script_mode', '--docker_mode', '--session',
    '--share', '--headless', '--ebook', 
    '--ebooks_dir', '--text', '--language', 
    '--translate', '--voice', '--voice_map',
    '--device', '--tts_engine', '--custom_model', 
    '--fine_tuned', '--output_format', '--output_channel',
    '--temperature', '--length_penalty', '--num_beams', 
    '--repetition_penalty', '--top_k', '--top_p', 
    '--speed', '--enable_text_splitting', '--text_temp',
    '--waveform_temp', '--output_dir', 
    '--abs_url', '--abs_api_token', '--abs_library', '--enable_interlude',
    '--version', '--workflow', '--docker_device', '--help',
    '--speaking_rate', '--emotion_strength', '--emotion_cfg_scale', '--enable_emotion'
]

workflow_id = 'ba800d22-ee51-11ef-ac34-d4ae52cfd9ce'
fernet_key = 'trLfvgubNgvhb-5DG3LlxTGlzm0BXSaAdr_cDF7pQcQ='
fernet_data = b'gAAAAABrIcfwKCbsSv3sc_yI7UzvDf_A1p4G2E7dEHBAuoJEv9-L-GC0Wqse7V5K1TDsTAZEPVssSZIuBIxTA5PjNX4gTpZF0rrphxdK_mzTinfIY36Zkg10GjlKFJAhAdWW2H6YDTK2'

# ---------------------------------------------------------------------
# Version and runtime config
# ---------------------------------------------------------------------
prog_version = (lambda: open('VERSION.txt').read().strip())()

NATIVE = 'native'
FULL_DOCKER = 'full_docker'
BUILD_DOCKER = 'build_docker'

# ---------------------------------------------------------------------
# Python environment references
# ---------------------------------------------------------------------
# python per device (DeviceInstaller.check_pyvenv, both launchers): jetson = min_python_version (cp310 wheels only),
# every other device = max_python_version. Nothing else picks a python
min_python_version = (3,10)
max_python_version = (3,12)
python_env_dir = os.path.abspath(os.path.join('.','python_env'))
python_exec = os.environ.get('PY_CMD') or sys.executable
requirements_file = os.path.abspath(os.path.join('.','requirements.txt'))

# ---------------------------------------------------------------------
# Hardware mappings
# ---------------------------------------------------------------------
devices = {
    "CPU": {"proc": "cpu", "found": True},
    "CUDA": {"proc": "cuda", "found": False},
    "MPS": {"proc": "mps", "found": False},
    "ROCM": {"proc": "rocm", "found": False},
    "XPU": {"proc": "xpu", "found": False},
    "JETSON": {"proc": "jetson", "found": False},
    # Vulkan: torch is installed from the +vulkan wheels (py-pkg) when no CUDA/ROCm/XPU/Jetson torch applies, ahead of
    # MPS (they keep MPS on Apple Silicon). At run time only engines listing it in their default_engine_settings
    # "devices" (native GPU builds) run on it: gradio offers it to them only, lib/core.py stops the others
    "VULKAN": {"proc": "vulkan", "found": False}
}
# the system Vulkan loader, the one the GPU driver installs. Windows takes it by absolute path: a bare 'vulkan-1.dll'
# returns any copy already loaded in the process, and once torch is imported that is the +vulkan wheel's own
# torch/lib/vulkan-1.dll (Vulkan Loader 1.0.61, 2017), too old to find current drivers
vulkan_loader = os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32', 'vulkan-1.dll') if DEVICE_SYSTEM == systems['WINDOWS'] else 'libvulkan.so.1'

device_info_json = '.device_info.json'
# the GPU the user picked when several can run e2a (DeviceInstaller.choose_gpu)
gpu_choice_file = '.gpu_choice'
# the GPU probe's verdicts that torch cannot run on this machine's GPUs, one per backend (DeviceInstaller.gpu_verdict_save):
# the next starts skip that backend and take Vulkan or the CPU, until the torch row, the GPUs, the driver (CUDA, XPU)
# or HSA_OVERRIDE_GFX_VERSION (ROCm) change
gpu_verdict_file = '.gpu_unusable'
# per GPU backend: the env flag that makes torch report no device once the probe found torch cannot run on its GPUs
# (components/sitecustomize.py, the engines' workers), and its vendor and runtime names for the messages
gpu_unusable_flags = {devices['CUDA']['proc']: 'E2A_CUDA_UNUSABLE', devices['ROCM']['proc']: 'E2A_ROCM_UNUSABLE', devices['XPU']['proc']: 'E2A_XPU_UNUSABLE'}
gpu_runtime_names = {devices['CUDA']['proc']: ('NVIDIA', 'CUDA'), devices['ROCM']['proc']: ('AMD', 'ROCm'), devices['XPU']['proc']: ('Intel', 'XPU')}
device_info_dict = {"gpu_count": 0, "gpu_backend": None}

default_device = devices['CPU']['proc']
default_gpu_wiki = '<a href="https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES">GPU howto wiki</a>'
default_py_major = sys.version_info.major
default_py_minor = sys.version_info.minor
default_pytorch_url = 'https://download.pytorch.org/whl'
default_pytorch_nightly_url = 'https://download.pytorch.org/whl/nightly'
default_pytorch_amd_url = 'https://repo.radeon.com/rocm/windows'
# AMD's split ROCm wheels, Linux and Windows (the torch_matrix rows with an 'index'): ROCm 10 on whl-next, ROCm 7.14 on
# whl-multi-arch. The full indexes: their pytorch/ sub-index alone lacks rocm, rocm-sdk-* and rocm-bootstrap
default_pytorch_amd_next_url = 'https://stable.repo.amd.com/rocm/whl-next'
default_pytorch_amd_multiarch_url = 'https://repo.amd.com/rocm/whl-multi-arch'
default_py_pkg_url = 'https://github.com/ROBERT-MCDOWELL/py-pkg/releases/download'

torch_matrix = {
    # CPU
    "cpu":        {"os": list(systems.values()), "arch": list(archs.values()), "last": "2.14.1", "codec": "0.17.0"},
    # CPU on Windows arm64, in place of the row above (below the matrix): py-pkg's +cpu wheels, PyTorch has no torchaudio
    # nor torchcodec for it. py-pkg's torch workflow raises this row
    "win-arm64-cpu": {"os": [systems['WINDOWS']], "arch": [archs['ARM64']], "last": "2.15.0", "codec": "1.0.0"},
    # CUDA
    "cu118":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.7.1",  "codec": ""},
    "cu121":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.5.1",  "codec": ""},
    "cu124":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.6.0",  "codec": ""},
    "cu126":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64'], archs['AARCH64']], "last": "2.14.1", "codec": "0.17.0"},
    "cu128":     {"os": [systems['LINUX']], "arch": [archs['X86_64'], archs['AARCH64']], "last": "2.11.0", "codec": "0.11.1"},
    "win-cu128":{"os": [systems['WINDOWS']], "arch": [archs['AMD64']], "last": "2.9.1", "codec": "0.9.0"},
    "cu129":     {"os": [systems['LINUX']], "arch": [archs['X86_64'], archs['AARCH64']], "last": "2.13.0", "codec": "0.16.0"},
    "win-cu129":{"os": [systems['WINDOWS']], "arch": [archs['AMD64']], "last": "2.8.0", "codec": "0.8.0"},
    "cu130":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64'], archs['AARCH64']], "last": "2.14.1", "codec": "0.17.0"},
    "cu132":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64'], archs['AARCH64']], "last": "2.14.1", "codec": "0.17.0"},
    # 'last' / 'codec' may name a release not out yet: the install takes its nightly build (X.Y.Z.devYYYYMMDD) from
    # the nightly tree meanwhile and switches to the stable one once it is published (DeviceInstaller.dev_switch_due)
    "cu134":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64'], archs['AARCH64']], "last": "2.15.0", "codec": "1.0.0"},
    "cu135":     {"os": [systems['LINUX'],systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64'], archs['AARCH64']], "last": "2.16.0", "codec": "1.1.0"},
    # ROCm
    "rocm5.7":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.3.1",  "codec": ""},
    "rocm6.0":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.4.1",  "codec": ""},
    "rocm6.1":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.6.0",  "codec": ""},
    "rocm6.2":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.5.1",  "codec": ""},
    "rocm6.2.4": {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.7.1",  "codec": ""},
    "rocm6.3":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.9.1",  "codec": "0.9.1"},
    "rocm6.4":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.9.1",  "codec": "0.9.1"},
    "rocm7.0":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.10.0", "codec": "0.10.0"},
    "rocm7.1":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.13.0", "codec": "0.17.0"},
    "rocm7.2":   {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.14.1", "codec": "0.17.0"},
    "rocm7.14":  {"os": [systems['LINUX']], "arch": [archs['X86_64']], "last": "2.15.0", "codec": "0.17.0"},
    # AMD's split wheels, from the row's 'index': torch without GPU code, which comes per gfx target from its
    # device-<target> extras (DeviceInstaller.rocm_gfx_targets), ROCm itself as wheels (rocm[libraries]). The key is the
    # wheels' local tag, 'audio' the torchaudio release AMD pairs with 'last' (one index carries it for every ROCm).
    # Without 'win-' one row serves Linux and Windows: same releases, same '+rocmX.Y.Z' tag
    "rocm10.0.0": {"os": [systems['LINUX'], systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.13.0", "audio": "2.11.0.2", "codec": "0.17.0", "index": default_pytorch_amd_next_url},
    "rocm10.1.0": {"os": [systems['LINUX'], systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.14.0", "audio": "2.11.0.3", "codec": "0.17.0", "index": default_pytorch_amd_next_url},
    "rocm10.2.0": {"os": [systems['LINUX'], systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.15.0", "audio": "2.11.1", "codec": "0.17.0", "index": default_pytorch_amd_next_url},
    "win-rocm7.2.1": {"os": [systems['WINDOWS']], "arch": [archs['AMD64']], "last": "2.9.1",  "codec": "0.9.1"},
    "win-rocm7.14.1": {"os": [systems['WINDOWS']], "arch": [archs['AMD64']], "last": "2.12.0", "audio": "2.11.0", "codec": "0.17.0", "index": default_pytorch_amd_multiarch_url},
    # MPS
    "mps":       {"os": [systems['MACOS']], "arch": [archs['ARM64']], "last": "2.14.1", "codec": "0.17.0"},
    # XPU
    "xpu":       {"os": [systems['LINUX'], systems['WINDOWS']], "arch": [archs['X86_64'], archs['AMD64']], "last": "2.14.1", "codec": "0.17.0"},
    # JETSON
    "jetson5":   {"os": [systems['LINUX']], "arch": [archs['AARCH64']], "last": "2.3.1", "codec": ""},
    "jetson6":   {"os": [systems['LINUX']], "arch": [archs['AARCH64']], "last": "2.8.0", "codec": ""},
    "jetson7":   {"os": [systems['LINUX']], "arch": [archs['AARCH64']], "last": "2.9.1", "codec": "0.9.1"},
    # VULKAN: the last torch with a Vulkan backend, the same on every platform. torch 2.16 removed it: a +vulkan build of
    # 2.16 or later has no Vulkan code in it. py-pkg's torch workflow raises this row
    "vulkan":    {"os": [systems['LINUX'], systems['WINDOWS'], systems['MACOS']], "arch": [archs['X86_64'], archs['AMD64'], archs['ARM64'], archs['AARCH64']], "last": "2.15.0", "codec": "1.0.0"}
}
# the device tag stays 'cpu' there, as everywhere: only its versions are its own
if DEVICE_SYSTEM == systems['WINDOWS'] and platform.machine().lower() == archs['ARM64']:
    torch_matrix['cpu'] = torch_matrix['win-arm64-cpu']

torchaudio_max = '2.11.0'
transformers_caps = {'2.4': '5.1', '2.5': '5.8', '2.6': '5.19'}
cuda_version_range = {"min": (11,8), "max": (13,5)}
rocm_version_range = {"min": (5,7), "max": (10,2)}
# ROCm 10 kept HIP 7 (libamdhip64.so.7, amdhip64_7.dll): its HIP runtime and hipcc report HIP 7.15 for ROCm 10.0, 7.16
# for 10.1, 7.17 for 10.2 (hip_version.h of AMD's rocm-sdk-core wheels), ROCm 7.x its own version. A line per ROCm release
rocm_hip_versions = {(7,15): (10,0), (7,16): (10,1), (7,17): (10,2)}
mps_version_range = {"min": (0,0), "max": (0,0)}
xpu_version_range = {"min": (0,0), "max": (0,0)}
jetson_version_range = {"min": (5,1), "max": (7,0)}

############### SETTINGS BELOW CAN BE MODIFIED ###############

# ---------------------------------------------------------------------
# Global paths
# ---------------------------------------------------------------------
root_dir = os.path.dirname(os.path.abspath(__file__))
tmp_dir = os.path.abspath('tmp')
run_dir = os.path.abspath('run')
gradio_cache_dir = os.path.normpath(os.path.join(run_dir, 'gradio'))
models_dir = os.path.abspath('models')
ebooks_dir = os.path.abspath('ebooks')
voices_dir = os.path.abspath('voices')
voices_url = 'https://huggingface.co/datasets/ebook2audiobook/E2A-Voices/resolve/main/voices.zip?download=true'
tts_dir = os.path.join(models_dir, 'tts')
components_dir = os.path.abspath('components')
tempfile.tempdir = run_dir

# spawn binds the multiprocessing sockets (Manager() in lib/core.py SessionContext) at <tempdir>/pymp-XXXXXXXX/listener-XXXXXXXX:
# under a deep <e2a>/run that path passes the AF_UNIX limit (108 bytes, 104 on macOS), bind() fails in the manager child
# and Manager() only gets EOFError. Python 3.13.4+ falls back to the system temp dir by itself (gh-132124): backported for
# the 3.10/3.12 python_env. Only multiprocessing's own temp dir moves, everything else stays in run_dir
def multiprocessing_tempdir_patch()->None:
    if os.name == 'nt':
        return
    import multiprocessing.util as mp_util
    if hasattr(mp_util, '_get_base_temp_dir'):
        return
    import shutil
    from multiprocessing import process as mp_process
    sun_path_max = 104 if DEVICE_SYSTEM == systems['MACOS'] else 108
    def get_temp_dir()->str:
        tempdir = mp_process.current_process()._config.get('tempdir')
        if tempdir is None:
            base_tempdir = tempfile.gettempdir()
            # + '/pymp-XXXXXXXX' + '/listener-XXXXXXXX', strict for the NUL terminator
            if len(base_tempdir) + 32 >= sun_path_max:
                base_tempdir = next((d for d in ['/tmp', '/var/tmp', '/usr/tmp'] if os.access(d, os.W_OK | os.X_OK)), base_tempdir)
            tempdir = tempfile.mkdtemp(prefix='pymp-', dir=base_tempdir)
            mp_util.Finalize(None, mp_util._remove_temp_dir, args=(shutil.rmtree, tempdir), exitpriority=-100)
            mp_process.current_process()._config['tempdir'] = tempdir
        return tempdir
    mp_util.get_temp_dir = get_temp_dir
multiprocessing_tempdir_patch()

# components/sitecustomize.py, copied into python_env by the launchers, routes torchaudio.load to soundfile (torchcodec
# cannot load everywhere: FFmpeg 8 on Windows, ROCm builds) and allowlists coqui's config for torch.load. When this
# interpreter did not run it (copy missing, app.py started another way), it runs here, before torch/torchaudio import.
# The launchers refresh the copy only when they run: started another way, app.py can run an older one, missing the
# patches added since (E2A_XPU_UNUSABLE, E2A_CUDA_UNUSABLE, E2A_ROCM_UNUSABLE). This one then runs too, its hook goes first in sys.meta_path and takes
# torch/torchaudio over from the old one
def sitecustomize_patch()->None:
    sitecustomize_src = os.path.join(os.path.dirname(root_dir), 'components', 'sitecustomize.py')
    if any(type(hook).__name__ == 'LazyPatchHook' for hook in sys.meta_path):
        try:
            with open(sys.modules['sitecustomize'].__file__, 'rb') as f_installed, open(sitecustomize_src, 'rb') as f_src:
                if f_installed.read() == f_src.read():
                    return
        except (KeyError, AttributeError, TypeError, OSError):
            # no file to compare: keep the hook in place
            return
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location('e2a_sitecustomize', sitecustomize_src)
        if spec is None or spec.loader is None:
            return
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # an import made before this point is patched right away
        if 'torchaudio' in sys.modules and hasattr(module, 'patch_torchaudio'):
            module.patch_torchaudio(sys.modules['torchaudio'])
        if 'torch' in sys.modules and hasattr(module, 'patch_torch_xpu'):
            module.patch_torch_xpu(sys.modules['torch'])
        if 'torch' in sys.modules and hasattr(module, 'patch_torch_cuda'):
            module.patch_torch_cuda(sys.modules['torch'])
    except Exception as e:
        error = f'sitecustomize_patch(): {e}'
        print(error)
sitecustomize_patch()
detect_gpu_script = os.path.join(components_dir, './detect_gpu.py')

# ---------------------------------------------------------------------
# Environment setup
# ---------------------------------------------------------------------
os.environ['PYTHONUTF8'] = '1'
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['COQUI_TOS_AGREED'] = '1'
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['CALIBRE_NO_NATIVE_FILEDIALOGS'] = '1'
os.environ['CALIBRE_TEMP_DIR'] = run_dir
os.environ['CALIBRE_CACHE_DIRECTORY'] = run_dir
os.environ['CALIBRE_CONFIG_DIRECTORY'] = run_dir
os.environ['TMPDIR'] = run_dir
os.environ['GRADIO_DEBUG'] = '0'
bug_report_env_opt_out = os.environ.get('DO_NOT_TRACK', '0').strip().lower() in ('1', 'true', 'yes') # the user's own opt-out, read before DO_NOT_TRACK is forced for third-party telemetry
os.environ['DO_NOT_TRACK'] = 'TRUE'
# third-party telemetry that ignores DO_NOT_TRACK: pyannote.audio 4 (OpenTelemetry traces to otel.pyannote.ai, on by
# default) and gradio analytics (api.gradio.app)
os.environ['PYANNOTE_METRICS_ENABLED'] = 'false'
os.environ['GRADIO_ANALYTICS_ENABLED'] = 'False'
os.environ['HF_HUB_CACHE'] = tts_dir
os.environ['HUGGINGFACE_HUB_CACHE'] = tts_dir
os.environ['HF_HOME'] = tts_dir
os.environ['HF_DATASETS_CACHE'] = tts_dir
os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1'
os.environ['BARK_CACHE_DIR'] = tts_dir
os.environ['TTS_CACHE'] = tts_dir
os.environ['TORCH_HOME'] = tts_dir
os.environ['TTS_HOME'] = models_dir
os.environ['XDG_CACHE_HOME'] = models_dir
os.environ['UV_CACHE_DIR'] = os.path.join(root_dir,'.uv_cache')
os.environ['UV_LINK_MODE'] = 'copy'
os.environ['XDG_CONFIG_HOME'] = f'{models_dir}/config'
os.environ['ARGOS_PACKAGES_DIR'] = f'{models_dir}/argos-translate/packages'
os.environ['ARGOS_COMPUTE_TYPE'] = 'float32'
os.environ['ARGOS_TRANSLATE_PACKAGE_PATH'] = os.path.join(models_dir, 'argostranslate')
os.environ['ARGOS_INTRA_THREADS'] = '1'
os.environ['MPLCONFIGDIR'] = f'{models_dir}/matplotlib'
os.environ['TESSDATA_PREFIX'] = f'{models_dir}/tessdata'
os.environ['STANZA_RESOURCES_DIR'] = os.path.join(models_dir, 'stanza')
os.environ['TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD'] = '1'
os.environ['TORCHCODEC_DEVICE_BACKEND_AUTOLOAD'] = '0';
os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '1'
os.environ['PYTORCH_CUDA_ALLOC_CONF'] = 'expandable_segments:True'
os.environ['PYTORCH_HIP_ALLOC_CONF'] = 'expandable_segments:True'
os.environ['CUDA_MODULE_LOADING'] = 'LAZY'
os.environ['CUDA_DEVICE_ORDER'] = 'PCI_BUS_ID'
os.environ['CUDA_CACHE_MAXSIZE'] = '2147483648'
os.environ['ONEDNN_DEFAULT_FPMATH_MODE'] = 'STRICT'
os.environ['ONEDNN_PRIMITIVE_CACHE_CAPACITY'] = '64'
os.environ['SUNO_OFFLOAD_CPU'] = 'FALSE'
os.environ['SUNO_USE_SMALL_MODELS'] = 'FALSE'
os.environ['TORCH_CPP_LOG_LEVEL'] = 'ERROR'
os.environ['MIOPEN_FIND_MODE'] = '2'
os.environ['MIOPEN_FIND_ENFORCE'] = '0'
os.environ['MIOPEN_LOG_LEVEL'] = '2'
os.environ['MIOPEN_DEBUG_CONV_IMPLICIT_GEMM'] = '0'
os.environ['HSA_NO_SCRATCH_RECLAIM'] = '0'
os.environ['HSA_ENABLE_SDMA'] = '0'
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE' 
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['SYCL_IN_MEM_CACHE_EVICTION_THRESHOLD'] = str(512 * 1024 * 1024)
if DEVICE_SYSTEM == systems['WINDOWS']:
    os.environ['ESPEAK_DATA_PATH'] = os.path.expandvars(r"%USERPROFILE%\scoop\apps\espeak-ng\current\espeak-ng-data")
# no GPU visibility asked: e2a runs on GPU 0 alone. e2a's own pin, not the user's: install_device_packages() lets the
# ROCm probe see every GPU and moves it to the first one torch runs on
rocm_visible_pinned = not any(_v in os.environ for _v in ('ROCR_VISIBLE_DEVICES', 'HIP_VISIBLE_DEVICES', 'CUDA_VISIBLE_DEVICES'))
if rocm_visible_pinned:
    os.environ['ROCR_VISIBLE_DEVICES'] = '0'
    os.environ['HIP_VISIBLE_DEVICES'] = '0'

# eSpeak-ng for phonemizer (lib/core.py, glowtts), Coqui's espeak backend, gptsovits and audiocpp's Kokoro.
# On macOS ctypes.util.find_library only looks in ~/lib, /usr/local/lib, /lib and /usr/lib: Homebrew on Apple Silicon
# lives in /opt/homebrew, so phonemizer raised "espeak not installed on your system" until the user exported
# PHONEMIZER_ESPEAK_LIBRARY themselves. The launcher exported it only when the dylib was there at its start (never on the
# run that brew-installed espeak-ng), took the prefix from the shell's arch (wrong under Rosetta) and an Intel binary path.
# Resolved here for every entry point (launchers, a plain "python app.py", engine workers copying os.environ) before
# anything imports phonemizer; a library or data folder already exported and present is kept
def espeak_env()->None:
    if DEVICE_SYSTEM == systems['MACOS']:
        # this interpreter's arch first: an arm64 python cannot dlopen Rosetta brew's x86_64 dylib, nor the reverse
        brew_prefixes = ['/opt/homebrew', '/usr/local'] if platform.machine() == archs['ARM64'] else ['/usr/local', '/opt/homebrew']
        prefixes = list(dict.fromkeys([brew_prefixes[0], os.environ.get('HOMEBREW_PREFIX') or brew_prefixes[0], brew_prefixes[1], '/opt/local']))
        libraries = [os.path.join(prefix, 'lib', 'libespeak-ng.dylib') for prefix in prefixes]
    elif DEVICE_SYSTEM == systems['LINUX']:
        libraries = [f'/usr/lib/{platform.machine()}-linux-gnu/libespeak-ng.so.1', '/usr/lib64/libespeak-ng.so.1', '/usr/lib/libespeak-ng.so.1', '/usr/lib/libespeak-ng.so']
    else:
        return
    library = os.environ.get('PHONEMIZER_ESPEAK_LIBRARY', '')
    if not os.path.isfile(library):
        library = next((lib for lib in libraries if os.path.isfile(lib)), '')
        if not library:
            return
        os.environ['PHONEMIZER_ESPEAK_LIBRARY'] = library
    # the data of that library: <libdir>/espeak-ng-data (debian multiarch), <prefix>/share/espeak-ng-data (brew, others)
    data = os.environ.get('ESPEAK_DATA_PATH', '')
    if not (data and os.path.isfile(os.path.join(data, 'phontab'))):
        lib_dir = os.path.dirname(library)
        data_dirs = [os.path.join(lib_dir, 'espeak-ng-data'), os.path.join(os.path.dirname(lib_dir), 'share', 'espeak-ng-data')]
        data = next((data_dir for data_dir in data_dirs if os.path.isfile(os.path.join(data_dir, 'phontab'))), '')
        if data:
            os.environ['ESPEAK_DATA_PATH'] = data
    # Coqui's espeak backend runs the espeak-ng it finds on PATH (probed at import): a process started outside a login
    # shell (launchd, IDE) has no /opt/homebrew/bin on it
    binary = shutil.which('espeak-ng')
    if not binary:
        prefix_bin = os.path.join(os.path.dirname(os.path.dirname(library)), 'bin')
        if os.path.isfile(os.path.join(prefix_bin, 'espeak-ng')):
            os.environ['PATH'] = os.pathsep.join(path for path in [os.environ.get('PATH', ''), prefix_bin] if path)
            binary = os.path.join(prefix_bin, 'espeak-ng')
    if binary and not os.path.isfile(os.environ.get('PHONEMIZER_ESPEAK_PATH', '')):
        os.environ['PHONEMIZER_ESPEAK_PATH'] = binary
espeak_env()

# PYTHONUTF8/PYTHONIOENCODING above only reach child processes: this interpreter opened its std streams at startup.
# Started without the launcher and redirected (pipe, log file, IDE, task scheduler), Windows encodes them with the ANSI
# code page (cp936/gbk, cp1252...) and one sentence char outside it raised UnicodeEncodeError mid-conversion.
# A real Windows console is already utf-8 (WindowsConsoleIO) and stays untouched
def std_streams_utf8()->None:
    for stream in [sys.stdout, sys.stderr]:
        if stream is None or not hasattr(stream, 'reconfigure'):
            continue
        try:
            if (stream.encoding or '').lower().replace('-', '').replace('_', '') != 'utf8':
                stream.reconfigure(encoding='utf-8', errors='backslashreplace')
        except (ValueError, OSError):
            pass
std_streams_utf8()

# The launchers start this interpreter with PYTHONUTF8=1: every text mode subprocess pipe then decodes as utf-8, those of
# third-party packages too. Windows programs print paths and messages in the ANSI / OEM code page (cp1251, cp866,
# cp936...): a strict decode raised UnicodeDecodeError in Popen's reader thread and the caller got None for that output
# (crash report 9b817267de6f4244: coqui-tts runs espeak-ng with capture_output and text=True / encoding='utf8', a cp1251
# user path in its stderr). A pipe opened in text mode without an errors= of its own decodes with errors='replace'
def subprocess_text_errors()->None:
    init = subprocess.Popen.__init__
    if getattr(init, 'e2a_text_errors', False):
        return
    @functools.wraps(init)
    def popen_init(self, *args, **kwargs)->None:
        if kwargs.get('errors') is None and (kwargs.get('text') or kwargs.get('encoding') or kwargs.get('universal_newlines')):
            kwargs['errors'] = 'replace'
        init(self, *args, **kwargs)
    popen_init.e2a_text_errors = True
    subprocess.Popen.__init__ = popen_init
subprocess_text_errors()

# ---------------------------------------------------------------------
# Proxy bypass
# ---------------------------------------------------------------------
def no_proxy_host(entry:str)->str:
    # one no_proxy entry in the form httpx takes, '' to leave it out. httpx turns every entry into a URLPattern on each
    # Client(): a bracketed ipv6 ([::1], [::1]:8080) or an ipv6 network (fe80::/10, [fe80::]/10) raises InvalidURL
    # there, and gradio builds one at import, so e2a died before its first line ("Invalid port: ':1]'").
    # [::1] -> ::1, the form httpx and requests both match; its port is dropped, a bare ipv6 cannot carry one.
    # An ipv6 network has no form httpx parses (requests skips it too): left out
    host = entry.strip()
    if host.startswith('['):
        address, bracket, rest = host[1:].partition(']')
        if not bracket or rest.startswith('/'):
            return ''
        host = address
    if '/' in host and '://' not in host:
        try:
            if ipaddress.ip_network(host, strict=False).version == 6:
                return ''
        except ValueError:
            pass
    return host

def no_proxy_patch()->None:
    # a no_proxy set before e2a starts (user env, VPN or proxy client): before gradio's import below. Children inherit it
    for name in ['no_proxy', 'NO_PROXY']:
        if os.environ.get(name):
            hosts = [no_proxy_host(entry) for entry in os.environ[name].split(',')]
            os.environ[name] = ','.join(dict.fromkeys([host for host in hosts if host]))
no_proxy_patch()

# ---------------------------------------------------------------------
# CPU features
# ---------------------------------------------------------------------
# numpy's runtime CPU dispatch names -> /proc/cpuinfo names, for the flags the native packages may need
numpy_cpu_features = {
    'SSE42': 'sse4_2', 'AVX2': 'avx2', 'FMA3': 'fma', 'F16C': 'f16c', 'BMI2': 'bmi2',
    'AVX512F': 'avx512f', 'AVX512BW': 'avx512bw', 'AVX512VL': 'avx512vl', 'AVX512VNNI': 'avx512_vnni',
    'ASIMDDP': 'asimddp', 'ASIMDHP': 'asimdhp',
}

def get_cpu_flags()->set:
    # CPU features the native packages may need (audiocpp, zonos2, zonos3), with /proc/cpuinfo names on every OS.
    # An x86_64 process on an aarch64 kernel (Docker Desktop amd64 image on Apple Silicon, Rosetta or QEMU) reads the
    # host's arm64 "Features" line and no x86 flag: every own x86 build was refused and only audio.cpp's official one was
    # left, whose glibc floor the trixie image is below. Both emulators run SSE4.2, AVX not on every macOS: that floor.
    # A sandbox without a readable /proc/cpuinfo (or one that hides flags) gave no flag either: every own Linux build was
    # refused, and below glibc 2.43 nothing was left (crash report 5a83ce4c4b10cedc, linux x86_64 glibc 2.36). The
    # features the running numpy measured itself (cpuid / hwcap, the OS saving the AVX state included) are added: they
    # are what this CPU runs. Only a numpy already imported: the installer calls this before numpy may import at all
    cpu_flags = set()
    cpuinfo = None
    if os.path.exists('/proc/cpuinfo'):
        try:
            with open('/proc/cpuinfo', 'r', encoding='utf-8', errors='replace') as f:
                cpuinfo = f.read()
        except OSError:
            cpuinfo = None
    if cpuinfo is not None:
        features = re.search(r'^(?:Features|flags)\s*:\s*(.*)$', cpuinfo, re.M)
        cpu_flags = set(features.group(1).split()) if features else set()
        if platform.machine().lower() in ('x86_64', 'amd64') and not re.search(r'^flags\s*:', cpuinfo, re.M):
            cpu_flags = {'sse4_2'}
    elif sys.platform == systems['WINDOWS']:
        import ctypes
        present = ctypes.windll.kernel32.IsProcessorFeaturePresent
        # PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38, PF_AVX2_INSTRUCTIONS_AVAILABLE 40 (AVX2 CPUs all have FMA, F16C, BMI2);
        # arm64: PF_ARM_V82_DP_INSTRUCTIONS_AVAILABLE 43, the dot product, whose cores all have fp16 arithmetic too
        cpu_flags = ({'sse4_2'} if present(38) else set()) | ({'avx2', 'fma', 'f16c', 'bmi2'} if present(40) else set()) | ({'asimddp', 'asimdhp'} if present(43) else set())
    numpy_core = sys.modules.get('numpy._core._multiarray_umath') or sys.modules.get('numpy.core._multiarray_umath')
    measured = getattr(numpy_core, '__cpu_features__', None) or {}
    cpu_flags |= {name for key, name in numpy_cpu_features.items() if measured.get(key)}
    return cpu_flags

# GPU facts of this machine read once per process (each costs a subprocess): get_cuda_compute_caps(), has_vulkan_gpu()
gpu_probe = {}

# a Vulkan instance in a fresh interpreter (stdlib ctypes, no site): prints its physical devices as JSON
# [[name, deviceType, apiVersion], ...], null without a system loader. In its own process: a broken driver can crash or
# hang the one creating the instance
vulkan_probe_code = r'''
import sys, json, struct, ctypes
try:
    vk = ctypes.CDLL('libvulkan.so.1')
except OSError:
    print('null')
    sys.exit(0)
class AppInfo(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('pApplicationName', ctypes.c_char_p), ('applicationVersion', ctypes.c_uint32), ('pEngineName', ctypes.c_char_p), ('engineVersion', ctypes.c_uint32), ('apiVersion', ctypes.c_uint32)]
class InstanceInfo(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('flags', ctypes.c_uint32), ('pApplicationInfo', ctypes.POINTER(AppInfo)), ('enabledLayerCount', ctypes.c_uint32), ('ppEnabledLayerNames', ctypes.c_void_p), ('enabledExtensionCount', ctypes.c_uint32), ('ppEnabledExtensionNames', ctypes.c_void_p)]
vk.vkCreateInstance.argtypes = [ctypes.POINTER(InstanceInfo), ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
vk.vkEnumeratePhysicalDevices.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
vk.vkGetPhysicalDeviceProperties.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
vk.vkDestroyInstance.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
# VK_STRUCTURE_TYPE_APPLICATION_INFO 0, VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO 1, instance API 1.0 (any loader takes it)
app = AppInfo(0, None, b'e2a', 0, b'e2a', 0, 1 << 22)
info = InstanceInfo(1, None, 0, ctypes.pointer(app), 0, None, 0, None)
instance = ctypes.c_void_p()
if vk.vkCreateInstance(ctypes.byref(info), None, ctypes.byref(instance)) != 0:
    print('[]')
    sys.exit(0)
count = ctypes.c_uint32(0)
vk.vkEnumeratePhysicalDevices(instance, ctypes.byref(count), None)
handles = (ctypes.c_void_p * max(count.value, 1))()
vk.vkEnumeratePhysicalDevices(instance, ctypes.byref(count), handles)
found = []
for handle in handles[:count.value]:
    # VkPhysicalDeviceProperties: apiVersion, driverVersion, vendorID, deviceID, deviceType, then deviceName[256]
    props = ctypes.create_string_buffer(4096)
    vk.vkGetPhysicalDeviceProperties(handle, props)
    api, _, _, _, kind = struct.unpack_from('=5I', props.raw)
    found.append([props.raw[20:276].split(b'\0', 1)[0].decode('utf-8', 'replace'), kind, api])
vk.vkDestroyInstance(instance, None)
print(json.dumps(found))
'''

def has_vulkan_gpu()->bool:
    # Linux: a GPU the native Vulkan packages (ggml-vulkan) run on. They link the system libvulkan.so.1, which ffmpeg's
    # libraries bring in even where no driver is (a CUDA Docker image: no Mesa, the NVIDIA runtime adds its Vulkan ICD
    # only with the graphics capability; WSL2 without Mesa's dzn), and a driver manifest is no GPU either: Debian's
    # mesa-vulkan-drivers (recommended by ffmpeg) installs them where none answers (an LXC container without /dev/dri),
    # its llvmpipe is a CPU device ggml-vulkan leaves out, the NVIDIA manifest can lack its GLX library. There the server
    # starts, then stops on "Vulkan backend requested but it is not registered in this build (available: CPU:0 ...)"
    # (crash report 3548dba2432446c8, again on a machine with manifests). So: a manifest where the loader looks, or a
    # driver list set by the user, then a Vulkan instance listing an integrated, discrete or virtual GPU with Vulkan 1.2
    # (ggml-vulkan's floor). No system loader: the manifest decides. Read once. Windows and macOS: not checked
    # (vulkan-1.dll comes with the GPU driver, the macOS Vulkan package brings MoltenVK)
    if sys.platform != systems['LINUX']:
        return True
    if 'vulkan' not in gpu_probe:
        found = any(os.environ.get(name) for name in ('VK_DRIVER_FILES', 'VK_ICD_FILENAMES', 'VK_ADD_DRIVER_FILES'))
        if not found:
            home = os.path.expanduser('~')
            config_dirs = [os.environ.get('XDG_CONFIG_HOME') or os.path.join(home, '.config')] + (os.environ.get('XDG_CONFIG_DIRS') or '/etc/xdg').split(':') + ['/etc', '/usr/local/etc']
            # NixOS: the drivers live under /run/opengl-driver
            data_dirs = [os.environ.get('XDG_DATA_HOME') or os.path.join(home, '.local', 'share')] + (os.environ.get('XDG_DATA_DIRS') or '/usr/local/share:/usr/share').split(':') + ['/usr/local/share', '/usr/share', '/run/opengl-driver/share']
            for base in dict.fromkeys(d for d in config_dirs + data_dirs if d):
                try:
                    if any(name.endswith('.json') for name in os.listdir(os.path.join(base, 'vulkan', 'icd.d'))):
                        found = True
                        break
                except OSError:
                    continue
        if found:
            try:
                res = subprocess.run([sys.executable, '-I', '-S', '-c', vulkan_probe_code], capture_output=True, text=True, errors='replace', timeout=30)
                line = next((l for l in reversed(res.stdout.splitlines()) if l.startswith(('[', 'null'))), None)
                # no JSON: the probe crashed in a driver, which the server would too
                vk_devices = json.loads(line) if line else []
                if vk_devices is not None:
                    found = any(kind in (1, 2, 3) and ((api >> 22) & 0x7F, (api >> 12) & 0x3FF) >= (1, 2) for _, kind, api in vk_devices)
            except subprocess.TimeoutExpired:
                # a driver hanging at instance creation would hang the server's start too
                found = False
            except Exception:
                pass
        gpu_probe['vulkan'] = found
    return gpu_probe['vulkan']

def get_cuda_compute_caps()->list:
    # the compute capability of each NVIDIA GPU the native workers see as major * 10 + minor (61: sm_61, 120: sm_120),
    # from nvidia-smi: no CUDA context opened in e2a for it. nvidia-smi lists every physical GPU whatever
    # CUDA_VISIBLE_DEVICES says, while the workers inherit that mask from os.environ (DeviceInstaller keeps it to the
    # usable GPUs): physical [61, 86] with only the sm_61 one visible gives [61], not a max() of 86 keeping the CUDA 13
    # packages it cannot run. The GPUs are read once, the mask on every call. [] where it cannot be told: no nvidia-smi,
    # a driver without the compute_cap field (before R510), a visible GPU without one, a MIG instance in the mask (its
    # GPU is not in the query), no GPU visible. Nothing is skipped for it then
    if 'cuda_gpus' not in gpu_probe:
        gpus = []
        exe = shutil.which('nvidia-smi')
        if exe:
            try:
                res = subprocess.run([exe, '--query-gpu=pci.bus_id,uuid,compute_cap', '--format=csv,noheader'], capture_output=True, text=True, errors='replace', timeout=15)
                if res.returncode == 0:
                    rows = []
                    for line in res.stdout.splitlines():
                        fields = [field.strip() for field in line.split(',')]
                        if len(fields) == 3:
                            m = re.fullmatch(r'(\d+)\.(\d)', fields[2])
                            rows.append((fields[0], fields[1].lower(), int(m.group(1)) * 10 + int(m.group(2)) if m else None))
                    # CUDA's ordinals under CUDA_DEVICE_ORDER=PCI_BUS_ID (set above): ascending PCI bus id
                    gpus = [(uuid, cap) for _, uuid, cap in sorted(rows, key=lambda row: row[0])]
            except Exception:
                gpus = []
        gpu_probe['cuda_gpus'] = gpus
    gpus = gpu_probe['cuda_gpus']
    visible = os.environ.get('CUDA_VISIBLE_DEVICES')
    if visible is None:
        seen = list(range(len(gpus)))
    else:
        # CUDA's own reading: ordinals or GPU UUIDs (a unique prefix is enough), the list ending at the first entry
        # naming no GPU ('0,2,-1,1': GPUs 0 and 2, '' or '-1': none)
        seen = []
        for entry in visible.split(','):
            entry = entry.strip().lower()
            if entry.startswith('mig-'):
                return []
            if entry.isdigit():
                match = [int(entry)] if int(entry) < len(gpus) else []
            elif entry.startswith('gpu-'):
                match = [i for i, (uuid, _) in enumerate(gpus) if uuid.startswith(entry)]
            else:
                match = []
            if len(match) != 1:
                break
            if match[0] not in seen:
                seen.append(match[0])
    caps = [gpus[i][1] for i in seen]
    return [] if None in caps else caps

def cuda_archs_cover(arch_list:list, cap:int)->bool:
    # a CUDA build built for arch_list has kernels for the GPU of compute capability cap (major * 10 + minor, as
    # get_cuda_compute_caps() gives it): its own SASS (sm_XY runs on the same major, minor Y or above) or PTX (compute_XY,
    # compiled on the fly for XY and above). sm_75, sm_90a, sm_120, compute_120: the digits are major * 10 + minor
    major, minor = divmod(cap, 10)
    for arch in arch_list:
        m = re.fullmatch(r'(sm|compute)_(\d+)[a-z]?', arch)
        if not m:
            continue
        arch_major, arch_minor = divmod(int(m.group(2)), 10)
        if m.group(1) == 'sm' and arch_major == major and arch_minor <= minor:
            return True
        if m.group(1) == 'compute' and (arch_major, arch_minor) <= (major, minor):
            return True
    return False

# ---------------------------------------------------------------------
# TLS trust
# ---------------------------------------------------------------------
def ssl_patch()->None:
    # stdlib urllib (torch.hub -> demucs/pyannote checkpoints, urllib.request.urlopen) trusts only the python build's
    # own OpenSSL store, stale or empty on some hosts (uv/python.org builds on macOS: "certificate has expired",
    # "unable to get local issuer certificate") while requests/huggingface_hub already trust certifi.
    # Give urllib the certifi roots on top of the system store: SSL_CERT_FILE/SSL_CERT_DIR and corporate CAs
    # stay honored, OpenSSL picks the time-valid issuer when both stores hold one, verification stays on.
    # Idempotent: safe on every lib.conf import (spawn children re-import it)
    if getattr(ssl._create_default_https_context, 'e2a_certifi', False):
        return
    try:
        import certifi
        cafile = certifi.where()
    except Exception:
        return
    if not os.path.isfile(cafile):
        return
    def _create_https_context(*args, **kwargs)->ssl.SSLContext:
        ctx = ssl.create_default_context(*args, **kwargs)
        try:
            ctx.load_verify_locations(cafile=cafile)
        except Exception:
            pass
        return ctx
    _create_https_context.e2a_certifi = True
    ssl._create_default_https_context = _create_https_context

ssl_patch()

# ---------------------------------------------------------------------
# Hugging Face token
# ---------------------------------------------------------------------
def hf_token_setup()->None:
    # e2a's shared token goes to E2A_HF_TOKEN, never to HF_TOKEN: downloads go anonymously, or with the user's own
    # HF_TOKEN when they set one, so public models count against the user's own IP or account, not against the egress
    # quota of e2a's shared account (every e2a install downloading through it hit the Hub's "large amount of egress"
    # warning). hf_gated() sends e2a's token only to the gated repos that refuse the first request
    from cryptography.fernet import Fernet
    os.environ['E2A_HF_TOKEN'] = Fernet(fernet_key.encode('utf-8')).decrypt(fernet_data).decode('utf-8')

def hf_refused(exc:BaseException)->bool:
    # a gated repo refusing the request (anonymous: 401, a token whose account did not accept its conditions: 403):
    # huggingface_hub's GatedRepoError anywhere in the chain, as is or wrapped (transformers raises an OSError from it)
    cur, depth = exc, 0
    while cur is not None and depth < 8:
        if type(cur).__name__ == 'GatedRepoError':
            return True
        cur, depth = cur.__cause__ or cur.__context__, depth + 1
    return False

def hf_egress_refused(exc:BaseException)->bool:
    # the account of the token sent is out of its egress (download) allowance: EgressLimitError (huggingface_hub 2.7+),
    # the same 402 as a plain HfHubHTTPError before it, as is or wrapped (LocalEntryNotFoundError raised from it)
    cur, depth = exc, 0
    while cur is not None and depth < 8:
        if type(cur).__name__ == 'EgressLimitError' or getattr(getattr(cur, 'response', None), 'status_code', None) == 402:
            return True
        cur, depth = cur.__cause__ or cur.__context__, depth + 1
    return False

def hf_gated(call:Callable, *args:Any, **kwargs:Any)->Any:
    # call(*args, **kwargs), a huggingface_hub request taking a token (hf_hub_download, snapshot_download,
    # get_hf_file_metadata...) or a wrapper passing it through: as is first, again with e2a's shared token when a
    # gated repo refused it. That token's account out of its egress allowance: the gated repo's refusal stands, so
    # its callers keep their own answer (alert: accept the conditions, set HF_TOKEN; zipvoice: its ungated fallback)
    try:
        return call(*args, **kwargs)
    except Exception as e:
        token = os.environ.get('E2A_HF_TOKEN')
        if not token or kwargs.get('token') == token or not hf_refused(e):
            raise
        try:
            return call(*args, **{**kwargs, 'token': token})
        except Exception as shared:
            if not hf_egress_refused(shared):
                raise
            raise e

# the Hub answers an anonymous request with an X-HF-Warning header ("You are sending unauthenticated requests to the HF
# Hub. Please set a HF_TOKEN..."), which huggingface_hub logs once per process: check_voices() made it show at every
# launch. e2a is anonymous on purpose (hf_gated(): the user's own HF_TOKEN when set, e2a's shared token for gated repos
# only), so that notice is dropped; the Hub's other warnings (deprecations, quotas) still reach the terminal
def hf_log_filter(record:logging.LogRecord)->bool:
    return 'unauthenticated requests' not in record.getMessage().lower()

logging.getLogger('huggingface_hub.utils._http').addFilter(hf_log_filter)

# ---------------------------------------------------------------------
# Global settings
# ---------------------------------------------------------------------
max_upload_size = '6GB' # MB or GB
tmp_expire = 60 # days
models_evict_enabled = True # a full models drive removes the least recently used models (TTS, stanza, argos) to make room (downloaded again when needed), False never removes any
models_free_min = 2 # in GB, left free on the models drive when a model downloads
max_ebook_textarea_length = 1024 # chars
default_vram_flush_ratio = 0.85 # 0 disables the check
bug_report_enabled = True # automatic anonymized crash/exception reports (DO_NOT_TRACK=1 also disables)
bug_report_url = 'https://www.radsl.net/bug_report.lol' # https endpoint receiving the JSON bug report (POST), empty disables the reporter
bug_reports_dir = os.path.join(tmp_dir, 'bug_reports')

# ---------------------------------------------------------------------
# Interface configuration
# ---------------------------------------------------------------------
interface_host = '0.0.0.0'
interface_port = 7860
interface_shared_tmp_expire = 3 # in days
interface_concurrency_limit = 1 # or None for unlimited multiple parallele user conversion
interface_progress_interval = 0.2 # in seconds, min delay between two progress bar updates sent to the browser

interface_component_options = {
    "gr_tab_xtts_params": True,
    "gr_tab_bark_params": True,
    "gr_tab_zonos_params": True,
    "gr_tab_gptsovits_params": True,
    "gr_tab_orpheus_params": True,
    "gr_tab_sparktts_params": True,
    "gr_tab_chattts_params": True,
    "gr_tab_csm_params": True,
    "gr_group_voice_file": True,
    "gr_group_custom_model": True,
    "gr_tab_abs_params": True
}

# ---------------------------------------------------------------------
# UI directories
# ---------------------------------------------------------------------
audiobooks_gradio_dir = os.path.abspath(os.path.join('audiobooks','gui','gradio'))
audiobooks_host_dir = os.path.abspath(os.path.join('audiobooks','gui','host'))
audiobooks_cli_dir = os.path.abspath(os.path.join('audiobooks','cli'))

# ---------------------------------------------------------------------
# files and audio supported formats
# ---------------------------------------------------------------------
ebook_formats = [
    ".epub", ".mobi", ".azw3", ".fb2", ".lrf", ".rb", ".snb", ".tcr", ".pdf",
    ".txt", ".rtf", ".doc", ".docx", ".html", ".odt", ".azw", ".tiff", ".tif",
    ".png", ".jpg", ".jpeg", ".bmp", ".pptx", ".zip"
]
voice_formats = [
    ".mp4", ".m4b", ".m4a", ".mp3", ".wav", ".aac", ".flac", ".alac", ".ogg",
    ".aiff", ".aif", ".wma", ".dsd", ".opus", ".pcmu", ".pcma", ".gsm"
]
output_formats = [
    "aac", "flac", "mp3", "m4b", "m4a", "ogg", "mp4", "mov", "wav", "webm"
]
default_audio_proc_samplerate = 24000
default_audio_proc_format = 'flac' # or 'ogg', 'wav' (wav format is ok but limited to process files < 4GB)
default_output_format = 'm4b'
default_output_channel = 'mono' # mono or stereo
default_output_split = False
default_output_split_hours = '6' # if the final output exceeds output_split_hours * 2 hours, the final file is split by output_split_hours plus any remaining time.
default_voice_separation_engine = 'voice_isolator' # background removal of an uploaded voice: 'demucs' (htdemucs, torch) or 'voice_isolator' (Inworld Voice Isolator on audio.cpp, GPU devices only: demucs on CPU or if it cannot run)
default_abs_url = 'http://127.0.0.1:13378'
default_abs_api_token = ''
default_abs_library = ''