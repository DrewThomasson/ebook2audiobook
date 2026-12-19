import os, re, json, stat, time, uuid, errno, shutil, threading, contextlib

from pathlib import Path
from typing import Any, Iterator
from lib import conf
from lib.conf import tts_dir, hf_gated
from lib.conf_models import default_engine_settings
from lib.lang import legends

# The TTS models e2a downloads under tts_dir, the least recently used removed first when their drive runs out of space:
# each one downloads again on its next use. A model folder goes whole, and only what a fresh install has not downloaded
# yet goes:
#   tts_dir/models--org--repo               huggingface_hub cache (hf_download, transformers, pyannote) and its .locks entry
#   tts_dir/tts_models--lang--set--name     coqui's models (vocoder_models--, voice_conversion_models-- alike)
#   tts_dir/org--repo, faster-whisper-name  the ASR snapshots of the worker engines
#   tts_dir/xet                             huggingface_hub's xet chunk cache
#   tts_dir/<engine>/org--repo              an engine's own snapshots (local_dir), tts_dir/piper/<voice> piper's voices
#   tts_dir/audiocpp/org--repo              audio.cpp's GGUF repos (not packages/, its servers)
# Never anything else (nltk_data, gptsovits' pretrained_models, the custom models in models/__sessions, a folder linked
# from elsewhere...), and never a model in use: one a running e2a used since it started (models_used() stamps the folders
# its downloads and its engines use, with its pid), one written since this process started (its own downloads, the
# worker processes' ones too, a download in progress), the one a download makes room for.
# An old lib/conf.py put back after an update lacks the settings below: their defaults then
evict_enabled = bool(getattr(conf, 'models_evict_enabled', True))
free_min = int(float(getattr(conf, 'models_free_min', 2) or 0) * 1024 ** 3)
started = time.time()
ledger_name = '.e2a_models_used.json'
trash_prefix = '.evicted-'
coqui_prefixes = ('tts_models--', 'vocoder_models--', 'voice_conversion_models--')
hub_prefixes = ('models--', 'datasets--', 'spaces--')
containers = frozenset([*default_engine_settings, 'audiocpp'])
kept_names = frozenset(['packages', 'nltk_data'])
# the OS refusing a write for lack of room: bytes or inodes (ENOSPC both) or the user's quota (EDQUOT, POSIX only)
full_errnos = {errno.ENOSPC, getattr(errno, 'EDQUOT', errno.ENOSPC)}
full_re = re.compile(r'no space left on device|not enough space on the disk|disk quota exceeded|\[errno 28\]|\[winerror 112\]|\benospc\b', re.IGNORECASE)
_lock = threading.RLock()
_state = threading.local()

def disk_full(e:BaseException, folder:str|None=None)->bool:
    # a full drive behind e: an OSError ENOSPC or EDQUOT anywhere in the chain (Windows ERROR_DISK_FULL and
    # ERROR_HANDLE_DISK_FULL map to ENOSPC too), its text when it comes back from a worker process, or for a worker that
    # only reports its exit code, folder's drive left nearly full by the failed download
    err, seen = e, set()
    while err is not None and id(err) not in seen:
        seen.add(id(err))
        if (isinstance(err, OSError) and err.errno in full_errnos) or full_re.search(str(err)):
            return True
        err = err.__cause__ or err.__context__
    if folder is not None:
        free = _free(folder)
        return free is not None and free < 512 * 1024 ** 2
    return False

def models_used(*items:Any)->None:
    # stamps the model folders behind items as used now by this process: paths (a file or a folder under tts_dir), repo
    # ids or coqui model names ('org/repo', 'tts_models/en/ljspeech/vits'), or an engine instance, its path and name
    # attributes then (the ones a failed load set too: they stay this process's own while the load is retried)
    units = set()
    for item in items:
        if item is None:
            continue
        values = [item] if isinstance(item, (str, os.PathLike)) else _engine_values(item)
        for value in values:
            units |= _units_of(value)
    if not units:
        return
    now = time.time()
    pid = os.getpid()
    try:
        with _locked():
            ledger = _ledger_read()
            for unit in units:
                key = _key(unit)
                entry = ledger.get(key) if isinstance(ledger.get(key), dict) else {}
                pids = [p for p in entry.get('pids', []) if p != pid and _alive(p)]
                ledger[key] = {'used': now, 'pids': pids + [pid]}
            _ledger_write(ledger)
    except Exception as e:
        # the bookkeeping never stops a download or a model load
        print(f'models_used() error: {e}')

