import os, sys, platform, json, psutil, subprocess, re, math

from typing import Any
from lib.conf import NATIVE, FULL_DOCKER, vulkan_loader

# the memory of each Vulkan GPU, run in a fresh interpreter (argv[1]: the system loader): a driver crashing or hanging at
# instance creation takes the probe down, not e2a. Prints one JSON list, in the loader's order (GGML_VK_VISIBLE_DEVICES
# indices): {name, type (1 integrated, 2 discrete, 3 virtual, 4 cpu), budget (VK_EXT_memory_budget read), heaps:
# [[size, flags, budget, usage]]}. Budget and usage are this process's: it allocates nothing, so budget is what the
# driver leaves to a new process with the other ones' allocations (e2a's torch, a native server) taken out
vulkan_memory_code = r'''
import sys, json, ctypes
try:
    vk = ctypes.CDLL(sys.argv[1])
except OSError:
    print('[]')
    sys.exit(0)
class AppInfo(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('pApplicationName', ctypes.c_char_p), ('applicationVersion', ctypes.c_uint32), ('pEngineName', ctypes.c_char_p), ('engineVersion', ctypes.c_uint32), ('apiVersion', ctypes.c_uint32)]
class InstanceInfo(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('flags', ctypes.c_uint32), ('pApplicationInfo', ctypes.POINTER(AppInfo)), ('enabledLayerCount', ctypes.c_uint32), ('ppEnabledLayerNames', ctypes.c_void_p), ('enabledExtensionCount', ctypes.c_uint32), ('ppEnabledExtensionNames', ctypes.c_void_p)]
class MemoryType(ctypes.Structure):
    _fields_ = [('propertyFlags', ctypes.c_uint32), ('heapIndex', ctypes.c_uint32)]
class MemoryHeap(ctypes.Structure):
    _fields_ = [('size', ctypes.c_uint64), ('flags', ctypes.c_uint32)]
class MemoryProperties(ctypes.Structure):
    _fields_ = [('memoryTypeCount', ctypes.c_uint32), ('memoryTypes', MemoryType * 32), ('memoryHeapCount', ctypes.c_uint32), ('memoryHeaps', MemoryHeap * 16)]
class MemoryProperties2(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('memoryProperties', MemoryProperties)]
class MemoryBudget(ctypes.Structure):
    _fields_ = [('sType', ctypes.c_int), ('pNext', ctypes.c_void_p), ('heapBudget', ctypes.c_uint64 * 16), ('heapUsage', ctypes.c_uint64 * 16)]
vk.vkCreateInstance.argtypes = [ctypes.POINTER(InstanceInfo), ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
vk.vkEnumeratePhysicalDevices.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
vk.vkGetPhysicalDeviceProperties.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
vk.vkGetPhysicalDeviceMemoryProperties.argtypes = [ctypes.c_void_p, ctypes.POINTER(MemoryProperties)]
vk.vkEnumerateDeviceExtensionProperties.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.POINTER(ctypes.c_uint32), ctypes.c_void_p]
vk.vkDestroyInstance.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
# vkGetPhysicalDeviceMemoryProperties2 is Vulkan 1.1 (instance and device): a 1.0 loader has no such export
get_memory2 = getattr(vk, 'vkGetPhysicalDeviceMemoryProperties2', None)
if get_memory2 is not None:
    get_memory2.argtypes = [ctypes.c_void_p, ctypes.POINTER(MemoryProperties2)]
instance = ctypes.c_void_p()
api_version = 0
# Vulkan 1.1 first, 1.0 where the loader refuses it (VK_ERROR_INCOMPATIBLE_DRIVER)
for api_version in ((1 << 22) | (1 << 12), 1 << 22):
    app = AppInfo(0, None, b'e2a', 0, b'e2a', 0, api_version)
    info = InstanceInfo(1, None, 0, ctypes.pointer(app), 0, None, 0, None)
    if vk.vkCreateInstance(ctypes.byref(info), None, ctypes.byref(instance)) == 0:
        break
    instance = ctypes.c_void_p()
if not instance.value:
    print('[]')
    sys.exit(0)
found = []
try:
    count = ctypes.c_uint32(0)
    vk.vkEnumeratePhysicalDevices(instance, ctypes.byref(count), None)
    handles = (ctypes.c_void_p * max(count.value, 1))()
    vk.vkEnumeratePhysicalDevices(instance, ctypes.byref(count), handles)
    for handle in handles[:count.value]:
        # VkPhysicalDeviceProperties: apiVersion, driverVersion, vendorID, deviceID, deviceType, then deviceName[256]
        props = ctypes.create_string_buffer(1024)
        vk.vkGetPhysicalDeviceProperties(handle, props)
        device_api = int.from_bytes(props.raw[0:4], 'little')
        kind = int.from_bytes(props.raw[16:20], 'little')
        name = props.raw[20:276].split(b'\0', 1)[0].decode('utf-8', 'replace')
        ext_count = ctypes.c_uint32(0)
        vk.vkEnumerateDeviceExtensionProperties(handle, None, ctypes.byref(ext_count), None)
        # VkExtensionProperties: extensionName[256], specVersion
        exts = ctypes.create_string_buffer(260 * max(ext_count.value, 1))
        vk.vkEnumerateDeviceExtensionProperties(handle, None, ctypes.byref(ext_count), exts)
        names = {exts.raw[i * 260:i * 260 + 256].split(b'\0', 1)[0] for i in range(ext_count.value)}
        budget = get_memory2 is not None and api_version >= (1 << 22) | (1 << 12) and device_api >= (1 << 22) | (1 << 12) and b'VK_EXT_memory_budget' in names
        if budget:
            # VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_BUDGET_PROPERTIES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_PROPERTIES_2
            mem_budget = MemoryBudget(1000237000, None)
            mem2 = MemoryProperties2(1000059006, ctypes.addressof(mem_budget))
            get_memory2(handle, ctypes.byref(mem2))
            mem = mem2.memoryProperties
            heaps = [[mem.memoryHeaps[i].size, mem.memoryHeaps[i].flags, mem_budget.heapBudget[i], mem_budget.heapUsage[i]] for i in range(min(mem.memoryHeapCount, 16))]
        else:
            mem = MemoryProperties()
            vk.vkGetPhysicalDeviceMemoryProperties(handle, ctypes.byref(mem))
            heaps = [[mem.memoryHeaps[i].size, mem.memoryHeaps[i].flags, 0, 0] for i in range(min(mem.memoryHeapCount, 16))]
        found.append({'name': name, 'type': kind, 'budget': budget, 'heaps': heaps})
finally:
    vk.vkDestroyInstance(instance, None)
print(json.dumps(found))
'''

