import argparse, json, socket, shutil, multiprocessing, sys, uuid, copy, warnings

from pathlib import Path
from lib.conf import *
from lib.conf_lang import default_language_code, language_mapping, install_info
from lib.conf_models import TTS_ENGINES, default_fine_tuned, default_engine_settings
from lib.lang import legends

warnings.filterwarnings('ignore', category=SyntaxWarning)
warnings.filterwarnings('ignore', category=UserWarning, module='jieba._compat')

def init_multiprocessing():
    try:
        multiprocessing.set_start_method('spawn')
    except RuntimeError:
        pass

def check_uv()->bool:
    # every script mode builds a DeviceInstaller, which needs uv: a missing uv stops here, not in its constructor
    from lib.classes.device_installer import DeviceInstaller
    if DeviceInstaller.find_uv():
        return True
    error=f'''***********
{legends['error_uv_missing'].format(url=DeviceInstaller.uv_install_url)}
{install_info}
***********'''
    print(error)
    return False

def check_virtual_env(script_mode:str)->bool:
    current_version=sys.version_info[:2]  # (major, minor)
    search_python_env = str(os.path.basename(sys.prefix))
    if script_mode == FULL_DOCKER:
        return check_uv()
    if search_python_env == 'python_env':
        # the launchers rebuild a python_env of any other python: one outside min/max was made by hand, with packages
        # e2a never resolved for it (a python 3.13 one ran gradio 5.50 against the 6.32 pin and failed in build_interface)
        if current_version < min_python_version or current_version > max_python_version:
            error=f'''***********
{legends['error_python_version'].format(version=f'{current_version[0]}.{current_version[1]}')}
{install_info}
***********'''
            print(error)
            return False
        pyvenv_cfg = os.path.join(sys.prefix, 'pyvenv.cfg')
        conda_meta = os.path.join(sys.prefix, 'conda-meta')
        if os.path.isdir(conda_meta):
            error=f'''***********
{legends['error_venv_conda'].format(env=search_python_env)}
{legends['msg_venv_reinstall'].format(env=search_python_env)}
{install_info}
***********'''
            print(error)
            return False
        if not os.path.isfile(pyvenv_cfg):
            error=f'''***********
{legends['error_venv_invalid'].format(env=search_python_env)}
{legends['msg_venv_reinstall'].format(env=search_python_env)}
{install_info}
***********'''
            print(error)
            return False
        is_uv_venv = False
        try:
            with open(pyvenv_cfg, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip().startswith('uv'):
                        is_uv_venv = True
                        break
        except OSError:
            pass
        if not is_uv_venv:
            error=f'''***********
{legends['error_venv_not_uv'].format(env=search_python_env)}
{legends['msg_venv_reinstall'].format(env=search_python_env)}
{install_info}
***********'''
            print(error)
            return False
        # the launcher writes .provisioned once python_env is fully installed: before that, app.py cannot run on its own
        if not os.path.isfile(os.path.join(sys.prefix, '.provisioned')):
            error=f'''***********
{legends['error_launcher_required']}
{install_info}
***********'''
            print(error)
            return False
        return check_uv()
    if script_mode == NATIVE:
        # app.py started directly with a python outside python_env: e2a is not installed, or not run with its own python
        error=f'''***********
{legends['error_launcher_required']}
{install_info}
***********'''
        print(error)
        return False
    if current_version >= min_python_version and current_version <= max_python_version:
        return check_uv()
    error=f'''***********
{legends['error_wrong_venv']}
{install_info}
***********'''
    print(error)
    return False

def check_python_version(script_mode:str)->bool:
    if script_mode == BUILD_DOCKER or script_mode == NATIVE:
        return True
    current_version = sys.version_info[:2]  # (major, minor)
    if current_version < min_python_version or current_version > max_python_version:
        error = f'''***********
{legends['error_python_version'].format(version=f'{current_version[0]}.{current_version[1]}')}
{install_info}
***********'''
        print(error)
        return False
    else:
        return True

def is_running_in_container()->bool:
    return os.environ.get("IN_DOCKER") == "1"

def check_data_dirs(script_mode:str)->bool:
    # the folders e2a writes into, bind mounted from the host in Docker. One it cannot write to (SELinux label,
    # owner, read-only mount) failed later at the first import writing there with a raw PermissionError.
    # ebooks/ stays out: it is only read and may be mounted read-only on purpose
    denied = []
    for path in (models_dir, voices_dir, tmp_dir, os.path.abspath('audiobooks')):
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, f'.e2a_write_test_{os.getpid()}')
            with open(probe, 'w', encoding='utf-8') as f:
                f.write('')
            os.remove(probe)
        except OSError:
            denied.append(path)
    if not denied:
        return True
    legend_key = 'error_dirs_not_writable_docker' if script_mode == FULL_DOCKER else 'error_dirs_not_writable'
    error = f'''***********
{legends[legend_key].format(dirs=chr(10).join(denied))}
***********'''
    print(error)
    return False

def is_port_in_use(port:int)->bool:
    # interface_host 0.0.0.0 listens on every interface: probe it on loopback. Windows refuses a connect to 0.0.0.0
    # (WSAEADDRNOTAVAIL), so the port always read free there and a second start went on into its own installs
    host = '127.0.0.1' if interface_host in ['0.0.0.0', ''] else interface_host
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.settimeout(2)
        return s.connect_ex((host,port))==0

def port_bind_error(port:int)->str|None:
    # the bind uvicorn makes under gradio's launch(): asyncio binds (interface_host, port) with SO_REUSEADDR on POSIX
    # only. Gradio's own check binds 127.0.0.1 with SO_REUSEADDR, which Windows grants next to a listening socket: a
    # port held where a loopback connect does not reach (another address, a server not accepting) passed both checks
    # and only failed in uvicorn, as "Cannot find empty port" naming neither the holder nor the cause
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if os.name != 'nt':
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind((interface_host or '0.0.0.0', port))
        except OSError as e:
            return str(e)
    return None