def models_room(needed:int, folder:str=tts_dir, keep:tuple=())->int:
    # removes the least recently used model folders of tts_dir until needed bytes are free on folder's drive (a folder on
    # another drive gains nothing from it: none removed). keep: folders never removed, the one a download goes in.
    # Returns the bytes freed
    if not evict_enabled or needed <= 0:
        return 0
    free = _free(folder)
    if free is None or free >= needed:
        return 0
    device = _device(folder)
    freed = 0
    try:
        freed = _evict(needed, folder, device, keep)
    except Exception as e:
        # the download or the load goes on, the drive still full fails it with its own alert
        print(f'models_room() error: {e}')
    return freed

def _evict(needed:int, folder:str, device:int|None, keep:tuple)->int:
    freed = 0
    with _locked():
        # what an earlier removal cut short left (a file still open on Windows) goes first
        _purge_trash()
        free = _free(folder) or 0
        ledger = _ledger_read()
        kept = {os.path.normcase(os.path.abspath(unit)) for unit in keep if unit}
        candidates = []
        for unit in _units():
            entry = ledger.get(_key(unit)) if isinstance(ledger.get(_key(unit)), dict) else {}
            if os.path.normcase(unit) in kept or any(_alive(p) for p in entry.get('pids', [])) or _device(unit) != device:
                continue
            size, newest = _measure(unit)
            used = entry.get('used', 0) if isinstance(entry.get('used', 0), (int, float)) else 0
            # written since this process started and after the last stamp (a process that ended stamps the folders it
            # downloaded in): one of this process's downloads, its worker processes' ones too, maybe still in progress
            # (2s: FAT's precision)
            if newest >= started - 2 and newest > used + 2:
                continue
            candidates.append((max(newest, used), size, unit))
        candidates.sort()
        for used, size, unit in candidates:
            if free >= needed:
                break
            if _remove(unit):
                freed += size
                ledger.pop(_key(unit), None)
                msg = legends['msg_model_evicted'].format(model=_label(unit), size=size_text(size), date=time.strftime('%Y-%m-%d', time.localtime(used)))
                print(msg)
                now_free = _free(folder)
                free = now_free if now_free is not None else free + size
        # entries of folders gone (removed here, by hand, or never downloaded) whose processes ended
        for key in [k for k, v in ledger.items() if not os.path.isdir(os.path.join(tts_dir, *k.split('/'))) and not (isinstance(v, dict) and any(_alive(p) for p in v.get('pids', [])))]:
            ledger.pop(key, None)
        _ledger_write(ledger)
    return freed

def models_reclaim(since:float)->int:
    # a model load failed on a full models drive (a download whose size is not known beforehand: worker processes,
    # coqui, piper): the coqui models written since `since` go, coqui takes any existing folder for a complete model and
    # the load retried would fail on a half written one, then the least recently used models until max(free_min, 1 GB)
    # more is free. Returns the bytes freed by the latter, 0 when retrying cannot help: nothing left to remove, or the
    # models drive is not the full one
    try:
        with _locked():
            for unit in _units():
                if os.path.dirname(unit) == tts_dir and os.path.basename(unit).startswith(coqui_prefixes) and _measure(unit)[1] >= since - 2:
                    _remove(unit)
    except Exception as e:
        print(f'models_reclaim() error: {e}')
    step = max(free_min, 1024 ** 3)
    free = _free(tts_dir)
    if free is None or free >= step:
        return 0
    return models_room(free + step, tts_dir)

def hf_folder(**kwargs:Any)->str|None:
    # the model folder a hf_hub_download(**kwargs) writes in
    if kwargs.get('local_dir'):
        return _unit(str(kwargs['local_dir']))
    repo_id = kwargs.get('repo_id')
    if not repo_id:
        return None
    cache_dir = kwargs.get('cache_dir') or os.environ.get('HF_HUB_CACHE') or tts_dir
    return _unit(os.path.join(str(cache_dir), f"{kwargs.get('repo_type') or 'model'}s--{repo_id.replace('/', '--')}"))

