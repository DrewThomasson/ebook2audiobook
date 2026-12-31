import os, sys, json, shutil, tarfile, zipfile, argparse, importlib.util, urllib.request, urllib.parse
from pathlib import Path
from typing import Callable
root_dir = str(Path(__file__).resolve().parents[1])
os.chdir(root_dir)
sys.path.insert(0, root_dir)
categories = ['common', 'xtts', 'bark', 'tortoise', 'vits', 'fairseq', 'glowtts', 'tacotron', 'yourtts', 'piper', 'zonos2', 'zonos3', 'audiocpp', 'audiocpp_server', 'gptsovits', 'f5tts', 'zipvoice', 'omnivoice', 'orpheus', 'sparktts', 'chattts', 'csm', 'kitten_tts', 'openvoice', 'melotts', 'phonon', 'stanza', 'pyannote', 'demucs', 'voice_isolator', 'interlude', 'argos', 'tessdata', 'jieba', 'voices']
parser = argparse.ArgumentParser(description='Download every model e2a uses into one folder laid out exactly like ./models (i.e. a USB key for offline installs).')
parser.add_argument('models_dir', type=str, help='Target folder, i.e. /media/user/KEY/models or E:\\models')
parser.add_argument('--only', type=str, default='', help=f"Comma list of categories: {','.join(categories)}")
parser.add_argument('--skip', type=str, default='', help='Comma list of categories to leave out')
parser.add_argument('--languages', type=str, default='', help='Comma list of e2a ISO-639-3 codes (eng,fra,ita...): single-language models and fine-tunes for these only, multilingual models only for engines speaking one of them')
parser.add_argument('--audiocpp_packages', type=str, default='auto', help='audiocpp_server category: auto (the packages this machine runs, GPU and CPU), all (every platform, for a key used elsewhere), or a comma list of audiocpp_packages keys from lib/conf_models.py')
parser.add_argument('--refresh', action='store_true', help='Run every job again, even those already marked done (files already there are still not downloaded twice)')
parser.add_argument('--dry_run', action='store_true', help='List every download job with its state (done, interrupted, todo) and exit')
args = parser.parse_args()
import lib.conf as conf
target_dir = os.path.abspath(os.path.expanduser(args.models_dir))
os.makedirs(target_dir, exist_ok=True)
for key, value in list(os.environ.items()):
    if value == conf.models_dir or value.startswith(conf.models_dir + '/') or value.startswith(conf.models_dir + os.sep):
        os.environ[key] = target_dir + value[len(conf.models_dir):]
models_dir = target_dir
tts_dir = os.path.join(models_dir, 'tts')
os.makedirs(tts_dir, exist_ok=True)
# e2a's shared token for gated repos only (run_job()), the user's own HF_TOKEN kept as is
conf.hf_token_setup()
from lib.conf_models import TTS_ENGINES, TTS_VOICE_CONVERSION, default_vc_model_cpu, default_engine_settings, default_voice_detection_model, default_voice_isolator_model, audiocpp_engines, audiocpp_packages, audiocpp_soxr, audiocpp_repo, audiocpp_asr
from lib.conf_lang import language_mapping, year_to_decades_languages
from lib.conf_interlude import interlude_classifier_repo, interlude_magenta_model
languages = {lang.strip().lower() for lang in args.languages.split(',') if lang.strip()}
skip = {c for c in args.skip.split(',') if c}
only = [c for c in args.only.split(',') if c] or categories
unknown = [c for c in only + list(skip) if c not in categories]
if unknown:
    parser.error(f"unknown categories: {', '.join(unknown)}")
selected = [c for c in only if c not in skip]
jobs:list = []
labels:set = set()
# every finished job is recorded in models/.e2a_downloads.json: a rerun skips it without touching the network. A job still
# marked started was cut (ctrl-c, crash, unplugged key) or failed: its partial folders (the clean list) are removed first
ledger_file = os.path.join(models_dir, '.e2a_downloads.json')
try:
    with open(ledger_file, 'r', encoding='utf-8') as f:
        ledger = json.load(f)
except (OSError, ValueError):
    ledger = {}
interrupted = {label for label, state in ledger.items() if state == 'started'}

def mark(label:str, state:str)->None:
    ledger[label] = state
    with open(f'{ledger_file}.tmp', 'w', encoding='utf-8') as f:
        json.dump(ledger, f, indent=1, sort_keys=True)
    os.replace(f'{ledger_file}.tmp', ledger_file)

def add(category:str, label:str, fn:Callable[[], None], clean:tuple=())->None:
    if category in selected and label not in labels:
        labels.add(label)
        jobs.append((category, label, fn, clean))

def run_job(fn:Callable[[], None])->None:
    # anonymous, or the user's own HF_TOKEN, first: public models never count against the egress quota of e2a's shared
    # account. A job a gated repo refused runs again with e2a's shared token as HF_TOKEN, whatever library made the
    # request (jobs run one at a time), the user's own HF_TOKEN back right after
    try:
        fn()
    except Exception as e:
        token = os.environ.get('E2A_HF_TOKEN')
        if not token or not conf.hf_refused(e):
            raise
        user_token = os.environ.get('HF_TOKEN')
        os.environ['HF_TOKEN'] = token
        try:
            fn()
        finally:
            if user_token is None:
                os.environ.pop('HF_TOKEN', None)
            else:
                os.environ['HF_TOKEN'] = user_token

def wanted(lang:str)->bool:
    return not languages or lang in languages

def engine_wanted(engine:str)->bool:
    return not languages or bool(languages & set(default_engine_settings[engine]['languages']))

def engine_isos(engine:str)->set|None:
    if not languages:
        return None
    engine_langs = default_engine_settings[engine]['languages']
    return {engine_langs[lang] for lang in languages if lang in engine_langs} | languages