def port_error(port:int)->str|None:
    if is_port_in_use(port):
        return legends['error_port_in_use'].format(port=port)
    bind_error = port_bind_error(port)
    if bind_error is not None:
        return legends['error_port_unavailable'].format(port=port, error=bind_error)
    return None

def _is_ipv6_literal(host:str)->bool:
    import ipaddress
    try:
        return isinstance(ipaddress.ip_address(host.strip('[]')), ipaddress.IPv6Address)
    except ValueError:
        return False

def sanitize_proxy_url(value:str)->str:
    # httpx parses proxy URLs with its own URLPattern/normalize_port and raises InvalidURL on what urllib
    # accepted: a bare ipv6 host ('http://::1', 'http://[fe80::1%eth0]') makes the port parse as ':1]'.
    # Wrap any ipv6 literal in brackets (keeping zone ids), leave everything else untouched
    value = value.strip()
    if '://' not in value:
        value = f'http://{value}'
    scheme, sep, rest = value.partition('://')
    if not sep:
        return value
    creds, _, hostport = rest.rpartition('@')
    prefix = f'{scheme}://{creds + "@" if creds else ""}'
    tail = ''
    for delim in ('/', '?', '#'):  # path/query/fragment after the authority stays untouched
        i = hostport.find(delim)
        if i != -1:
            tail = hostport[i:] + tail
            hostport = hostport[:i]
    rebuild = lambda hp: f'{prefix}{hp}{tail}'
    if hostport.startswith('['):
        return rebuild(hostport)  # already bracketed
    host, colon, port = hostport.rpartition(':')
    if colon and port.isdigit():
        return rebuild(f'[{host}]:{port}') if _is_ipv6_literal(host) else rebuild(hostport)
    if _is_ipv6_literal(hostport):
        return rebuild(f'[{hostport}]')
    return rebuild(hostport)

def _hostport_valid(hostport:str)->bool:
    # the form httpx normalize_port accepts: host[:port], an ipv6 literal wrapped in brackets. A trailing
    # ':' or a non-numeric port ('[::1]:1]' style leftovers) is invalid there and would raise InvalidURL
    if not hostport:
        return False
    if hostport.startswith('['):
        host, sep, rest = hostport[1:].partition(']')
        if not sep or not re.fullmatch(r'[0-9A-Fa-f:.%]+', host):
            return False
        return rest == '' or (rest.startswith(':') and rest[1:].isdigit() and 0 < int(rest[1:]) <= 65535)
    host, colon, port = hostport.rpartition(':')
    if colon:
        if ':' in host or not port.isdigit() or not 0 < int(port) <= 65535:
            return False
    elif ':' in hostport:
        return False
    return bool(host)

def proxy_error()->str|None:
    # validate the *_proxy env vars before anything imports httpx/gradio. gradio's processing_utils builds an
    # httpx.Client at import time whose default mounts parse every proxy pattern: one bad entry raised an
    # uncaught InvalidURL ("Invalid port: ':1]'") that killed app.py at import. Repairable values (bare ipv6
    # hosts) get rewritten in place, what stays invalid returns a clear message instead of a crash report
    candidates = {f'{s}_{d}': v for s in ('http', 'https', 'all') for d in ('proxy', 'PROXY')
                  for v in [os.environ.get(f'{s}_{d}', '')] if v}
    for name, value in candidates.items():
        cleaned = sanitize_proxy_url(value)
        scheme, sep, rest = cleaned.partition('://')
        _, _, hostport = rest.rpartition('@')
        hostport = hostport.split('/')[0].split('?')[0].split('#')[0]
        if not sep or scheme not in ('http', 'https', 'socks5', 'socks5h') or not _hostport_valid(hostport):
            return legends['error_invalid_proxy'].format(scheme=name, value=value)
        if cleaned != value:
            os.environ[name] = cleaned
    return None

def kill_previous_instances(script_name: str):
    current_pid = os.getpid()
    this_script_path = os.path.realpath(script_name)
    import psutil
    for proc in psutil.process_iter(['pid', 'cmdline']):
        try:
            cmdline = proc.info['cmdline']
            if not cmdline:
                continue
            # unify case and absolute paths for comparison
            joined_cmd = ' '.join(cmdline).lower()
            if this_script_path.lower().endswith(script_name.lower()) and \
               (script_name.lower() in joined_cmd) and \
               proc.info['pid'] != current_pid:
                print(f"[WARN] Found running instance PID={proc.info['pid']} -> killing it.")
                proc.kill()
                proc.wait(timeout=3)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

def register_dlls()->str|bool:
    candidates = [
        Path(os.environ['USERPROFILE']) / 'scoop' / 'apps' / 'ffmpeg-shared' / 'current' / 'bin',
        # windows arm64 installs ffmpeg-nightly (native winarm64 shared build) instead of ffmpeg-shared
        Path(os.environ['USERPROFILE']) / 'scoop' / 'apps' / 'ffmpeg-nightly' / 'current' / 'bin',
        Path(os.environ.get('PROGRAMFILES', r'C:\Program Files')) / 'ffmpeg' / 'bin',
        Path(os.environ.get('LOCALAPPDATA', '')) / 'Microsoft' / 'WinGet' / 'Links',
    ]
    found = shutil.which('ffmpeg')
    if found:
        candidates.append(Path(found).parent)
    for p in candidates:
        # os.add_dll_directory() takes absolute paths only (WinError 87): shutil.which() returns a bare 'ffmpeg.EXE'
        # when it finds it in the current folder (parent '.'), and a missing LOCALAPPDATA leaves a relative path
        p = p.resolve()
        if p.is_dir() and any(p.glob('avcodec-*.dll')):
            try:
                os.add_dll_directory(str(p))
            except OSError:
                continue
            return str(p)
    return False