def hf_make_room(**kwargs:Any)->None:
    # before hf_hub_download(**kwargs) fetches a file not on disk yet: its size (a HEAD request to the Hub, as gated as
    # the download) and free_min more made free on its drive, the least recently used models removed for it. The download
    # goes on whatever happens here (size unknown, the Hub unreachable, nothing left to remove): a drive still too full
    # fails it as before, with the disk full alert
    if not evict_enabled:
        return
    try:
        from huggingface_hub import get_hf_file_metadata, hf_hub_url, try_to_load_from_cache
        repo_id = kwargs['repo_id']
        filename = f"{kwargs['subfolder']}/{kwargs['filename']}" if kwargs.get('subfolder') else kwargs['filename']
        local_dir = kwargs.get('local_dir')
        if local_dir:
            if os.path.isfile(os.path.join(str(local_dir), filename)):
                return
        elif isinstance(try_to_load_from_cache(repo_id, filename, cache_dir=kwargs.get('cache_dir'), revision=kwargs.get('revision'), repo_type=kwargs.get('repo_type')), str):
            return
        url = hf_hub_url(repo_id, kwargs['filename'], subfolder=kwargs.get('subfolder'), repo_type=kwargs.get('repo_type'), revision=kwargs.get('revision'))
        token = {'token': kwargs['token']} if 'token' in kwargs else {}
        metadata = hf_gated(get_hf_file_metadata, url, **token)
    except Exception:
        return
    if not metadata.size:
        return
    unit = hf_folder(**kwargs)
    # a download cut earlier resumes from its <etag>.incomplete file (blobs/ of the cache, .cache/ of a local_dir)
    partial = 0
    if unit and metadata.etag:
        for root, _, files in os.walk(unit):
            for name in files:
                if name.endswith(f'{metadata.etag}.incomplete'):
                    try:
                        partial += os.path.getsize(os.path.join(root, name))
                    except OSError:
                        pass
    models_room(metadata.size - partial + free_min, str(local_dir or kwargs.get('cache_dir') or tts_dir), keep=(unit,))

@contextlib.contextmanager
def _locked()->Iterator[None]:
    # the ledger and the removals, one e2a thread or process at a time (GUI sessions, a CLI run beside the GUI). The
    # file lock is taken once per thread: a second one on the same file from the same process would wait for itself
    with _lock:
        if getattr(_state, 'depth', 0):
            _state.depth += 1
            try:
                yield
            finally:
                _state.depth -= 1
            return
        file_lock = None
        try:
            from filelock import FileLock
            os.makedirs(tts_dir, exist_ok=True)
            file_lock = FileLock(os.path.join(tts_dir, '.e2a_models_used.lock'), timeout=120)
            file_lock.acquire()
        except Exception:
            # no filelock module, a lock file the full drive refuses, or another e2a holding it too long: this process only
            file_lock = None
        _state.depth = 1
        try:
            yield
        finally:
            _state.depth = 0
            if file_lock is not None:
                file_lock.release()

def _ledger_read()->dict:
    try:
        with open(os.path.join(tts_dir, ledger_name), 'r', encoding='utf-8') as f:
            ledger = json.load(f)
        return ledger if isinstance(ledger, dict) else {}
    except (OSError, ValueError):
        return {}

def _ledger_write(ledger:dict)->None:
    path = os.path.join(tts_dir, ledger_name)
    tmp = f'{path}.{os.getpid()}.tmp'
    try:
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(ledger, f, indent=1, sort_keys=True)
        os.replace(tmp, path)
    except OSError:
        # a full drive refuses even this small file: the stamps wait for the next write
        try:
            os.remove(tmp)
        except OSError:
            pass

def _alive(pid:Any)->bool:
    # an e2a process still running (a pid reused since only keeps a model longer)
    if not isinstance(pid, int) or isinstance(pid, bool) or pid <= 0:
        return False
    if pid == os.getpid():
        return True
    try:
        import psutil
        return psutil.pid_exists(pid)
    except ImportError:
        pass
    if os.name == 'nt':
        # os.kill() ends the process on Windows: without psutil the model stays
        return True
    try:
        os.kill(pid, 0)
    except PermissionError:
        return True
    except OSError:
        return False
    return True

def _engine_values(engine:Any)->list:
    # an engine's own attributes holding a path or a model name (model_dir, asr_dir, model_path, model_repo...): its
    # presets and settings dicts are left out, they name every model the engine has, not the one it loaded
    values = []
    for value in getattr(engine, '__dict__', {}).values():
        if isinstance(value, (str, os.PathLike)):
            values.append(value)
        elif isinstance(value, (list, tuple)):
            values += [v for v in value if isinstance(v, (str, os.PathLike))]
    return values

def _units_of(value:Any)->set:
    try:
        value = os.fspath(value)
    except TypeError:
        return set()
    if not isinstance(value, str) or not value or len(value) > 1024 or '\n' in value:
        return set()
    if os.path.isabs(value):
        unit = _unit(value)
        return {unit} if unit else set()
    if '/' in value and ' ' not in value and ':' not in value:
        # 'org/repo' (huggingface_hub cache, an ASR snapshot) or a coqui model name, only when on disk
        name = value.strip('/').replace('/', '--')
        return {path for path in (os.path.join(tts_dir, name), os.path.join(tts_dir, f'models--{name}')) if _unit(path) and os.path.isdir(path)}
    return set()