class VRAMDetector:
    # a Vulkan probe that crashed, hung or found no GPU is not run again in this process: detect_vram() runs at every
    # model load, a driver hanging at instance creation would cost its timeout each time
    vulkan_probe_failed = False

    def __init__(self):
        self.system = platform.system().lower()

    def _in_docker(self)->bool:
        if os.path.exists("/.dockerenv"):
            return True
        try:
            with open("/proc/1/cgroup", "rt", errors="ignore") as f:
                return any("docker" in line or "containerd" in line for line in f)
        except Exception:
            return False

    def _docker_memory(self):
        paths = [
            "/sys/fs/cgroup/memory.max",                     # cgroups v2
            "/sys/fs/cgroup/memory/memory.limit_in_bytes"   # cgroups v1
        ]
        for p in paths:
            if os.path.exists(p):
                try:
                    with open(p, "rt") as f:
                        val = f.read().strip()
                        if val.isdigit():
                            limit = int(val)
                            if limit > 0 and limit < (1 << 60):
                                used = psutil.virtual_memory().used
                                free = max(limit - used, 0)
                                return free, limit
                except Exception:
                    pass
        mem = psutil.virtual_memory()
        return mem.available, mem.total

    def _windows_commit_available(self)->int:
        # bytes the system can still commit (RAM + pagefile). Windows refuses an allocation past the commit limit even with
        # RAM shown free: other programs holding commit (a VM, an Android emulator) leave e2a less than psutil's available.
        # XTTS then died in an access violation building its GPT on CPU, 3.9GB of commit left, 12GB RAM shown free
        try:
            import ctypes
            class MemoryStatusEx(ctypes.Structure):
                _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + [(name, ctypes.c_ulonglong) for name in ('ullTotalPhys', 'ullAvailPhys', 'ullTotalPageFile', 'ullAvailPageFile', 'ullTotalVirtual', 'ullAvailVirtual', 'ullAvailExtendedVirtual')]
            status = MemoryStatusEx()
            status.dwLength = ctypes.sizeof(MemoryStatusEx)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return int(status.ullAvailPageFile)
        except Exception:
            pass
        return 0

    def _vulkan_memory(self)->dict:
        # the Vulkan GPU the native packages (ggml-vulkan) and the +vulkan torch run on. Without this a Vulkan session
        # fell back to free system RAM: 40GB "free" on a 16GB RX 7800 XT (crash report 403420e07188f51f), compared with
        # the engine's VRAM need and the loaded models' size. The GPU: ggml-vulkan's device 0, the one audio.cpp runs on
        # (audiocpp_worker.py sets no device): the first index GGML_VK_VISIBLE_DEVICES lists when set, in its order and
        # whatever its type, else the first discrete or integrated GPU in the loader's order (ggml-vulkan's default
        # list), else the first device that is no CPU. No ranking by type or size: ggml-vulkan has none, the largest GPU
        # overstated the VRAM of a machine whose first GPU is the smaller one. Discrete / virtual: the first device-local
        # heap, free = budget - usage, as ggml-vulkan reads it (heap size without VK_EXT_memory_budget). Integrated: every
        # heap is shared system RAM, the largest one, its free kept within the RAM free. {} when no GPU answers, or device
        # 0 is a CPU (llvmpipe): the caller falls back to system RAM
        if VRAMDetector.vulkan_probe_failed:
            return {}
        try:
            res = subprocess.run([sys.executable, '-I', '-S', '-c', vulkan_memory_code, vulkan_loader], capture_output=True, text=True, errors='replace', timeout=15, **({'creationflags': 0x08000000} if self.system == 'windows' else {}))
            line = next((l for l in reversed(res.stdout.splitlines()) if l.startswith('[')), None)
            # no JSON: the probe died in the driver
            vk_devices = json.loads(line) if line else []
        except Exception:
            vk_devices = []
        visible = os.environ.get('GGML_VK_VISIBLE_DEVICES')
        if visible is not None:
            # ggml-vulkan's own list: the indices in their order, commas or spaces between them
            order = [int(i) for i in visible.replace(',', ' ').split() if i.isdigit()]
        else:
            order = [i for i, d in enumerate(vk_devices) if d.get('type') in (1, 2)] or [i for i, d in enumerate(vk_devices) if d.get('type') != 4][:1]
        d = vk_devices[order[0]] if order and order[0] < len(vk_devices) else None
        if d is None or d.get('type') not in (1, 2, 3) or not d.get('heaps'):
            VRAMDetector.vulkan_probe_failed = True
            return {}
        if d['type'] == 1:
            heap = max(d['heaps'], key=lambda h: h[0])
        else:
            # VK_MEMORY_HEAP_DEVICE_LOCAL_BIT
            heap = next((h for h in d['heaps'] if h[1] & 1), None)
        if heap is None or heap[0] <= 0:
            VRAMDetector.vulkan_probe_failed = True
            return {}
        total, _, budget, usage = heap
        free = max(budget - usage, 0) if d['budget'] else total
        if d['type'] == 1:
            free = min(free, psutil.virtual_memory().available)
        info = {
            "os": self.system,
            "device_type": "vulkan",
            "device_name": d['name'],
            "free_bytes": free,
            "total_bytes": total,
            "free_vram_gb": self._ceil_gb(free),
            "total_vram_gb": self._ceil_gb(total),
        }
        if not d['budget']:
            info['note'] = 'No VK_EXT_memory_budget in this Vulkan driver: free VRAM is the heap size'
        return info

    @staticmethod
    def _fmt(b:int)->float:
        if not b: return 0.0
        return float(f"{b/(1024**3):.2f}")

    @staticmethod
    def _ceil_gb(b: int) -> int:
        return math.ceil(b / (1024 ** 3)) if b > 0 else 0

    def detect_vram(self, device:str, script_mode:str, as_json:bool=False)->Any:
        info = {}
        in_docker = self._in_docker()
        # Vulkan: no torch API for its memory, read from the driver. macOS runs Metal or a bundled MoltenVK on unified
        # memory, no system loader: system RAM below
        if device == 'vulkan' and self.system != 'darwin':
            info = self._vulkan_memory()
            if info:
                return json.dumps(info, indent=2) if as_json else info
        try:
            import torch
            # ───────────────────────────── Jetson (Unified Memory)
            if device == 'jetson':
                if os.path.exists('/etc/nv_tegra_release'):
                    try:
                        out = subprocess.check_output(['tegrastats','--interval','1000'],timeout=3).decode()
                        m = re.search(r'RAM\s+(\d+)/(\d+)MB',out)
                        if m:
                            used = int(m.group(1)) * 1024 * 1024
                            total = int(m.group(2)) * 1024 * 1024
                            free = total - used
                            info = {
                                "os": self.system,
                                "device_type": "jetson",
                                "device_name": "NVIDIA Jetson (Unified Memory)",
                                "used_bytes": used,
                                "free_bytes": free,
                                "total_bytes": total,
                                "used_vram_gb": self._ceil_gb(used),
                                "free_vram_gb": self._ceil_gb(free),
                                "total_vram_gb": self._ceil_gb(total),
                                "note": "Jetson uses unified system RAM as VRAM."
                            }
                            return json.dumps(info, indent=2) if as_json else info
                    except (subprocess.CalledProcessError, Exception):
                        mem = psutil.virtual_memory()
                        info = {
                            "os": self.system,
                            "device_type": "jetson",
                            "device_name": "NVIDIA Jetson (Unified Memory)",
                            "free_bytes": mem.available,
                            "total_bytes": mem.total,
                            "free_vram_gb": self._ceil_gb(mem.available),
                            "total_vram_gb": self._ceil_gb(mem.total),
                            "note": "tegrastats unavailable; reporting system RAM."
                        }
                        return json.dumps(info, indent=2) if as_json else info

            # ───────────────────────────── CUDA (NVIDIA)
            elif device == 'cuda':
                if torch.cuda.is_available():
                    free, total = torch.cuda.mem_get_info()
                    alloc = torch.cuda.memory_allocated()
                    resv = torch.cuda.memory_reserved()
                    info = {
                        "os": self.system,
                        "device_type": "cuda",
                        "device_name": torch.cuda.get_device_name(0),
                        "free_bytes": free,
                        "total_bytes": total,
                        "allocated_bytes": alloc,
                        "reserved_bytes": resv,
                        "free_vram_gb": self._ceil_gb(free),
                        "total_vram_gb": self._ceil_gb(total),
                        "allocated_vram_gb": self._ceil_gb(alloc),
                        "reserved_vram_gb": self._ceil_gb(resv),
                    }
                    return json.dumps(info, indent=2) if as_json else info

            # ─────────────────────────── ROCm (AMD)
            elif device == 'rocm' and hasattr(torch, 'hip') and torch.hip.is_available():
                free, total = torch.hip.mem_get_info()
                alloc = torch.hip.memory_allocated()
                resv = torch.hip.memory_reserved()
                info = {
                    "os": self.system,
                    "device_type": "rocm",
                    "device_name": torch.hip.get_device_name(0),
                    "free_bytes": free,
                    "total_bytes": total,
                    "allocated_bytes": alloc,
                    "reserved_bytes": resv,
                    "free_vram_gb": self._ceil_gb(free),
                    "total_vram_gb": self._ceil_gb(total),
                    "allocated_vram_gb": self._ceil_gb(alloc),
                    "reserved_vram_gb": self._ceil_gb(resv),
                }
                return json.dumps(info, indent=2) if as_json else info

            # ─────────────────────────── Intel XPU (oneAPI)
            elif device == 'xpu' and hasattr(torch, 'xpu') and torch.xpu.is_available():
                free, total = torch.xpu.mem_get_info()
                alloc = torch.xpu.memory_allocated()
                resv = torch.xpu.memory_reserved()
                info = {
                    "os": self.system,
                    "device_type": "xpu",
                    "device_name": torch.xpu.get_device_name(0),
                    "free_bytes": free,
                    "total_bytes": total,
                    "allocated_bytes": alloc,
                    "reserved_bytes": resv,
                    "free_vram_gb": self._ceil_gb(free),
                    "total_vram_gb": self._ceil_gb(total),
                    "allocated_vram_gb": self._ceil_gb(alloc),
                    "reserved_vram_gb": self._ceil_gb(resv),
                }
                return json.dumps(info, indent=2) if as_json else info

            # ─────────────────────────── Apple MPS (Metal)
            elif device == 'mps' and hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
                mem = psutil.virtual_memory()
                info = {
                    "os": self.system,
                    "device_type": "mps",
                    "device_name": "Apple GPU (Metal)",
                    "free_bytes": mem.available,
                    "total_bytes": mem.total,
                    "free_vram_gb": self._ceil_gb(mem.available),
                    "total_vram_gb": self._ceil_gb(mem.total),
                    "note": "PyTorch MPS does not expose memory info; reporting system RAM"
                }
                return json.dumps(info, indent=2) if as_json else info

        except Exception:
            pass

        # ─────────────────────────── CPU / Docker fallback
        if script_mode == FULL_DOCKER and in_docker:
            free, total = self._docker_memory()
            info = {
                "os": self.system,
                "device_type": "docker",
                "device_name": "Docker Container Memory",
                "free_bytes": free,
                "total_bytes": total,
                "free_vram_gb": self._ceil_gb(free),
                "total_vram_gb": self._ceil_gb(total),
                "note": "Running inside Docker container."
            }
        else:
            mem = psutil.virtual_memory()
            free = mem.available
            commit = self._windows_commit_available() if self.system == 'windows' else 0
            if 0 < commit < free:
                free = commit
            info = {
                "os": self.system,
                "device_type": "cpu",
                "device_name": "System RAM",
                "free_bytes": free,
                "total_bytes": mem.total,
                "free_vram_gb": self._ceil_gb(free),
                "total_vram_gb": self._ceil_gb(mem.total),
            }
            if free < mem.available:
                info['note'] = f"Windows commit limit: {self._fmt(commit)}GB left of RAM + pagefile, {self._fmt(mem.available)}GB RAM free"

        if as_json:
            return json.dumps(info, indent=2)

        # both defaults are in BYTES, like the keys they stand in for: 4096 alone
        # was 4 KB, which _ceil_gb rounded to 1GB and passed off as the total.
        total_vram_bytes = info.get('total_bytes', 4 * 1024 ** 3)
        free_vram_bytes = info.get('free_bytes', 0)
        info['total_vram_gb'] = info.get('total_vram_gb', self._ceil_gb(total_vram_bytes))
        info['free_vram_gb'] = info.get('free_vram_gb', self._ceil_gb(free_vram_bytes))

        # same shape as the accelerator branches above, which all return the full
        # dict: callers reaching for os / device_type / device_name / free_bytes /
        # total_bytes used to get None here and nowhere else.
        return info