def load_presets(name:str)->dict:
    spec = importlib.util.spec_from_file_location(f'e2a_presets_{name}', os.path.join(root_dir, 'lib', 'classes', 'tts_engines', 'presets', f'{name}_presets.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.models

def hf_file(repo:str, filename:str, local_dir:str|None=None, revision:str|None=None)->None:
    from huggingface_hub import hf_hub_download
    if local_dir:
        hf_hub_download(repo_id=repo, filename=filename, revision=revision, cache_dir=tts_dir, local_dir=local_dir)
    else:
        hf_hub_download(repo_id=repo, filename=filename, revision=revision, cache_dir=tts_dir)

def hf_folder(repo:str, local_dir:str, patterns:list|None=None, marker:bool=False)->None:
    from huggingface_hub import snapshot_download
    marker_file = os.path.join(local_dir, '.e2a_complete')
    if marker and os.path.exists(marker_file):
        return
    snapshot_download(repo, local_dir=local_dir, allow_patterns=patterns)
    if marker:
        open(marker_file, 'w').close()

def kitten_tts_kitten2(repo:str, local_dir:str, weights:str, decoder:str)->None:
    # what the kitten_tts worker downloads for kitten-tts-2, under the same marker: kittenml's own selection
    # (get_model._kitten2_files: the config's weight packing, lm tokenizer files, voices, speaker model, decoder)
    import posixpath
    from huggingface_hub import hf_hub_download, snapshot_download
    marker_file = os.path.join(local_dir, f'.e2a_complete-{weights}-{decoder}')
    if os.path.exists(marker_file):
        return
    with open(hf_hub_download(repo, 'config.json', local_dir=local_dir), 'r', encoding='utf-8') as f:
        config = json.load(f)
    lm_dir = config.get('lm_dir', 'lm')
    patterns = {'config.json'}
    packed = {'packed': config.get('lm_packed'), 'emb4': config.get('lm_emb4')}.get(weights or config.get('default_weights', 'packed'))
    patterns |= {packed, posixpath.join(lm_dir, '*.json'), posixpath.join(lm_dir, '*.txt')} if packed else {posixpath.join(lm_dir, '*')}
    for key, default in (('voices', 'voices/voices.json'), ('speaker_embedding', 'speaker/model.safetensors')):
        patterns.add(posixpath.join(posixpath.dirname(config.get(key, default)), '*'))
    if decoder in config.get('decoders', {}):
        patterns.add(config['decoders'][decoder])
    snapshot_download(repo, local_dir=local_dir, allow_patterns=sorted(patterns))
    open(marker_file, 'w').close()

def kitten_tts_tiny(repo:str, local_dir:str, language:str, weights:str)->None:
    # what the kitten_tts worker downloads for one mini / nano / pico language, under the same markers: its ONNX graph
    # (cpu) and its fp32 safetensors (cuda), the vocab, its voices, the english G2P for english
    from huggingface_hub import hf_hub_download, snapshot_download
    with open(hf_hub_download(repo, 'config.json', local_dir=local_dir), 'r', encoding='utf-8') as f:
        config = json.load(f)
    entry = config['languages'][language]
    g2p_dir = config.get('g2p_dir', 'g2p')
    for model_file in ((entry.get('model_files') or {'int8': entry['model_file']})[weights], entry['weights_file']):
        marker_file = os.path.join(local_dir, f'.e2a_complete-{language}-{os.path.basename(model_file)}')
        if not os.path.exists(marker_file):
            snapshot_download(repo, local_dir=local_dir, allow_patterns=['config.json', config.get('vocab', 'vocab.json'), model_file, entry['voices']] + ([f'{g2p_dir}/*', f'{g2p_dir}/**'] if language == 'en' else []))
            open(marker_file, 'w').close()

def hf_cache_repo(repo:str)->None:
    from huggingface_hub import snapshot_download
    snapshot_download(repo, cache_dir=tts_dir, allow_patterns=['*.json', '*.model', '*.txt', 'model.safetensors', 'model-*-of-*.safetensors'], ignore_patterns=['*/*'])

def url_file(url:str, dest:str)->None:
    if os.path.exists(dest):
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    part = f'{dest}.part'
    urllib.request.urlretrieve(url, part)
    os.replace(part, dest)

def audiocpp_package(name:str)->None:
    # one audiocpp_server package (the native server of the audio.cpp engines and of the voice conversion), kept as
    # downloaded in tts/audiocpp/packages/<package>/: e2a unpacks it from there on first use (VoiceConversion.install), so
    # an offline machine never needs the network for it
    # a package taking libsoxr from e2a (Windows x64) keeps its archive there too (VoiceConversion.install_soxr)
    urls = audiocpp_packages[name]['urls'] + ([audiocpp_soxr['url']] if audiocpp_packages[name].get('soxr') else [])
    for url in urls:
        url_file(url, os.path.join(tts_dir, 'audiocpp', 'packages', name, os.path.basename(url)))

def coqui_model(name:str)->None:
    from TTS.utils.manage import ModelManager
    manager = ModelManager(progress_bar=True)
    # coqui treats any existing model folder as downloaded, even a half-written one: a cut job is wiped first (models
    # fetched from a Hugging Face repo_id live in the HF cache, which resumes by itself)
    model_item, full_name, _ = manager._set_model_item(name)
    vocoder = model_item.get('default_vocoder')
    if name in interrupted:
        for item, item_name in [(model_item, full_name)] + ([manager._set_model_item(vocoder)[:2]] if vocoder else []):
            if 'repo_id' not in item:
                shutil.rmtree(manager.output_prefix / item_name, ignore_errors=True)
    manager.download_model(name)
    if vocoder:
        manager.download_model(vocoder)

def wavlm()->None:
    # kNN-VC's WavLM-Large, where coqui's get_wavlm() looks for it (workers/knnvc_worker.py fetches it the same way): a .pt
    # file up to coqui-tts 0.28 (python 3.10), the Hugging Face cache from 0.29 on, filled by get_wavlm() itself
    try:
        from TTS.vc.layers.freevc.wavlm import model_uri
    except ImportError:
        from TTS.vc.layers.wavlm import get_wavlm
        get_wavlm()
        return
    from trainer.io import get_user_data_dir
    url_file(model_uri, os.path.join(get_user_data_dir('tts'), 'wavlm', 'WavLM-Large.pt'))

def bark_extras(bark_repo:str)->None:
    from transformers import BertTokenizer, EncodecModel, AutoProcessor, HubertModel
    from TTS.utils.manage import ModelManager
    from TTS.tts.layers.bark.hubert.hubert_manager import HubertManager
    BertTokenizer.from_pretrained('bert-base-multilingual-cased', cache_dir=tts_dir)
    EncodecModel.from_pretrained('facebook/encodec_24khz', cache_dir=tts_dir)
    AutoProcessor.from_pretrained('facebook/encodec_24khz', cache_dir=tts_dir)
    HubertModel.from_pretrained('facebook/hubert-base-ls960', cache_dir=tts_dir)
    bark_dir = os.path.join(str(ModelManager().output_prefix), bark_repo.replace('/', '--'))
    HubertManager.make_sure_tokenizer_installed(model_path=os.path.join(bark_dir, 'tokenizer.pth'))

def piper_voice(name:str)->None:
    from piper.download_voices import download_voice
    voice_dir = Path(tts_dir) / 'piper' / name
    voice_dir.mkdir(parents=True, exist_ok=True)
    download_voice(name, voice_dir)

def piper_g2pw(dest:str)->None:
    # what piper's chinese voice reads the characters with, where TTSUtils._load_piper_g2pw() looks for it: the g2pW model
    # ('version' is the last file of its archive) and the tokenizer its config names
    from transformers import BertTokenizer
    BertTokenizer.from_pretrained('bert-base-chinese', cache_dir=tts_dir)
    if os.path.exists(os.path.join(dest, 'version')):
        return
    archive = f'{dest}.tar.gz'
    url_file('https://huggingface.co/datasets/rhasspy/piper-checkpoints/resolve/main/zh/zh_CN/_resources/g2pw.tar.gz', archive)
    with tarfile.open(archive) as tar_ref:
        tar_ref.extractall(dest, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
    os.remove(archive)

def tashkeel(url:str, dest:str)->None:
    if all(os.path.exists(os.path.join(dest, item)) for item in ('encoder.onnx', 'decoder.onnx')):
        return
    os.makedirs(dest, exist_ok=True)
    archive = os.path.join(dest, 'model.zip')
    urllib.request.urlretrieve(url, archive)
    with zipfile.ZipFile(archive) as zip_ref:
        zip_ref.extractall(dest)
    os.remove(archive)

def g2pw(dest:str)->None:
    if os.path.isdir(dest):
        return
    parent = os.path.dirname(dest)
    os.makedirs(parent, exist_ok=True)
    archive = os.path.join(parent, 'G2PWModel_1.1.zip')
    urllib.request.urlretrieve('https://www.modelscope.cn/models/kamiorinn/g2pw/resolve/master/G2PWModel_1.1.zip', archive)
    with zipfile.ZipFile(archive) as zip_ref:
        zip_ref.extractall(parent)
    os.remove(archive)
    os.rename(os.path.join(parent, 'G2PWModel_1.1'), dest)

def nltk_data(dest:str)->None:
    import nltk
    for package in ('averaged_perceptron_tagger_eng', 'averaged_perceptron_tagger', 'cmudict'):
        if not nltk.download(package, download_dir=dest, quiet=True):
            raise RuntimeError(f'nltk {package} failed')

def stanza_lang(iso1:str)->None:
    import stanza
    from stanza.pipeline.core import DownloadMethod
    from stanza.resources.common import download_resources_json, load_resources_json
    stanza_dir = os.environ['STANZA_RESOURCES_DIR']
    download_resources_json(stanza_dir)
    resources = load_resources_json(stanza_dir)
    processors = 'tokenize,mwt,ner' if 'mwt' in resources.get(iso1, {}) else 'tokenize,ner'
    stanza.Pipeline(iso1, processors=processors, use_gpu=False, download_method=DownloadMethod.REUSE_RESOURCES, dir=stanza_dir)

def pyannote_model()->None:
    from pyannote.audio import Model
    Model.from_pretrained(default_voice_detection_model, cache_dir=tts_dir)

def demucs_model()->None:
    from demucs.pretrained import get_model
    get_model(name='htdemucs')

def argos_packages()->None:
    import argostranslate.package, argostranslate.settings, argostranslate.translate
    from iso639 import Lang
    argostranslate.settings.local_package_index = argostranslate.settings.package_data_dir.parent / 'index.json'
    iso1s = set()
    for lang in languages:
        try:
            if Lang(lang).pt1:
                iso1s.add(Lang(lang).pt1)
        except Exception:
            pass
    argostranslate.package.update_package_index()
    installed = {(pkg.from_code, pkg.to_code) for pkg in argostranslate.package.get_installed_packages()}
    errors = []
    for pkg in argostranslate.package.get_available_packages():
        codes = {pkg.from_code, pkg.to_code}
        pair = f'argos {pkg.from_code}->{pkg.to_code}'
        # installed and never cut here (or installed by e2a itself): kept. argos unzips straight into its packages
        # folder, so a pair cut mid-install shows as installed: its folder is removed and the pair installed again
        if ledger.get(pair) == 'done' or ((pkg.from_code, pkg.to_code) in installed and pair not in ledger) or (iso1s and not ((codes & iso1s) and codes <= (iso1s | {'en'}))):
            continue
        print(f'    {pair}', flush=True)
        try:
            download_path = pkg.download()
            with zipfile.ZipFile(download_path) as zip_ref:
                package_dir = argostranslate.settings.package_data_dir / zip_ref.namelist()[0].split('/')[0]
            shutil.rmtree(package_dir, ignore_errors=True)
            mark(pair, 'started')
            argostranslate.package.install_from_path(download_path)
            mark(pair, 'done')
            os.remove(download_path)
        except Exception as e:
            errors.append(f'{pkg.from_code}->{pkg.to_code}: {e}')
    if errors:
        raise RuntimeError('; '.join(errors))

def tessdata()->None:
    tess_dir = os.environ['TESSDATA_PREFIX']
    with urllib.request.urlopen('https://api.github.com/repos/tesseract-ocr/tessdata_best/contents/', timeout=60) as r:
        names = [item['name'] for item in json.load(r) if item['name'].endswith('.traineddata')]
    # as ocr2xhtml() reads them: the chinese models are chi_sim and chi_tra whatever the language, and the cover of a book
    # in another script than latin is read with the english model too
    scripts = {language_mapping.get(lang, {}).get('script') for lang in languages}
    wanted = languages | {'osd'} | ({'chi'} if 'chinese' in scripts else set()) | ({'eng'} if scripts - {'latin'} else set())
    for name in names:
        if languages and name.split('.')[0].split('_')[0] not in wanted:
            continue
        url_file(f'https://github.com/tesseract-ocr/tessdata_best/raw/main/{name}', os.path.join(tess_dir, name))

def voices(dest_root:str)->None:
    from huggingface_hub import hf_hub_download, get_hf_file_metadata, hf_hub_url
    parts = Path(urllib.parse.unquote(urllib.parse.urlparse(conf.voices_url).path)).parts
    repo_id = f"{parts[parts.index('datasets') + 1]}/{parts[parts.index('datasets') + 2]}"
    filename = '/'.join(parts[parts.index('resolve') + 2:])
    voices_dir = os.path.join(dest_root, 'voices')
    version_file = os.path.join(voices_dir, '.version.json')
    remote_etag = get_hf_file_metadata(hf_hub_url(repo_id, filename, repo_type='dataset')).etag
    # .version.json is e2a's own check_voices() record (etag), plus the languages kept here (absent = all of them):
    # same zip and every language asked for already there = nothing to do
    if os.path.exists(version_file):
        with open(version_file, 'r') as f:
            version = json.load(f)
        if version.get('etag') == remote_etag and (version.get('e2a_languages') is None or (languages and languages <= set(version['e2a_languages']))):
            return
    zip_path = hf_hub_download(repo_id=repo_id, filename=filename, repo_type='dataset', local_dir=dest_root)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(dest_root)
    os.remove(zip_path)
    if languages:
        for item in os.listdir(voices_dir):
            if os.path.isdir(os.path.join(voices_dir, item)) and not item.startswith('__') and item != 'eng' and item not in languages:
                shutil.rmtree(os.path.join(voices_dir, item))
    with open(version_file, 'w') as f:
        json.dump({'etag': remote_etag, 'e2a_languages': sorted(languages | {'eng'}) if languages else None}, f)

def jieba_cache()->None:
    import jieba
    jieba.dt.cache_file = os.path.join(models_dir, 'jieba.cache')
    jieba.initialize()

xtts_repo = default_engine_settings[TTS_ENGINES['XTTS']]['repo']
add('common', f'{xtts_repo}/speakers_xtts.pth', lambda: hf_file(xtts_repo, 'speakers_xtts.pth'))
acpp_dir = os.path.join(tts_dir, 'audiocpp', audiocpp_repo.replace('/', '--'))
# the voice conversions (TTS_VOICE_CONVERSION) of every built-in voice engine (coqui ones, piper, orpheus and audio.cpp's):
# the ones with their own files here (seed_vc, the default, soulx_singer_svc in its own repo); those taking an engine's
# preset are with the audio.cpp ones
for vc_cfg in TTS_VOICE_CONVERSION.values():
    vc_repo = vc_cfg.get('repo', audiocpp_repo)
    for file in vc_cfg.get('files', []):
        add('common', f'{vc_repo}/{file}', lambda repo=vc_repo, file=file: hf_file(repo, file, os.path.join(tts_dir, 'audiocpp', repo.replace('/', '--'))))
# kNN-VC, the voice conversion of a CPU device (default_vc_model_cpu): coqui's knnvc with its prematched HiFi-GAN, and WavLM-Large
add('common', default_vc_model_cpu, lambda: coqui_model(default_vc_model_cpu))
# (not labelled WavLM-Large.pt anymore: a folder where that job is done has the coqui-tts 0.28 file only)
add('common', 'WavLM-Large', wavlm)
for name, cfg in load_presets('xtts').items():
    if not engine_wanted(TTS_ENGINES['XTTS']) or (name != 'internal' and languages and cfg['lang'] not in languages):
        continue
    sub = '' if name == 'internal' else cfg['sub']
    for file in cfg['files'][:3]:
        add('xtts', f"{cfg['repo']}/{sub}{file}", lambda repo=cfg['repo'], filename=f'{sub}{file}': hf_file(repo, filename))
bark_repo = load_presets('bark')['internal']['repo']
if engine_wanted(TTS_ENGINES['BARK']):
    add('bark', bark_repo, lambda: coqui_model(bark_repo))
    add('bark', 'bark bert / encodec / hubert / tokenizer.pth', lambda: bark_extras(bark_repo))
for engine in ('tortoise', 'vits', 'glowtts', 'tacotron'):
    cfg = load_presets(engine)['internal']
    isos = engine_isos(TTS_ENGINES[engine.upper()])
    for sub, iso_list in cfg['sub'].items():
        for iso in iso_list:
            if isos is None or iso in isos:
                name = cfg['repo'].replace('[lang_iso1]', iso).replace('[xxx]', sub)
                add(engine, name, lambda name=name: coqui_model(name))
yourtts_repo = load_presets('yourtts')['internal']['repo']
if engine_wanted(TTS_ENGINES['YOURTTS']):
    add('yourtts', yourtts_repo, lambda: coqui_model(yourtts_repo))
fairseq_repo = load_presets('fairseq')['internal']['repo']
for lang in default_engine_settings[TTS_ENGINES['FAIRSEQ']]['languages']:
    if wanted(lang):
        name = fairseq_repo.replace('[lang]', lang)
        add('fairseq', name, lambda name=name: coqui_model(name))
piper_isos = engine_isos(TTS_ENGINES['PIPER'])
piper_names = [n for locale, names in load_presets('piper')['internal']['sub'].items() if piper_isos is None or locale in piper_isos for n in names]
for n in dict.fromkeys(piper_names):
    if not any(o != n and urllib.parse.unquote(o) == n for o in piper_names):
        add('piper', f'piper {n}', lambda n=n: piper_voice(n), (os.path.join(tts_dir, 'piper', n),))
if any(n.startswith('zh_') for n in piper_names):
    piper_g2pw_dir = os.path.join(tts_dir, 'piper', 'g2pW')
    add('piper', 'piper g2pW', lambda: piper_g2pw(piper_g2pw_dir), (piper_g2pw_dir,))
if engine_wanted(TTS_ENGINES['ZONOS2']):
    zonos2_repo = default_engine_settings[TTS_ENGINES['ZONOS2']]['repo']
    for file in dict.fromkeys(f for cfg in load_presets('zonos2').values() for f in cfg['files']):
        add('zonos2', f'{zonos2_repo}/{file}', lambda file=file: hf_file(zonos2_repo, file))
if engine_wanted(TTS_ENGINES['ZONOS3']):
    # at the revision the engine pins (zonos3-server refuses GGUFs of another schema)
    zonos3_repo = default_engine_settings[TTS_ENGINES['ZONOS3']]['repo']
    zonos3_revision = default_engine_settings[TTS_ENGINES['ZONOS3']]['revision']
    for file in dict.fromkeys(f for cfg in load_presets('zonos3').values() for f in cfg['files']):
        add('zonos3', f'{zonos3_repo}/{file}', lambda file=file: hf_file(zonos3_repo, file, revision=zonos3_revision))
audiocpp_presets = load_presets('audiocpp')
for engine in audiocpp_engines:
    if not engine_wanted(engine):
        continue
    for name, cfg in audiocpp_presets[engine].items():
        if languages and cfg.get('languages') and not (languages & set(cfg['languages'])):
            continue
        files = list(cfg['files']) + [f for lang, lang_files in cfg.get('files_by_language', {}).items() if wanted(lang) for f in lang_files]
        local_dir = os.path.join(tts_dir, 'audiocpp', cfg['repo'].replace('/', '--'))
        for file in files:
            add('audiocpp', f"{cfg['repo']}/{file}", lambda repo=cfg['repo'], file=file, local_dir=local_dir, revision=cfg.get('revision'): hf_file(repo, file, local_dir, revision))
    # the files a session option names by their folder or path (gigaedge_tts: its CC BY-SA dictionaries, miotts: its
    # MioCodec decoder), where AudioCpp looks for them
    for data in default_engine_settings[engine]['audiocpp']['session_files'].values():
        local_dir = os.path.join(tts_dir, 'audiocpp', data['repo'].replace('/', '--'))
        for file in data['files']:
            add('audiocpp', f"{data['repo']}/{file}", lambda repo=data['repo'], file=file, local_dir=local_dir, revision=data.get('revision'): hf_file(repo, file, local_dir, revision))
for file in audiocpp_asr['files']:
    add('audiocpp', f'{audiocpp_repo}/{file}', lambda file=file: hf_file(audiocpp_repo, file, acpp_dir))
# the voice conversions taking an engine's internal preset (chatterbox_vc, qwen3_tts), even when that engine itself is not
# wanted; one that speaks the text (task "tts") only for its languages
for vc_cfg in TTS_VOICE_CONVERSION.values():
    if not vc_cfg.get('engine') or (vc_cfg['task'] == 'tts' and not engine_wanted(vc_cfg['engine'])):
        continue
    cfg = audiocpp_presets[vc_cfg['engine']]['internal']
    local_dir = os.path.join(tts_dir, 'audiocpp', cfg['repo'].replace('/', '--'))
    for file in cfg['files']:
        add('audiocpp', f"{cfg['repo']}/{file}", lambda repo=cfg['repo'], file=file, local_dir=local_dir: hf_file(repo, file, local_dir))
if 'audiocpp_server' in selected:
    if args.audiocpp_packages == 'all':
        acpp_packages = [name for name, package in audiocpp_packages.items() if package.get('enabled', True)]
    elif args.audiocpp_packages == 'auto':
        # the packages e2a would try here (VoiceConversion.packages: the one place for that choice), for a CPU, a CUDA and
        # a Vulkan/Metal device; loaded from its file so the TTS engines are not imported
        vc_spec = importlib.util.spec_from_file_location('e2a_voice_conversion', os.path.join(root_dir, 'lib', 'classes', 'tts_engines', 'common', 'voice_conversion.py'))
        vc_module = importlib.util.module_from_spec(vc_spec)
        vc_spec.loader.exec_module(vc_module)
        # every package version an engine asks for (min_version): the newest families may need another package
        from lib.conf_models import audiocpp_families
        min_versions = sorted({cfg['min_version'] for cfg in audiocpp_families.values()} | {version for cfg in audiocpp_families.values() for version in cfg['min_version_by_language'].values()} | {cfg.get('min_version', '0.0') for cfg in TTS_VOICE_CONVERSION.values()} | {default_voice_isolator_model['min_version'], interlude_magenta_model['min_version']}, key=vc_module.VoiceConversion.version)
        acpp_packages = []
        for device in (conf.devices['CPU']['proc'], conf.devices['CUDA']['proc'], conf.devices['VULKAN']['proc']):
            for min_version in min_versions:
                try:
                    acpp_packages += vc_module.VoiceConversion.packages(device, 'audiocpp', min_version=min_version)[0]
                except ValueError as e:
                    print(f'audiocpp_server ({device}, audio.cpp {min_version}+): {e}', flush=True)
        acpp_packages = list(dict.fromkeys(acpp_packages))
    else:
        acpp_packages = [name.strip() for name in args.audiocpp_packages.split(',') if name.strip()]
        unknown_packages = [name for name in acpp_packages if name not in audiocpp_packages]
        if unknown_packages:
            parser.error(f"unknown audiocpp packages: {', '.join(unknown_packages)} (known: {', '.join(audiocpp_packages)})")
    for name in acpp_packages:
        add('audiocpp_server', f'audiocpp_server {name}', lambda name=name: audiocpp_package(name), (os.path.join(tts_dir, 'audiocpp', 'packages', name),))
gsv = default_engine_settings[TTS_ENGINES['GPTSOVITS']]
if engine_wanted(TTS_ENGINES['GPTSOVITS']):
    gsv_dir = os.path.join(tts_dir, TTS_ENGINES['GPTSOVITS'])
    gsv_weights = list(dict.fromkeys(gsv['weights'] + [w for cfg in load_presets('gptsovits').values() for w in cfg['weights']]))
    gsv_asr_repo = {'large-v3-turbo': 'mobiuslabsgmbh/faster-whisper-large-v3-turbo'}.get(gsv['asr_model'], gsv['asr_model'])
    add('gptsovits', f"{gsv['repo']} pretrained_models", lambda: hf_folder(gsv['repo'], os.path.join(gsv_dir, 'pretrained_models'), gsv_weights))
    add('gptsovits', 'fast_langdetect lid.176.bin', lambda: url_file('https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin', os.path.join(gsv_dir, 'pretrained_models', 'fast_langdetect', 'lid.176.bin')))
    add('gptsovits', 'G2PWModel', lambda: g2pw(os.path.join(gsv_dir, 'G2PWModel')), (os.path.join(gsv_dir, 'G2PWModel_1.1'),))
    add('gptsovits', 'gptsovits nltk_data', lambda: nltk_data(os.path.join(gsv_dir, 'nltk_data')))
    add('gptsovits', f"faster-whisper-{gsv['asr_model']}", lambda: hf_folder(gsv_asr_repo, os.path.join(tts_dir, f"faster-whisper-{gsv['asr_model']}"), ['config.json', 'preprocessor_config.json', 'model.bin', 'tokenizer.json', 'vocabulary.*']))
f5 = default_engine_settings[TTS_ENGINES['F5TTS']]
f5_checkpoints = [ckpt for cfg in load_presets('f5tts').values() for lang, ckpt in cfg['checkpoints'].items() if wanted(lang)]
for ckpt in f5_checkpoints:
    add('f5tts', f"{ckpt['repo']}/{ckpt['ckpt']}", lambda ckpt=ckpt: hf_folder(ckpt['repo'], os.path.join(tts_dir, 'f5tts', ckpt['repo'].replace('/', '--')), [ckpt['ckpt'], ckpt['vocab']]))
if f5_checkpoints:
    add('f5tts', f5['vocoder'], lambda: hf_folder(f5['vocoder'], os.path.join(tts_dir, 'f5tts', f5['vocoder'].replace('/', '--')), ['config.yaml', 'pytorch_model.bin']))
    add('f5tts', f"whisper {f5['asr_model']}", lambda: hf_folder(f5['asr_model'], os.path.join(tts_dir, f5['asr_model'].replace('/', '--')), None, True))
if any(ckpt.get('tashkeel') for ckpt in f5_checkpoints):
    add('f5tts', 'catt tashkeel', lambda: tashkeel(f5['tashkeel']['url'], os.path.join(tts_dir, 'f5tts', f5['tashkeel']['dir'])), (os.path.join(tts_dir, 'f5tts', f5['tashkeel']['dir']),))
zv = default_engine_settings[TTS_ENGINES['ZIPVOICE']]
zv_presets = [cfg for cfg in load_presets('zipvoice').values() if any(wanted(lang) for lang in cfg['checkpoints'])]
# the worker's own files: the checkpoint (or its ONNX pair) with model.json / tokens.txt, those from assets_repo when the
# checkpoint ships without them; a .pt is converted to safetensors by the worker at its first start. A gated checkpoint's
# fallback too, so the key works whether the gated repo was accepted by HF_TOKEN's account, e2a's shared one, or neither
zv_wanted = [ckpt for cfg in zv_presets for lang, ckpt in cfg['checkpoints'].items() if wanted(lang)]
for ckpt in {json.dumps(ckpt, sort_keys=True): ckpt for ckpt in zv_wanted + [c['fallback'] for c in zv_wanted if c.get('fallback')]}.values():
    zv_model_dir = os.path.join(tts_dir, 'zipvoice', ckpt['repo'].replace('/', '--'))
    zv_assets_repo = ckpt.get('assets_repo') or ckpt['repo']
    zv_files = (list(ckpt['onnx'].values()) if ckpt.get('onnx') else [ckpt['ckpt']]) + ([ckpt['config'], ckpt['tokens']] if zv_assets_repo == ckpt['repo'] else [])
    add('zipvoice', f"{ckpt['repo']}/{zv_files[0]}", lambda ckpt=ckpt, zv_model_dir=zv_model_dir, zv_files=zv_files: hf_folder(ckpt['repo'], zv_model_dir, zv_files))
    if zv_assets_repo != ckpt['repo']:
        add('zipvoice', f"{zv_assets_repo}/{ckpt['config']}", lambda ckpt=ckpt, zv_assets_repo=zv_assets_repo: hf_folder(zv_assets_repo, os.path.join(tts_dir, 'zipvoice', zv_assets_repo.replace('/', '--')), [ckpt['config'], ckpt['tokens']]))
for zv_vocoder in dict.fromkeys(cfg['vocoder'] for cfg in zv_presets):
    zv_voc = zv['vocoders'][zv_vocoder]
    add('zipvoice', f"{zv_voc['repo']} vocoder", lambda zv_voc=zv_voc: hf_folder(zv_voc['repo'], os.path.join(tts_dir, 'zipvoice', zv_voc['repo'].replace('/', '--')), zv_voc['files']))
if zv_presets:
    add('zipvoice', f"whisper {zv['asr_model']}", lambda: hf_folder(zv['asr_model'], os.path.join(tts_dir, zv['asr_model'].replace('/', '--')), None, True))
omni = default_engine_settings[TTS_ENGINES['OMNIVOICE']]
if engine_wanted(TTS_ENGINES['OMNIVOICE']):
    add('omnivoice', omni['repo'], lambda: hf_folder(omni['repo'], os.path.join(tts_dir, 'omnivoice', omni['repo'].replace('/', '--'))))
    add('omnivoice', f"whisper {omni['asr_model']}", lambda: hf_folder(omni['asr_model'], os.path.join(tts_dir, omni['asr_model'].replace('/', '--')), None, True))
orp = default_engine_settings[TTS_ENGINES['ORPHEUS']]
orp_repos = list(dict.fromkeys(ckpt['repo'] for lang, ckpt in load_presets('orpheus')['internal']['checkpoints'].items() if wanted(lang)))
for repo in orp_repos:
    add('orpheus', repo, lambda repo=repo: hf_folder(repo, os.path.join(tts_dir, 'orpheus', repo.replace('/', '--')), ['*.json', '*.safetensors', 'tokenizer*'], True))
if orp_repos:
    add('orpheus', f"{orp['repo']} tokenizer", lambda: hf_folder(orp['repo'], os.path.join(tts_dir, 'orpheus', orp['repo'].replace('/', '--')), ['tokenizer.json', 'tokenizer_config.json', 'special_tokens_map.json']))
    add('orpheus', orp['snac'], lambda: hf_folder(orp['snac'], os.path.join(tts_dir, 'orpheus', orp['snac'].replace('/', '--')), ['config.json', 'pytorch_model.bin']))
spark = default_engine_settings[TTS_ENGINES['SPARKTTS']]
if engine_wanted(TTS_ENGINES['SPARKTTS']):
    # the worker's own patterns and marker: the model only, not the repo's figures
    add('sparktts', spark['repo'], lambda: hf_folder(spark['repo'], os.path.join(tts_dir, 'sparktts', spark['repo'].replace('/', '--')), ['config.yaml', 'BiCodec/*', 'LLM/*', 'wav2vec2-large-xlsr-53/*'], True))
    add('sparktts', f"whisper {spark['asr_model']}", lambda: hf_folder(spark['asr_model'], os.path.join(tts_dir, spark['asr_model'].replace('/', '--')), None, True))
chat = default_engine_settings[TTS_ENGINES['CHATTTS']]
if engine_wanted(TTS_ENGINES['CHATTTS']):
    # the worker's own patterns and marker (upstream's Chat.download_models patterns)
    add('chattts', chat['repo'], lambda: hf_folder(chat['repo'], os.path.join(tts_dir, 'chattts', chat['repo'].replace('/', '--')), ['*.yaml', '*.json', '*.safetensors'], True))
    add('chattts', f"whisper {chat['asr_model']}", lambda: hf_folder(chat['asr_model'], os.path.join(tts_dir, chat['asr_model'].replace('/', '--')), None, True))
csm = default_engine_settings[TTS_ENGINES['CSM']]
if engine_wanted(TTS_ENGINES['CSM']):
    # the worker's own patterns and markers: the transformers checkpoint only (sesame/csm-1b also carries ckpt.pt), the
    # watermark model's checkpoint folder
    add('csm', csm['repo'], lambda: hf_folder(csm['repo'], os.path.join(tts_dir, 'csm', csm['repo'].replace('/', '--')), ['*.json', '*.safetensors', '*.jinja'], True))
    if csm['watermark']:
        add('csm', csm['silentcipher']['repo'], lambda: hf_folder(csm['silentcipher']['repo'], os.path.join(tts_dir, 'csm', csm['silentcipher']['repo'].replace('/', '--')), [f"{csm['silentcipher']['ckpt']}/*"], True))
    add('csm', f"whisper {csm['asr_model']}", lambda: hf_folder(csm['asr_model'], os.path.join(tts_dir, csm['asr_model'].replace('/', '--')), None, True))
# kitten_tts: kitten-tts-2 (its s3gen vocoder weights, the reference Whisper) and each wanted mini / nano / pico language,
# in the folders and under the markers the worker uses. The labels of the jobs in tts/kitten_tts name that folder: a key
# filled when the engine was kittentts or kitten_tts2 has the plain repo labels marked done for files in those old folders
# (left as they are, no compat), which would skip every download tts/kitten_tts needs. Whisper never moved (tts/<repo>)
kt = default_engine_settings[TTS_ENGINES['KITTEN_TTS']]
kt_checkpoints = [(lang, ckpt) for cfg in load_presets('kitten_tts').values() for lang, ckpt in cfg['checkpoints'].items() if wanted(lang)]
if any(ckpt['family'] == 'kitten2' for lang, ckpt in kt_checkpoints):
    add('kitten_tts', f"kitten_tts {kt['repo']}", lambda: kitten_tts_kitten2(kt['repo'], os.path.join(tts_dir, 'kitten_tts', kt['repo'].replace('/', '--')), kt['weights'], kt['decoder']))
    add('kitten_tts', f"kitten_tts {kt['s3gen']['repo']}/{kt['s3gen']['file']}", lambda: hf_file(kt['s3gen']['repo'], kt['s3gen']['file'], os.path.join(tts_dir, 'kitten_tts', kt['s3gen']['repo'].replace('/', '--'))))
    add('kitten_tts', f"whisper {kt['asr_model']}", lambda: hf_folder(kt['asr_model'], os.path.join(tts_dir, kt['asr_model'].replace('/', '--')), None, True))
for repo, code in dict.fromkeys((ckpt['repo'], kt['languages'][lang]) for lang, ckpt in kt_checkpoints if ckpt['family'] == 'tiny'):
    add('kitten_tts', f'kitten_tts {repo} {code}', lambda repo=repo, code=code: kitten_tts_tiny(repo, os.path.join(tts_dir, 'kitten_tts', repo.replace('/', '--')), code, kt['tiny_weights']))
# openvoice and melotts read the same MeloTTS checkpoints and BERT repos, and nltk_data (gptsovits too), each from its own
# folder: those labels name the folder. A shared label kept the first job only (add()), melotts got none of them and
# openvoice no nltk_data, and one ledger entry stood for every folder
ov = default_engine_settings[TTS_ENGINES['OPENVOICE']]
ov_languages = [lang for lang in ov['languages'] if wanted(lang)]
ov_repos = list(dict.fromkeys(ckpt['repo'] for cfg in load_presets('openvoice').values() for lang, ckpt in cfg['checkpoints'].items() if wanted(lang)))
for repo in ov_repos:
    add('openvoice', f'openvoice {repo}', lambda repo=repo: hf_folder(repo, os.path.join(tts_dir, 'openvoice', repo.replace('/', '--')), ['config.json', 'checkpoint.pth'], True))
if ov_repos:
    from huggingface_hub import HfApi
    add('openvoice', ov['repo'], lambda: hf_folder(ov['repo'], os.path.join(tts_dir, 'openvoice', ov['repo'].replace('/', '--')), ['converter/*', 'base_speakers/ses/*'], True))
    add('openvoice', 'openvoice nltk_data', lambda: nltk_data(os.path.join(tts_dir, 'openvoice', 'nltk_data')))
    if ov['watermark']:
        add('openvoice', f"{ov['wavmark']['repo']}/{ov['wavmark']['file']}", lambda: hf_file(ov['wavmark']['repo'], ov['wavmark']['file'], os.path.join(tts_dir, 'openvoice', ov['wavmark']['repo'].replace('/', '--'))))
    # melo loads every frontend's tokenizer at import: all of them (their marker is the worker's "tokenizer complete"),
    # plus the BERT weights of the wanted languages as their own job (as the worker: safetensors when the repo has them)
    for melo_lang, repo in ov['berts'].items():
        bert_path = os.path.join(tts_dir, 'openvoice', repo.replace('/', '--'))
        add('openvoice', f'openvoice {repo} tokenizer', lambda repo=repo, bert_path=bert_path: hf_folder(repo, bert_path, ['*.json', '*.txt'], True))
        if melo_lang in (ov['languages'][lang] for lang in ov_languages):
            add('openvoice', f'openvoice {repo} weights', lambda repo=repo, bert_path=bert_path: hf_folder(repo, bert_path, ['model.safetensors'] if 'model.safetensors' in HfApi().list_repo_files(repo) else ['pytorch_model.bin']))
melo = default_engine_settings[TTS_ENGINES['MELOTTS']]
melo_languages = [lang for lang in melo['languages'] if wanted(lang)]
melo_repos = list(dict.fromkeys(ckpt['repo'] for cfg in load_presets('melotts').values() for lang, ckpt in cfg['checkpoints'].items() if wanted(lang)))
for repo in melo_repos:
    add('melotts', f'melotts {repo}', lambda repo=repo: hf_folder(repo, os.path.join(tts_dir, 'melotts', repo.replace('/', '--')), ['config.json', 'checkpoint.pth'], True))
if melo_repos:
    from huggingface_hub import HfApi
    add('melotts', 'melotts nltk_data', lambda: nltk_data(os.path.join(tts_dir, 'melotts', 'nltk_data')))
    # as for openvoice: every frontend's tokenizer, plus the BERT weights of the wanted languages as their own job
    for melo_lang, repo in melo['berts'].items():
        bert_path = os.path.join(tts_dir, 'melotts', repo.replace('/', '--'))
        add('melotts', f'melotts {repo} tokenizer', lambda repo=repo, bert_path=bert_path: hf_folder(repo, bert_path, ['*.json', '*.txt'], True))
        if melo_lang in (melo['languages'][lang] for lang in melo_languages):
            add('melotts', f'melotts {repo} weights', lambda repo=repo, bert_path=bert_path: hf_folder(repo, bert_path, ['model.safetensors'] if 'model.safetensors' in HfApi().list_repo_files(repo) else ['pytorch_model.bin']))
# phonon: the checkpoint folders and catalog voices the engine reads (same folders, same .e2a_complete marker)
ph = default_engine_settings[TTS_ENGINES['PHONON']]
for lang, ckpt in load_presets('phonon')['internal']['checkpoints'].items():
    if wanted(lang):
        add('phonon', ckpt['repo'], lambda repo=ckpt['repo']: hf_folder(repo, os.path.join(tts_dir, 'phonon', repo.replace('/', '--')), ph['checkpoint_files'], True))
        add('phonon', f"{ph['voices_repo']} {lang}", lambda ckpt=ckpt: hf_folder(ph['voices_repo'], os.path.join(tts_dir, 'phonon', ph['voices_repo'].replace('/', '--')), [f'voices/{voice[0]}.safetensors' for voice in ckpt['voices'].values()]))
if 'stanza' in selected:
    from iso639 import Lang
    for lang in year_to_decades_languages:
        if wanted(lang):
            add('stanza', f'stanza {lang}', lambda iso1=Lang(lang).pt1: stanza_lang(iso1))
add('pyannote', default_voice_detection_model, pyannote_model)
add('demucs', 'htdemucs', demucs_model)
# the other background removal of an uploaded voice (lib/conf.py default_voice_separation_engine), where VoiceExtractor reads it
vi = default_voice_isolator_model
add('voice_isolator', f"{vi['repo']}/{vi['file']}", lambda: hf_file(vi['repo'], vi['file'], os.path.join(tts_dir, 'audiocpp', vi['repo'].replace('/', '--')), vi['revision']))
for repo in [interlude_classifier_repo] + [f'facebook/musicgen-{stereo}{size}' for stereo in ('', 'stereo-') for size in ('small', 'medium')]:
    add('interlude', repo, lambda repo=repo: hf_cache_repo(repo))
# the other music model of the interludes, where InterludeGenerator reads it
magenta = interlude_magenta_model
add('interlude', f"{magenta['repo']}/{magenta['file']}", lambda: hf_file(magenta['repo'], magenta['file'], os.path.join(tts_dir, 'audiocpp', magenta['repo'].replace('/', '--')), magenta['revision']))
add('argos', f"argos-translate packages ({','.join(sorted(languages)) or 'all'})", argos_packages)
add('tessdata', f"tessdata_best ({','.join(sorted(languages)) or 'all'})", tessdata)
if 'jieba' in selected and wanted('zho'):
    add('jieba', 'jieba.cache', jieba_cache)
# voices always come along (only --skip voices leaves them out), beside the models folder
if 'voices' not in skip:
    voices_label = f"voices ({','.join(sorted(languages)) or 'all'})"
    labels.add(voices_label)
    jobs.append(('voices', voices_label, lambda: voices(os.path.dirname(models_dir)), ()))
pending = [job for job in jobs if args.refresh or ledger.get(job[1]) != 'done']
print(f'Target: {models_dir} ({shutil.disk_usage(models_dir).free / 1e9:.1f} GB free), {len(jobs)} jobs: {len(jobs) - len(pending)} already done, {len(pending)} to run', flush=True)
if args.dry_run:
    for category, label, _, _ in jobs:
        print(f"[{category}] [{'done' if ledger.get(label) == 'done' else 'interrupted' if label in interrupted else 'todo'}] {label}")
    sys.exit(0)
failed = []
for i, (category, label, fn, clean) in enumerate(pending, 1):
    print(f'[{i}/{len(pending)}] [{category}] {label}', flush=True)
    if label in interrupted:
        for path in clean:
            shutil.rmtree(path, ignore_errors=True)
    mark(label, 'started')
    try:
        run_job(fn)
        mark(label, 'done')
    except Exception as e:
        failed.append(f'[{category}] {label}: {e}')
        print(f'    FAILED: {e}', flush=True)
print(f'Done: {len(pending) - len(failed)} ok, {len(failed)} failed')
for line in failed:
    print(f'  {line}')
sys.exit(1 if failed else 0)