def main()->None:
    wsl_cmd = ''
    wsl_extra = ''
    if os.environ.get('DOCKER_IN_WSL', '0') == '1' and os.environ.get('DOCKER_DESKTOP', '0') == '0' and os.environ.get('PODMAN_DESKTOP', '0') == '0': 
        wsl_cmd = 'wsl --user root --'
    if wsl_cmd:
        wsl_extra = f'DEVICE_TAG=cu128'
    else:
        wsl_extra = f'DEVICE_TAG=cu128  & &'

    # Argument parser to handle optional parameters with descriptions
    parser = argparse.ArgumentParser(
        description='Convert eBooks to Audiobooks using a Text-to-Speech model. You can either launch the Gradio interface or run the script in headless mode for direct conversion.',
        epilog=f'''
Example usage: 
Windows native mode:
Gradio/GUI:
ebook2audiobook.cmd
Headless mode:
ebook2audiobook.cmd --headless --ebook '/path/to/file' --language eng
Linux/Mac native mode:
Gradio/GUI:
./ebook2audiobook.command
Headless mode:
./ebook2audiobook.command --headless --ebook '/path/to/file' --language eng
pip/pipx install (all OS, python 3.8+, no clone needed):
pipx install ebook2audiobook
(or: uv tool install ebook2audiobook, or: pip install ebook2audiobook)
Gradio/GUI:
ebook2audiobook
Headless mode:
ebook2audiobook --headless --ebook '/path/to/file' --language eng
Docker build image:
ebook2audiobook --script_mode build_docker [--docker_mode compose|podman]
The first start installs e2a in ~/ebook2audiobook, or in the folder set in E2A_HOME,
where ./ebook2audiobook.command (e2a.sh) or ebook2audiobook.cmd (e2a.cmd) also work.
Run the docker commands printed after a build from that folder.
Uninstall: ebook2audiobook --uninstall (it deletes the audiobooks folder too), then the command it prints.
Docker build image:
Windows:
Docker:
ebook2audiobook.cmd --script_mode build_docker
Docker Compose:
ebook2audiobook.cmd --script_mode build_docker --docker_mode compose
Podman Compose:
ebook2audiobook.cmd --script_mode build_docker --docker_mode podman
Linux/Mac
Docker:
./ebook2audiobook.command --script_mode build_docker
Docker Compose
./ebook2audiobook.command --script_mode build_docker --docker_mode compose
Podman Compose: 
./ebook2audiobook.command --script_mode build_docker --docker_mode podman
Docker run image:
Gradio/GUI:
CPU:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cpu
CUDA:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --gpus all --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cu[118/122/124/126 etc..]
ROCM:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:rocm[6.0/6.1/6.4 etc..]
XPU:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:xpu
JETSON:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --runtime nvidia --rm -it -p 7860:7860 athomasson2/ebook2audiobook:jetson[5/6/7 etc...]
Headless mode:
CPU:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
CUDA:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --gpus all --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cu[118/122/124/126 etc..] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
ROCM:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:rocm[6.0/6.1/6.4 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
XPU:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:xpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
JETSON:
{wsl_cmd} docker run -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --runtime nvidia --rm -it -p 7860:7860 athomasson2/ebook2audiobook:jetson[5/6/7 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
Docker Compose (i.e. cuda 12.8:
Run Gradio GUI:
{wsl_cmd} {wsl_extra} docker compose --profile cuda up --no-log-prefix
Run Headless mode:
{wsl_cmd} {wsl_extra} docker compose --profile cuda run --rm ebook2audiobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
Podman Compose (i.e. cuda 12.8:
Run Gradio GUI:
{wsl_cmd} {wsl_extra} podman-compose -f podman-compose.yml --profile cuda up
Run Headless mode:
{wsl_cmd} {wsl_extra} podman-compose -f podman-compose.yml --profile cuda run --rm ebook2audiobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
SML tags available:
[break] — silence (random range 0.3–0.6 sec.)
[pause] — silence (random range 1.0–1.6 sec.)
[pause:N] — fixed pause (N sec.)
[voice:/path/to/voice/file]...[/voice] — switch voice from default or selected voice from GUI/CLI
[emotion:sad]...[/emotion] — Zonos2 and Zonos3 only: emotion for a passage (happy, sad, angry, surprised, valence, arousal; also fear, disgust, neutral; Zonos3 also calm, confused) or a mix like [emotion:sad=0.7,angry=0.2]; other engines ignore it
''',
        formatter_class=argparse.RawTextHelpFormatter
    )
    tts_engine_list_keys = [*TTS_ENGINES]
    tts_engine_list_values = list(TTS_ENGINES.values())

    all_group = parser.add_argument_group('**** The following options are for container only', 'Optional')
    all_group.add_argument(cli_options[0], type=str, help='Mandatory to build a container. The only value is: build_docker.')
    all_group.add_argument(cli_options[1], type=str, help='Optional. The only values are: podman and compose. without this option standard docker buildx is used.')
    parser.add_argument(cli_options[2], type=str, help='Session to resume the conversion in case of interruption, crash, or reuse of custom models and custom cloning voices.')

    gui_group = parser.add_argument_group('**** The following option is for gradio/gui mode only', 'Optional')
    gui_group.add_argument(cli_options[3], action='store_true', help='''Enable a public shareable Gradio link.''')

    headless_group = parser.add_argument_group('**** The following options are for --headless mode only')
    headless_group.add_argument(cli_options[4], action='store_true', help='Run the script in headless mode')
    headless_group.add_argument(cli_options[5], type=str, help='Path to the ebook file for conversion. Cannot be used when --ebooks_dir or --text is present.')
    headless_group.add_argument(cli_options[6], type=str, help='Relative or absolute path of the directory containing the files to convert. Cannot be used when --ebook or --text is present.')
    headless_group.add_argument(cli_options[7], type=str, help='Raw text for conversion. Cannot be used when --ebook or --ebooks_dir is present.')
    headless_group.add_argument(cli_options[8], type=str, default=default_language_code, help='Language of the e-book. Default language is set in ./lib/lang.py sed as default if not present. All compatible language codes are in ./lib/lang.py')

    headless_optional_group = parser.add_argument_group('optional parameters')
    headless_optional_group.add_argument(cli_options[9], type=str, default=None, metavar='ISO3', help='''Translate ebook to a target language (ISO 639-3 code, e.g. eng, fra, deu) before TTS synthesis.
Uses argostranslate. The target language becomes the effective TTS language for the run.
A copy of the source ebook is made with the _<iso3> suffix so translated and non-translated
outputs stay isolated (independent process folder, audio chunks, and final file).''')
    headless_optional_group.add_argument(cli_options[10], type=str, default=None, help='Path to the voice cloning file for TTS engine. Uses the default voice if not present.')
    headless_optional_group.add_argument(cli_options[11], type=str, default=None, help='''(Optional, --ebooks_dir only) Path to a JSON file mapping ebook path -> voice path.
Each entry overrides --voice for that specific ebook. Missing/null entries fall back to --voice.
Keys may be absolute paths or basenames. Example:
{"book1.epub": "/voices/eng/adult/female/alice.wav", "/abs/path/book2.epub": null}''')
    headless_optional_group.add_argument(cli_options[12], type=str, default=default_device, choices=list(devices.keys())+[k.lower() for k in devices.keys()], help=f'''Processor unit type for the conversion.
Default is set in ./lib/conf.py if not present. The conversion stops if this machine does not have the device
or the TTS engine cannot run on it (no fall back to CPU). With a voice other than the engine's built-in ones, its
voice conversion takes the next GPU (Vulkan included) or CPU when it cannot run on the device, and goes on.''')
    headless_optional_group.add_argument(cli_options[13], type=str, default=TTS_ENGINES['XTTS'], choices=tts_engine_list_keys+tts_engine_list_values, help=f'''Preferred TTS engine (available are: {tts_engine_list_keys+tts_engine_list_values}.
Default depends on the selected language. The tts engine should be compatible with the chosen language''')
    headless_optional_group.add_argument(cli_options[14], type=str, default=None, help='Path to the custom model zip file containing mandatory model files. Please refer to ./lib/models.py')
    headless_optional_group.add_argument(cli_options[15], type=str, default=default_fine_tuned, help='Fine tuned model path. Default is builtin model.')
    headless_optional_group.add_argument(cli_options[16], type=str, default=default_output_format, help=f'Output audio format. Default is {default_output_format} set in ./lib/conf.py')
    headless_optional_group.add_argument(cli_options[17], type=str, default=default_output_channel, help=f'Output audio channel. Default is {default_output_channel} set in ./lib/conf.py')
    headless_optional_group.add_argument(cli_options[18], type=float, default=default_engine_settings[TTS_ENGINES['XTTS']]['temperature'], help=f"""(xtts, gptsovits, orpheus, sparktts, chattts and csm, optional) Temperature for the model. gptsovits default {default_engine_settings[TTS_ENGINES['GPTSOVITS']]['temperature']}, orpheus default {default_engine_settings[TTS_ENGINES['ORPHEUS']]['temperature']}, sparktts default {default_engine_settings[TTS_ENGINES['SPARKTTS']]['temperature']}, chattts default {default_engine_settings[TTS_ENGINES['CHATTTS']]['temperature']}, csm default {default_engine_settings[TTS_ENGINES['CSM']]['temperature']}.
Default to config.json model. Higher temperatures lead to more creative outputs.""")
    headless_optional_group.add_argument(cli_options[19], type=float, default=default_engine_settings[TTS_ENGINES['XTTS']]['length_penalty'], help=f"""(xtts only, optional) A length penalty applied to the autoregressive decoder.
Default to config.json model. Not applied to custom models.""")
    headless_optional_group.add_argument(cli_options[20], type=int, default=default_engine_settings[TTS_ENGINES['XTTS']]['num_beams'], help=f"""(xtts only, optional) Controls how many alternative sequences the model explores. Must be equal or greater than length penalty.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[21], type=float, default=default_engine_settings[TTS_ENGINES['XTTS']]['repetition_penalty'], help=f"""(xtts, gptsovits, orpheus and chattts, optional) A penalty that prevents the autoregressive decoder from repeating itself. gptsovits default {default_engine_settings[TTS_ENGINES['GPTSOVITS']]['repetition_penalty']}, orpheus default {default_engine_settings[TTS_ENGINES['ORPHEUS']]['repetition_penalty']} (1.1 at least keeps it stable), chattts default {default_engine_settings[TTS_ENGINES['CHATTTS']]['repetition_penalty']}.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[22], type=int, default=default_engine_settings[TTS_ENGINES['XTTS']]['top_k'], help=f"""(xtts, gptsovits, sparktts, chattts and csm, optional) Top-k sampling. gptsovits default {default_engine_settings[TTS_ENGINES['GPTSOVITS']]['top_k']}, sparktts default {default_engine_settings[TTS_ENGINES['SPARKTTS']]['top_k']}, chattts default {default_engine_settings[TTS_ENGINES['CHATTTS']]['top_k']}, csm default {default_engine_settings[TTS_ENGINES['CSM']]['top_k']}.
Lower values mean more likely outputs and increased audio generation speed.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[23], type=float, default=default_engine_settings[TTS_ENGINES['XTTS']]['top_p'], help=f"""(xtts, gptsovits, orpheus, sparktts and chattts, optional) Top-p sampling. gptsovits default {default_engine_settings[TTS_ENGINES['GPTSOVITS']]['top_p']}, orpheus default {default_engine_settings[TTS_ENGINES['ORPHEUS']]['top_p']}, sparktts default {default_engine_settings[TTS_ENGINES['SPARKTTS']]['top_p']}, chattts default {default_engine_settings[TTS_ENGINES['CHATTTS']]['top_p']}.
Lower values mean more likely outputs and increased audio generation speed. Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[24], type=float, default=default_engine_settings[TTS_ENGINES['XTTS']]['speed'], help=f"""(xtts, gptsovits and chattts, optional) Speed factor for the speech generation. gptsovits default {default_engine_settings[TTS_ENGINES['GPTSOVITS']]['speed']}.
chattts takes its own speed level instead, an integer from 0 (slowest) to 9, default {default_engine_settings[TTS_ENGINES['CHATTTS']]['speed']}.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[25], action='store_true', help=f"""(xtts only, optional) Enable TTS text splitting. This option is known to not be very efficient.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[26], type=float, default=default_engine_settings[TTS_ENGINES['BARK']]['text_temp'], help=f"""(bark only, optional) Text Temperature for the model.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[27], type=float, default=default_engine_settings[TTS_ENGINES['BARK']]['waveform_temp'], help=f"""(bark only, optional) Waveform Temperature for the model.
Default to config.json model.""")
    headless_optional_group.add_argument(cli_options[37], type=float, default=default_engine_settings[TTS_ENGINES['ZONOS2']]['speaking_rate'], help=f"""(zonos2, zonos3 only, optional) Speaking rate: 0 lets the model pick its own pace,
otherwise about 10 is slow, 15 is natural narration, 30 is very fast. Default {default_engine_settings[TTS_ENGINES['ZONOS2']]['speaking_rate']}.""")
    headless_optional_group.add_argument(cli_options[38], type=float, default=default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_strength'], help=f"""(zonos2, zonos3 only, optional) Emotion strength, multiplier on the emotion mix (0-2).
Default {default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_strength']}.""")
    headless_optional_group.add_argument(cli_options[39], type=float, default=default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_cfg_scale'], help=f"""(zonos2, zonos3 only, optional) Emotion guidance, 1.0 is off, about 1.5 makes the emotion clearer (1-3).
Default {default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_cfg_scale']}.""")
    headless_optional_group.add_argument(cli_options[40], type=str, nargs='?', const=True, default=None, help=f"""(zonos2, zonos3 only, optional) Enable emotion. Alone, every emotion is at 0 (the plain cloned voice);
followed by a mix like happy=0.5,sad=0.2 it uses that mix. Names: happy, sad, angry, surprised (0 to 1),
valence, arousal (-1 to 1).""")
    headless_optional_group.add_argument(cli_options[41], action='store_true', help="""(zonos2, zonos3 only, optional) Auto Emotion: a local multilingual classifier gives each quoted line of dialogue
an [emotion:...] tag when the book is parsed, from its words and narration ("...," he said angrily). Settings are in ./lib/conf_emotion.py""")
    headless_optional_group.add_argument(cli_options[28], type=str, help='Path to the output directory. Default is set in ./lib/conf.py')
    headless_optional_group.add_argument(cli_options[29], type=str, default='', help='Audiobookshelf server URL (e.g. http://localhost:13378).')
    headless_optional_group.add_argument(cli_options[30], type=str, default='', help='Audiobookshelf API token.')
    headless_optional_group.add_argument(cli_options[31], type=str, default='', help='Audiobookshelf library ID.')
    headless_optional_group.add_argument(cli_options[32], action='store_true', help='Add MusicGen music before the first chapter, between chapters, and at the end of the audiobook. Settings are in ./lib/conf_interlude.py')
    headless_optional_group.add_argument(cli_options[33], action='version', version=f'ebook2audiobook version {prog_version}', help='Show the version of the script and exit')

    internal_group = parser.add_argument_group(argparse.SUPPRESS)
    internal_group.add_argument(cli_options[34], type=str, default=None, help=argparse.SUPPRESS)
    internal_group.add_argument(cli_options[35], type=str, default=None, help=argparse.SUPPRESS)

    for arg in sys.argv:
        if arg.startswith('--') and arg not in cli_options:
            error = legends['error_unrecognized_option'].format(arg=arg)
            print(error)
            sys.exit(1)

    args = vars(parser.parse_args())

    if not 'help' in args:
        args['script_mode'] = args['script_mode'] if args['script_mode'] else NATIVE
        # launch checks first, on stdlib only: a direct "python app.py" outside python_env has none of the
        # third-party packages (cryptography, ...) and must get the launcher message, not a ModuleNotFoundError
        if args['script_mode'] == FULL_DOCKER and not is_running_in_container():
            error = legends['error_full_docker_internal'].format(full=FULL_DOCKER, build=BUILD_DOCKER)
            print(error)
            sys.exit(1)
        elif (not check_virtual_env(args['script_mode'])) or (not check_python_version(args['script_mode'])):
            sys.exit(1)
        elif not check_data_dirs(args['script_mode']):
            sys.exit(1)
        # e2a's shared Hugging Face token for gated repos only, the user's own HF_TOKEN kept as is (hf_token_setup())
        hf_token_setup()
        if args['script_mode'] in [NATIVE, FULL_DOCKER]:
            from lib.classes.bug_reporter import bug_reporter
            bug_reporter.install(bug_report_url, prog_version, args['script_mode'], bug_reports_dir, voices_dir, bug_report_enabled and not bug_report_env_opt_out)
        # a malformed *_proxy env var (e.g. an ipv6 literal httpx cannot parse, 'http://[::1]') crashes every
        # httpx client at gradio's import time: check it here, on stdlib only, before anything imports them
        error = proxy_error()
        if error:
            print(error)
            sys.exit(1)
        args['share'] =  args['share'] if args['share'] else False
        args['ebook_mode'] = 'single'
        args['ebook_list'] = None

        if args.get('headless', False) and args.get('share', False):
            error = legends['error_share_headless']
            print(error)
            sys.exit(1)
        elif not args.get('headless', False) and (error := port_error(interface_port)):
            # Check if the port is already in use to prevent multiple launches
            print(error)
            sys.exit(1)

        print(f"v{prog_version} {args['script_mode']} mode")

        from lib.classes.device_installer import DeviceInstaller
        manager = DeviceInstaller()
        device_info_str = manager.check_device_info(args['script_mode'])
        if args['script_mode'] == NATIVE:
            if manager.install_device_packages(device_info_str) == 1:
                error = legends['error_device_packages']
                print(error)
                sys.exit(1)
            import importlib
            importlib.invalidate_caches()
            result = manager.install_python_packages()
            if result == 1:
                sys.exit(1)
        elif args['script_mode'] == FULL_DOCKER:
            # the image's torch is never replaced in a running container: only say when its nightly build has a stable one
            manager.dev_stable_notice()
        if DEVICE_SYSTEM == systems['WINDOWS'] and not register_dlls():
            error = legends['error_shared_dlls']
            print(error)
            sys.exit(1)
        # torch is first imported by lib.core below: without the VC++ runtime it dies there with WinError 126 on
        # c10.dll, filed as a bug (crash report d5c773c53f18e682: MSVCP140.dll missing). The install step only warned
        # and the start went on into that crash. Installed from Microsoft here, behind a UAC prompt: still missing
        # after it (offline, prompt declined), the start stops with where to get it. Present but older than 14.40,
        # msvcp140.dll fails c10.dll's initialization there instead (WinError 1114, same report): updated the same way
        vcredist_missing = manager.vcredist_missing()
        vcredist_outdated = [] if vcredist_missing else manager.vcredist_outdated()
        if vcredist_missing or vcredist_outdated:
            vcredist_missing, vcredist_outdated = manager.install_vcredist(vcredist_missing, vcredist_outdated)
        if vcredist_missing:
            error = legends['error_vcredist_missing'].format(dlls=', '.join(vcredist_missing), url=manager.vcredist_url)
            print(error)
            sys.exit(1)
        if vcredist_outdated:
            error = legends['error_vcredist_outdated'].format(dlls=', '.join(vcredist_outdated), version=manager.vcredist_min_label, url=manager.vcredist_url)
            print(error)
            sys.exit(1)
        if manager.check_voices() == 1:
            error = legends['error_download_voices']
            print(error)
            sys.exit(1)
        try:
            try:
                import lib.core as c
            except ModuleNotFoundError as e:
                # a package install_python_packages() checked a moment ago is gone at import (bug 4ebb2b4c240669eb:
                # argostranslate missing, gradio imported fine by lib.core then without metadata like coqui-tts): the env
                # changed in between, e.g. another start's install pass, which the install lock only keeps from
                # overlapping this start's pass. The pass runs again under the lock, so after any install in progress,
                # puts back what is missing, and lib.core is imported once more. e2a's own modules: nothing to install
                if args['script_mode'] != NATIVE or (e.name or '').split('.', 1)[0] == 'lib':
                    raise
                msg = legends['msg_import_missing_repair'].format(module=e.name)
                print(msg)
                if manager.install_python_packages() == 1:
                    # this pass runs with lib.core's packages loaded (torch, numpy, gradio...): on Windows their files are
                    # locked and cannot be reinstalled, and the env had lost more than e.name (crash report
                    # fde84426e3e1c1ec: minisbd missing, no metadata left for torch, gradio nor argostranslate). A failed
                    # install pass stops e2a with its own message, as the one before every start does, not with a bug
                    # report: the next start's pass runs before anything is loaded
                    error = legends['error_import_missing_restart'].format(module=e.name)
                    print(error)
                    sys.exit(1)
                importlib.invalidate_caches()
                import lib.core as c
        except ImportError as e:
            # Windows Smart App Control / an App Control policy refusing an unsigned module (Python's, a package's)
            from lib.classes.bug_reporter import bug_reporter as reporter
            if not reporter.app_control_blocked(e):
                raise
            error = f'''***********
{legends['error_app_control_blocked'].format(error=e)}
***********'''
            print(error)
            sys.exit(1)
        try:
            c.context = c.SessionContext() if c.context is None else c.context
        except PermissionError as e:
            # the system refusing the pipe multiprocessing.Manager() opens to its server process ([WinError 5] in
            # connection.Pipe(), the pipe e2a just created): a security program or sandbox restricting python, not a bug
            error = f'''***********
{legends['error_session_manager_denied'].format(error=e, python=sys.executable)}
***********'''
            print(error)
            sys.exit(1)
        c.context_tracker = c.SessionTracker() if c.context_tracker is None else c.context_tracker
        c.active_sessions = set() if c.active_sessions is None else c.active_sessions
        error = ''

        if args.get('headless', False):
            args['id'] = args['workflow'] if args['workflow'] else args['session'] if args['session'] else str(uuid.uuid4())
            if args['id'] == workflow_id or not args['session']:
                session = c.context.set_session(args['id'])
            else:
                session_dir = os.path.join(tmp_dir, f"proc-{args['id']}")
                session = c.context.get_session(args['id'])
                if not os.path.exists(session_dir) and not session or (session and not session.get('id', False)):
                    error = legends['error_session_expired_or_missing']
                    print(error)
                    sys.exit(1)
                session = c.context.set_session(args['id'])

            if not c.context_tracker.start_session(args['id']):
                error = legends['error_session_start']
                print(error)
                sys.exit(1)

            args['is_gui_process'] = False
            args['blocks_preview'] = False
            args['interlude_enabled'] = bool(args.get('enable_interlude'))
            args['auto_emotion_enabled'] = bool(args.get('auto_emotion'))
            args['device'] = devices.get(args['device'].upper(), {}).get('proc') or devices['CPU']['proc']
            args['tts_engine'] = TTS_ENGINES[args['tts_engine']] if args['tts_engine'] in TTS_ENGINES.keys() else args['tts_engine'] if args['tts_engine'] in TTS_ENGINES.values() else None
            args['output_split'] = default_output_split
            args['output_split_hours'] = default_output_split_hours
            args['xtts_temperature'] = args['temperature']
            args['xtts_length_penalty'] = args['length_penalty']
            args['xtts_num_beams'] = args['num_beams']
            args['xtts_repetition_penalty'] = args['repetition_penalty']
            args['xtts_top_k'] = args['top_k']
            args['xtts_top_p'] = args['top_p']
            args['xtts_speed'] = args['speed']
            args['xtts_enable_text_splitting'] = False
            args['bark_text_temp'] = args['text_temp']
            args['bark_waveform_temp'] = args['waveform_temp']
            args['zonos_speaking_rate'] = args['speaking_rate']
            args['zonos_emotion_strength'] = args['emotion_strength']
            args['zonos_emotion_cfg_scale'] = args['emotion_cfg_scale']
            # shared with xtts: the argparse defaults above are xtts' values, so gptsovits takes an
            # option only when it is on the command line, otherwise its own default
            for option, key in ((cli_options[24], 'speed'), (cli_options[22], 'top_k'), (cli_options[23], 'top_p'), (cli_options[18], 'temperature'), (cli_options[21], 'repetition_penalty')):
                args[f'gptsovits_{key}'] = args[key] if option in sys.argv else default_engine_settings[TTS_ENGINES['GPTSOVITS']][key]
            # same for orpheus (its speaker is the --fine_tuned preset)
            for option, key in ((cli_options[23], 'top_p'), (cli_options[18], 'temperature'), (cli_options[21], 'repetition_penalty')):
                args[f'orpheus_{key}'] = args[key] if option in sys.argv else default_engine_settings[TTS_ENGINES['ORPHEUS']][key]
            # same for sparktts
            for option, key in ((cli_options[22], 'top_k'), (cli_options[23], 'top_p'), (cli_options[18], 'temperature')):
                args[f'sparktts_{key}'] = args[key] if option in sys.argv else default_engine_settings[TTS_ENGINES['SPARKTTS']][key]
            # same for chattts (its speed is a 0-9 level, rounded from --speed)
            for option, key in ((cli_options[22], 'top_k'), (cli_options[23], 'top_p'), (cli_options[18], 'temperature'), (cli_options[21], 'repetition_penalty'), (cli_options[24], 'speed')):
                args[f'chattts_{key}'] = args[key] if option in sys.argv else default_engine_settings[TTS_ENGINES['CHATTTS']][key]
            args['chattts_speed'] = min(max(int(round(float(args['chattts_speed']))), 0), 9)
            # same for csm
            for option, key in ((cli_options[22], 'top_k'), (cli_options[18], 'temperature')):
                args[f'csm_{key}'] = args[key] if option in sys.argv else default_engine_settings[TTS_ENGINES['CSM']][key]
            args['zonos_emotion_enabled'] = args.get('enable_emotion') is not None
            if args['zonos_emotion_enabled']:
                emotion = {name: 0.0 for name in default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']}
                if args['enable_emotion'] is not True:
                    # --enable_emotion happy=0.5,sad=0.2: named sliders, the others stay at 0
                    try:
                        for item in str(args['enable_emotion']).split(','):
                            name, _, value = item.partition('=')
                            name = name.strip().lower()
                            low = -1.0 if name in ('valence', 'arousal') else 0.0
                            if name not in emotion or not low <= float(value) <= 1.0:
                                raise ValueError(name)
                            emotion[name] = float(value)
                    except ValueError:
                        error = legends['error_zonos_emotion_format']
                        print(error)
                        sys.exit(1)
                for name, value in emotion.items():
                    args[f'zonos_emotion_{name}'] = value
            args['translate_enabled'] = False
            _user_translate_raw = args.get('translate')
            args['translate'] = None
            args['translate_iso1'] = None
            if _user_translate_raw:
                from iso639 import Lang
                tgt = str(_user_translate_raw).strip().lower()
                try:
                    if len(tgt) in (2, 3):
                        ld = Lang(tgt)
                        if ld:
                            tgt = ld.pt3
                except Exception:
                    pass
                if not tgt or tgt not in language_mapping.keys():
                    error = legends['error_translate_target_cli'].format(lang=_user_translate_raw)
                    print(error)
                    sys.exit(1)
                if tgt == args.get('language'):
                    print(f"[translate] target equals source ({tgt}), translation skipped.")
                else:
                    try:
                        tgt_iso1 = Lang(tgt).pt1
                    except Exception:
                        tgt_iso1 = None
                    if not tgt_iso1:
                        error = legends['error_translate_target_cli_iso1'].format(lang=tgt)
                        print(error)
                        sys.exit(1)
                    args['translate_enabled'] = True
                    args['translate'] = tgt
                    args['translate_iso1'] = tgt_iso1

            # -------------------------------------------------------------------------
            specified_input = sum(
                args.get(k, None) is not None
                for k in ('ebook', 'ebooks_dir', 'text')
            )
            if specified_input > 1:
                error = legends['error_one_input_only']
            else:
                if args.get('voice'):
                    if os.path.exists(args['voice']):
                        args['voice'] = os.path.abspath(args['voice'])
                if args.get('custom_model', None) is not None:
                    if os.path.exists(args['custom_model']):
                        args['custom_model'] = os.path.abspath(args['custom_model'])
                if args.get('output_dir', None) is not None and not os.path.exists(args['output_dir']):
                    error = legends['error_output_dir_missing']              
                elif args.get('ebooks_dir', None) is not None:
                    args['ebook_mode'] = 'directory'
                    args['ebooks_dir'] = os.path.abspath(args['ebooks_dir'])
                    if not os.path.exists(args['ebooks_dir']):
                        error = legends['error_ebooks_dir_missing'].format(dir=args['ebooks_dir'])                 
                    else:
                        # --- voice_map: load the optional per-file override map ---
                        voice_map:dict = {}
                        if args.get('voice_map'):
                            voice_map_path = os.path.abspath(args['voice_map'])
                            if not os.path.exists(voice_map_path):
                                error = legends['error_voice_map_missing'].format(path=voice_map_path)
                            else:
                                try:
                                    with open(voice_map_path, 'r', encoding='utf-8') as f:
                                        raw = json.load(f)
                                    if not isinstance(raw, dict):
                                        error = legends['error_voice_map_format'].format()
                                    else:
                                        voice_map = {}
                                        for k, v in raw.items():
                                            normalized_key = os.path.abspath(k) if os.path.isabs(k) else k
                                            voice_map[normalized_key] = os.path.abspath(v) if v else None
                                except Exception as e:
                                    error = legends['error_voice_map_parse'].format(e=e)
                        if not error:
                            # Persist the map onto the session so resolve_voice() can read it.
                            c.context.sessions[args['id']]['voice_map'] = voice_map
                            default_voice = args.get('voice')
                            # Filter and sort upfront: ebook_list becomes the authoritative to-process set.
                            # sorted() gives reproducible ordering across Linux/macOS/Windows.
                            all_entries = sorted(os.listdir(args['ebooks_dir']), key=c.natural_sort_key)
                            args['ebook_list'] = []
                            for name in all_entries:
                                ebook_dir_path = os.path.abspath(os.path.join(args['ebooks_dir'], name))
                                if not os.path.isfile(ebook_dir_path):
                                    continue
                                if not any(name.endswith(ext) for ext in ebook_formats):
                                    print(f'{name} skipped (unsupported format)')
                                    continue
                                args['ebook_list'].append(ebook_dir_path)
                            if not args['ebook_list']:
                                error = legends['error_no_ebooks_in_dir']
                            else:
                                ebook_list = copy.deepcopy(args['ebook_list'])
                                for file in ebook_list:
                                    c.context.sessions[args['id']]['status'] = c.status_tags['READY']
                                    c.reset_ebook_session(args['id'], force=True, filter_keys=False)
                                    args['ebook_src'] = file
                                    # Per-file voice resolution: abs-path override -> basename override -> default
                                    override = voice_map.get(file) or voice_map.get(os.path.basename(file))
                                    if override and not os.path.exists(override):
                                        print(f'--voice_map: override for {Path(file).name} ({override}) not found, falling back to --voice')
                                        override = None
                                    args['voice'] = override or default_voice
                                    progress_status, passed = c.convert_ebook(args)
                                    if passed:
                                        args['ebook_list'].remove(file)
                                    else:
                                        error = progress_status
                                        break
                elif args.get('ebook', None) is not None:
                    args['ebook_mode'] = 'single'
                    args['ebook_src'] = os.path.abspath(args['ebook'])
                    if not os.path.exists(args['ebook_src']):
                        error = legends['error_ebook_missing'].format(src=args['ebook_src'])
                    else:
                        progress_status, passed = c.convert_ebook(args)
                        c.context.sessions[args['id']]['status'] = c.status_tags['READY']
                        c.reset_ebook_session(args['id'], force=True, filter_keys=False)
                        if not passed:
                            error = progress_status
                elif args.get('text', None) is not None:
                    args['ebook_mode'] = 'text'
                    args['ebook_textarea'] = args['text'].strip()
                    if not args['ebook_textarea']:
                        error = legends['error_text_empty']
                    elif len(args['ebook_textarea']) > max_ebook_textarea_length:
                        error = legends['error_text_too_long'].format(max=max_ebook_textarea_length)
                    else:
                        progress_status, passed = c.convert_ebook(args)
                        c.context.sessions[args['id']]['status'] = c.status_tags['READY']
                        c.reset_ebook_session(args['id'], force=True, filter_keys=False)
                        if not passed:
                            error = progress_status
                else:
                    error = legends['error_headless_input']
        else:
            args['is_gui_process'] = True
            passed_arguments = sys.argv[1:]
            allowed_arguments = {'--share', '--script_mode'}
            passed_args_set = {arg for arg in passed_arguments if arg.startswith('--')}
            if passed_args_set.issubset(allowed_arguments):
                app = None
                try:
                    from lib.gradio import theme, header_css, themes_head, logo_head, build_interface
                    app = build_interface(args)
                    # checked at start too, but before the installs, the model loading and this page: another instance
                    # or another program (7860 is every gradio app's default) may hold the port by now
                    error = port_error(interface_port) or ''
                    if app is not None and not error:
                        gr_blocks_kwargs = {
                            "debug": bool(int(os.environ.get('GRADIO_DEBUG', '0'))),
                            "show_error": debug_mode,
                            "favicon_path": "./favicon.ico",
                            "server_name": interface_host,
                            "server_port": interface_port,
                            "share": args['share'],
                            "max_file_size": max_upload_size,
                            "theme": theme,
                            "css_paths": header_css,
                            "head": themes_head + logo_head,
                            "footer_links": ["settings"]
                        }
                        app.queue(default_concurrency_limit=interface_concurrency_limit)
                        # gradio sends the latest progress of a running event every 10ms (100ms on Windows) and the browser
                        # replays each one in order: a background tab (throttled or frozen by the browser) piled them up and
                        # kept showing an old step long after the server had moved on. Set after queue(), which builds the queue
                        app._queue.progress_update_sleep_when_free = interface_progress_interval
                        try:
                            app.launch(**gr_blocks_kwargs)
                        except ValueError as e:
                            # after its startup-events request went through (server up, queue started: is_running) gradio
                            # probes HEAD http://localhost:<port>/ once more with a 3s timeout and gives up on the first
                            # timeout: on Windows localhost tries ::1 first (~2s refused, the server listens on ipv4), then
                            # the first render of this big page. The app is served, only that probe failed: keep serving
                            if 'localhost' in str(e).lower() and not args['share'] and getattr(app, 'is_running', False) and is_port_in_use(interface_port):
                                print(f'[WARN] gradio localhost check failed ({e}) but the server answers on port {interface_port}, continuing.')
                                app.block_thread()
                            else:
                                raise
                except OSError as e:
                    # gradio could not bind (our server never started, so it is not the one answering): taken between
                    # the check and the bind, not a bug to report
                    error = port_error(interface_port) if app is not None and not getattr(app, 'is_running', False) else None
                    if not error:
                        error = legends['error_connection'].format(e=e)
                        c.exception_alert(None, error)
                except socket.error as e:
                    error = legends['error_socket'].format(e=e)
                    c.exception_alert(None, error)
                except KeyboardInterrupt:
                    error = legends['msg_server_interrupted']
                    c.exception_alert(None, error)
                except Exception as e:
                    error = legends['error_unexpected'].format(e=e)
                    c.exception_alert(None, error)
            else:
                error = legends['error_gui_options']
        if error:
            print(c.alert_text(error))
            sys.exit(1)

if __name__ == '__main__':
    init_multiprocessing()
    main()