def _unit(path:str)->str|None:
    # the model folder holding path (or path itself), None outside tts_dir and for what is never removed
    try:
        rel = os.path.relpath(os.path.abspath(path), tts_dir)
    except ValueError:
        # another Windows drive
        return None
    parts = Path(rel).parts
    if not parts or parts[0] in (os.curdir, os.pardir):
        return None
    if parts[0] in containers:
        if len(parts) < 2 or not _unit_name(parts[1], parts[0]):
            return None
        return os.path.join(tts_dir, parts[0], parts[1])
    return os.path.join(tts_dir, parts[0]) if _unit_name(parts[0], None) else None

def _unit_name(name:str, container:str|None)->bool:
    if name.startswith('.') or name in kept_names:
        return False
    if container is None:
        return '--' in name or name.startswith('faster-whisper-') or name == 'xet'
    # piper's voices are named after themselves, every other folder of an engine after the repo it comes from
    return container == 'piper' or '--' in name

def _units()->list:
    # the model folders on disk; a link (a folder kept on another drive by the user) is not one
    units = []
    for entry in _scan(tts_dir):
        if not entry.is_dir(follow_symlinks=False):
            continue
        if entry.name in containers:
            units += [sub.path for sub in _scan(entry.path) if sub.is_dir(follow_symlinks=False) and _unit_name(sub.name, entry.name)]
        elif _unit_name(entry.name, None):
            units.append(entry.path)
    return units

def _scan(folder:str)->list:
    try:
        with os.scandir(folder) as entries:
            return list(entries)
    except OSError:
        return []

def _measure(folder:str)->tuple:
    # (bytes held, last write): links are not followed (the huggingface_hub snapshots link to its blobs), the change
    # time counts as a write (an archive extracted with its own dates)
    size = 0
    newest = 0.0
    for root, dirs, files in os.walk(folder):
        for name in [os.curdir] + dirs + files:
            try:
                st = os.lstat(os.path.join(root, name))
            except OSError:
                continue
            newest = max(newest, st.st_mtime, st.st_ctime)
            if stat.S_ISREG(st.st_mode):
                size += st.st_size
    return size, newest

def _remove(unit:str)->bool:
    # renamed out of the way first, in one step: an engine never finds a half removed model (coqui takes any existing
    # folder for a complete one), and a file still open (Windows) refuses the rename, the model stays whole
    trash = os.path.join(os.path.dirname(unit), f'{trash_prefix}{uuid.uuid4().hex[:8]}')
    try:
        os.rename(unit, trash)
    except OSError:
        return False
    shutil.rmtree(trash, ignore_errors=True)
    name = os.path.basename(unit)
    if os.path.dirname(unit) == tts_dir and name.startswith(hub_prefixes):
        shutil.rmtree(os.path.join(tts_dir, '.locks', name), ignore_errors=True)
    return True

def _purge_trash()->None:
    for folder in [tts_dir] + [os.path.join(tts_dir, name) for name in containers]:
        for entry in _scan(folder):
            if entry.name.startswith(trash_prefix) and entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path, ignore_errors=True)

def _key(unit:str)->str:
    return Path(os.path.relpath(unit, tts_dir)).as_posix()

def _label(unit:str)->str:
    # models--coqui--XTTS-v2 as coqui/XTTS-v2, an engine's folder with its engine: SWivid/F5-TTS (f5tts)
    parts = Path(os.path.relpath(unit, tts_dir)).parts
    name = parts[-1]
    for prefix in hub_prefixes:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    name = name.replace('--', '/')
    return f'{name} ({parts[0]})' if len(parts) > 1 else name

def size_text(size:int)->str:
    return f'{size / 1024 ** 3:.1f} GB' if size >= 1024 ** 3 else f'{size / 1024 ** 2:.0f} MB'

def _probe(path:str)->str|None:
    # the nearest existing folder of path (a download target not created yet)
    probe = os.path.abspath(path)
    while not os.path.isdir(probe):
        parent = os.path.dirname(probe)
        if parent == probe:
            return None
        probe = parent
    return probe

def _free(path:str)->int|None:
    probe = _probe(path)
    try:
        return shutil.disk_usage(probe).free if probe else None
    except OSError:
        return None

def _device(path:str)->int|None:
    probe = _probe(path)
    try:
        return os.stat(probe).st_dev if probe else None
    except OSError:
        return None
