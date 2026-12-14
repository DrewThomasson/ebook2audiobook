# Runs inside lib/classes/tts_engines/venvs/openvoice, never inside e2a's python_env:
# it must not import anything from e2a. Driven by SubprocessPipe(keep_alive=True).
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "samplerate": 44100, "device": "...", "speakers": [...], "custom": bool, "watermark": bool} once loaded
#             {"ready": false, "error": "..."} then exit 1 if loading failed
#   stdin  -> {"op": "tts", "text", "speaker", "voice", "file", "speed", "sdp_ratio", "noise_scale", "noise_scale_w", "tau"}
#   stdout <- {"ok": true, "file": "...", "samplerate": 44100, "samples": n, "cloned": bool}
#             {"ok": false, "error": "...", "oom": bool}
#   EOF on stdin -> exit 0 (that is how e2a unloads the model and frees its VRAM)
#
# OpenVoice V2 as upstream's demo_part3.ipynb runs it: MeloTTS speaks the text with one of its base speakers, then
# OpenVoice's ToneColorConverter moves that speaker's tone color (base_speakers/ses/<speaker>.pth) to the voice file's,
# and the result goes back to MeloTTS' samplerate, so every reply of a worker has the same one. The voice file's
# embedding is upstream's se_extractor.get_se() without its split by VAD (whisper_timestamped + silero through
# torch.hub) or whisper (faster-whisper): e2a's voice files are already cleaned and trimmed, so the clip is cut in pieces
# of about ref_split seconds, as split_audio_vad does, and extract_se averages their embeddings
import os, sys, stat, json, types, shutil, hashlib, argparse, platform, functools, importlib.util, importlib.machinery, faulthandler
from typing import Any, Callable

def mps_conv_on_cpu(torch:Any)->int:
    # torch's MPS convolution refuses any output dimension over 65536 on macOS < 15.1, for a transposed one its input
    # (aten/src/ATen/native/mps/operations/Convolution.mm): NotImplementedError "Output channels > 65536 not supported
    # at the MPS device", raised in the MPS kernel before any work, so PYTORCH_ENABLE_MPS_FALLBACK never sees it.
    # OpenVoice convolves over waveforms in both VITS decoders (HiFi-GAN): MeloTTS' ends at 44.1 kHz (every sentence
    # over 1.5 s), the ToneColorConverter's at 22.05 kHz (over 3 s).
    # A convolution MPS refuses runs on CPU and its result goes back to MPS; the others stay on MPS. torch.nn.functional
    # is patched, not the modules: nn.Conv1d, nn.ConvTranspose1d and torchaudio look it up at each call. Called before
    # upstream is imported, so a module binding a conv function at import binds this one. Idempotent. Returns the number
    # of functions wrapped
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

def nltk_data_private(nltk_data:str|None)->bool:
    # nltk >= 3.10 reads a data folder only when no other account can write to it: owner (or root) and no group or
    # world write bit, on the folder and everything in it. e2a's models/ is 775 (launcher, docker groups) and a umask
    # 002 makes new entries group writable: this worker creates them private from here on and the write bit is taken
    # off what is there. True when an entry had to be fixed: nltk asks for its packages to be fetched again
    os.umask(os.umask(0) | 0o022)
    fixed = False
    if os.name != 'posix' or not nltk_data or not os.path.isdir(nltk_data):
        return fixed
    for current, dirs, files in os.walk(nltk_data):
        for path in [current] + [os.path.join(current, name) for name in dirs + files]:
            try:
                st = os.lstat(path)
                if not stat.S_ISLNK(st.st_mode) and st.st_mode & (stat.S_IWGRP | stat.S_IWOTH):
                    os.chmod(path, stat.S_IMODE(st.st_mode) & ~(stat.S_IWGRP | stat.S_IWOTH))
                    fixed = True
            except OSError:
                pass
    return fixed

def main()->int:
    # the protocol owns a private copy of fd 1; fd 1 itself is pointed at stderr so
    # upstream's prints, tqdm and C extensions can never write into the reply stream.
    proto = os.fdopen(os.dup(1), 'w', encoding='utf-8', buffering=1)
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    # same for fd 0, the request stream: fd 0 itself reads nothing, so upstream code reading stdin (melo's japanese
    # frontend opens pdb on a reading it cannot parse) meets EOF instead of eating requests or waiting forever
    requests = os.fdopen(os.dup(0), 'rb')
    null_fd = os.open(os.devnull, os.O_RDONLY)
    os.dup2(null_fd, 0)
    os.close(null_fd)
    # a native crash (SIGSEGV...) prints the python stack to stderr, which e2a shows in its log
    faulthandler.enable()
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', default='')
    parser.add_argument('--model_dir', default='')
    parser.add_argument('--custom', default='')
    parser.add_argument('--language', default='EN')
    parser.add_argument('--berts', required=True)
    parser.add_argument('--bert_dir', required=True)
    parser.add_argument('--converter', default='myshell-ai/OpenVoiceV2')
    parser.add_argument('--converter_dir', required=True)
    parser.add_argument('--cache_dir', required=True)
    parser.add_argument('--ref_split', type=float, default=10.0)
    parser.add_argument('--device', default='cpu')
    parser.add_argument('--wavmark', default='')
    parser.add_argument('--wavmark_file', default='')
    parser.add_argument('--wavmark_dir', default='')
    args = parser.parse_args()
    # one short sentence per MeloTTS language, spoken once at load
    warmup_texts = {'EN': 'Hello.', 'ES': 'Hola.', 'FR': 'Bonjour.', 'ZH': '你好。', 'JP': 'こんにちは。', 'KR': '안녕하세요.'}
    try:
        from huggingface_hub import snapshot_download, hf_hub_download, HfApi
        # plain-folder downloads (local_dir): the HF cache layout symlinks, and huggingface_hub's symlink
        # probe races under threaded downloads (WinError 1314 on windows without symlink rights)
        if args.custom:
            # a custom model brings its MeloTTS config and weights; its voice file (core.extract_custom_model turns
            # ref.wav into <name>.wav) is the tone color its speaker is converted from
            model_path = args.custom
            custom_voice = os.path.join(model_path, f'{os.path.basename(os.path.normpath(model_path))}.wav')
            if not os.path.exists(custom_voice):
                custom_voice = os.path.join(model_path, 'ref.wav')
        else:
            # complete once the marker exists: config.json lands first, so a download cut during the weights
            # would look finished forever; snapshot_download resumes what is missing
            model_path = args.model_dir
            custom_voice = None
            model_marker = os.path.join(model_path, '.e2a_complete')
            if not os.path.exists(model_marker):
                snapshot_download(args.repo, local_dir=model_path, allow_patterns=['config.json', 'checkpoint.pth'])
                open(model_marker, 'w').close()
        # the converter and every base speaker's tone color embedding (a few kB each), shared by all languages
        converter_marker = os.path.join(args.converter_dir, '.e2a_complete')
        if not os.path.exists(converter_marker):
            snapshot_download(args.converter, local_dir=args.converter_dir, allow_patterns=['converter/*', 'base_speakers/ses/*'])
            open(converter_marker, 'w').close()
        # the watermark model, when e2a asks for it (one file, written whole by hf_hub_download)
        if args.wavmark and not os.path.exists(os.path.join(args.wavmark_dir, args.wavmark_file)):
            hf_hub_download(args.wavmark, args.wavmark_file, local_dir=args.wavmark_dir)
        # MeloTTS' frontend BERTs: melo loads every language's tokenizer at import and this language's model on its
        # first sentence, by repo id. Each one is a plain folder (tokenizer files, plus the weights for this language:
        # safetensors when the repo has them), and repo ids are pointed at these folders below
        berts = json.loads(args.berts)
        bert_dirs = {}
        for bert_language, bert_repo in berts.items():
            bert_path = os.path.join(args.bert_dir, bert_repo.replace('/', '--'))
            bert_dirs[bert_repo] = bert_path
            with_weights = bert_language == args.language
            if not os.path.exists(os.path.join(bert_path, '.e2a_complete')) or (with_weights and not any(os.path.exists(os.path.join(bert_path, weights)) for weights in ('model.safetensors', 'pytorch_model.bin'))):
                weights = []
                if with_weights:
                    weights = ['model.safetensors'] if 'model.safetensors' in HfApi().list_repo_files(bert_repo) else ['pytorch_model.bin']
                snapshot_download(bert_repo, local_dir=bert_path, allow_patterns=['*.json', '*.txt'] + weights, ignore_patterns=['*/*'])
                open(os.path.join(bert_path, '.e2a_complete'), 'w').close()
        import nltk
        # g2p_en (english frontend) and g2pkk (korean) fetch their nltk data at import into the default folder:
        # fetched once into NLTK_DATA instead (set by e2a, under models/tts/openvoice)
        # a package with an entry that had to be made private is fetched again, as nltk asks
        refetch = nltk_data_private(os.environ.get('NLTK_DATA'))
        for resource, package in (('taggers/averaged_perceptron_tagger_eng', 'averaged_perceptron_tagger_eng'), ('taggers/averaged_perceptron_tagger', 'averaged_perceptron_tagger'), ('corpora/cmudict', 'cmudict')):
            try:
                if refetch:
                    raise LookupError(resource)
                nltk.data.find(resource)
            except LookupError:
                nltk.download(package, download_dir=os.environ.get('NLTK_DATA'), quiet=True, force=refetch)
        import numpy as np
        import torch
        # E2A_XPU_UNUSABLE: e2a found torch xpu cannot run on this Intel GPU (unsupported iGPU, driver too old). Its
        # device count is a Windows access violation in the SYCL runtime, and transformers asks it at import, CPU
        # sessions included. Set here too: a distro python's own sitecustomize.py comes first and hides the venv's copy
        if os.environ.get('E2A_XPU_UNUSABLE') == '1' and hasattr(torch, 'xpu'):
            torch.xpu.device_count = lambda: 0
            torch.xpu.is_available = lambda: False
        # E2A_CUDA_UNUSABLE / E2A_ROCM_UNUSABLE: e2a found torch cannot run on the NVIDIA / AMD GPUs (their GPU test
        # failed, hung or killed the probe). Code that picks 'cuda' whenever torch.cuda.is_available() says yes stays on
        # the CPU. Set here too, like above; each flag hides only the torch it was set for
        if os.environ.get('E2A_ROCM_UNUSABLE' if getattr(torch.version, 'hip', None) else 'E2A_CUDA_UNUSABLE') == '1':
            torch.cuda.device_count = lambda: 0
            torch.cuda.is_available = lambda: False
        import torch.distributed
        if not torch.distributed.is_available():
            # torch built without distributed support (USE_DISTRIBUTED=0: the jetson wheels, e2a's macOS +vulkan
            # builds): single-process inference only needs these to exist for the transformers imports
            for attr, value in (('ReduceOp', types.SimpleNamespace(SUM='sum', AVG='avg', PRODUCT='product', MIN='min', MAX='max')), ('is_initialized', lambda: False), ('get_rank', lambda: 0), ('get_world_size', lambda: 1)):
                if not hasattr(torch.distributed, attr):
                    setattr(torch.distributed, attr, value)
        if args.device == 'mps':
            mps_conv_on_cpu(torch)
        import librosa
        import soundfile as sf
        from transformers import AutoTokenizer, AutoModelForMaskedLM
        for auto_class in (AutoTokenizer, AutoModelForMaskedLM):
            auto_class.from_pretrained = lambda model_id, *load_args, load=auto_class.from_pretrained, **load_kwargs: load(bert_dirs.get(model_id, model_id), *load_args, **load_kwargs)
        # melo imports cached_path at module level (download_utils), for the downloads done above: config and
        # checkpoint are passed as paths, so it is never called and stays out of the venv
        if importlib.util.find_spec('cached_path') is None:
            cached_path = types.ModuleType('cached_path')
            cached_path.__spec__ = importlib.machinery.ModuleSpec('cached_path', None)
            cached_path.cached_path = None
            sys.modules['cached_path'] = cached_path
        # melo's japanese frontend builds MeCab.Tagger() at import (mecab-python3 on unidic-lite; its speech path reads
        # kana through pykakasi), and its text2kata reads MeCab's classic "surface\tCSV" lines (full unidic's output),
        # the reading in field 6, opening pdb on a line it cannot read. mecab-python3 is not installed: its MeCab folder
        # and python-mecab-ko's mecab folder (korean, below) are the same folder on case-insensitive filesystems (windows,
        # macOS). fugashi, already there for the japanese BERT tokenizer, runs the same libmecab on unidic-lite, whose
        # dicrc sets its own tab layout (output-format-type unidic): cleared, so MeCab writes the classic lines, and an
        # unknown word (6 fields) gets its surface as the 7th. The format is quoted: the argument splitter eats backslashes
        import fugashi, unidic_lite
        mecab_args = f'-r "{os.path.join(unidic_lite.DICDIR, "mecabrc")}" -d "{unidic_lite.DICDIR}" --output-format-type= "--unk-format=%m\\t%H,%m\\n"'
        mecab_ja = types.ModuleType('MeCab')
        mecab_ja.__spec__ = importlib.machinery.ModuleSpec('MeCab', None)
        mecab_ja.Tagger = lambda *tagger_args: fugashi.GenericTagger(mecab_args)
        sys.modules['MeCab'] = mecab_ja
        # g2pkk (korean frontend) wants eunjeon on windows (a cp36 wheel only) and pip-installs it when missing (no
        # pip in a uv venv): python-mecab-ko, installed everywhere, has the same pos() output
        if sys.platform == 'win32' and importlib.util.find_spec('eunjeon') is None:
            import mecab
            eunjeon = types.ModuleType('eunjeon')
            eunjeon.__spec__ = importlib.machinery.ModuleSpec('eunjeon', None)
            eunjeon.Mecab = mecab.MeCab
            sys.modules['eunjeon'] = eunjeon
        device = args.device
        if device == 'cpu' and sys.platform == 'darwin':
            # melo's BERT frontends move to mps whenever it exists and the device is cpu (upstream's demo turns it
            # off the same way)
            torch.backends.mps.is_available = lambda: False
        from melo.api import TTS
        from openvoice.api import OpenVoiceBaseClass, ToneColorConverter
        model = TTS(language=args.language, device=device, config_path=os.path.join(model_path, 'config.json'), ckpt_path=os.path.join(model_path, 'checkpoint.pth'))
        # the converter as ToneColorConverter.__init__ builds it, its watermark model aside: upstream's enable_watermark
        # switch cannot be used (the kwarg goes on to OpenVoiceBaseClass, which refuses it) and wavmark.load_model()
        # alone fetches its weights into the HF cache. With the watermark, wavmark loads from its plain folder instead
        converter = ToneColorConverter.__new__(ToneColorConverter)
        OpenVoiceBaseClass.__init__(converter, os.path.join(args.converter_dir, 'converter', 'config.json'), device=device)
        converter.version = getattr(converter.hps, '_version_', 'v1')
        converter.watermark_model = None
        if args.wavmark:
            import wavmark
            converter.watermark_model = wavmark.load_model(os.path.join(args.wavmark_dir, args.wavmark_file)).to(device)
        converter.load_ckpt(os.path.join(args.converter_dir, 'converter', 'checkpoint.pth'))
        spk2id = model.hps.data.spk2id
        # speaker names as the presets and the ses files write them (lowercase, _ as -) -> spk2id key
        speakers = {str(name).lower().replace('_', '-'): name for name in spk2id.keys()}
        sampling_rate = int(model.hps.data.sampling_rate)
        converter_rate = int(converter.hps.data.sampling_rate)
        # tone color embeddings, kept for the worker's life: base speaker name or voice file -> tensor
        ses = {}
        os.makedirs(args.cache_dir, exist_ok=True)
        # MeloTTS' BERT for this language loads now, and any frontend error shows as a load error instead of
        # failing the first sentence
        model.tts_to_file(warmup_texts.get(args.language, 'Hello.'), spk2id[next(iter(speakers.values()))], None, quiet=True)
    except Exception as e:
        proto.write(json.dumps({'ready': False, 'error': f'{type(e).__name__}: {e}'}) + '\n')
        return 1
    proto.write(json.dumps({'ready': True, 'samplerate': sampling_rate, 'device': device, 'speakers': list(speakers.values()), 'custom': bool(args.custom), 'watermark': bool(args.wavmark)}) + '\n')
    while True:
        raw = requests.readline()
        if not raw:
            break
        try:
            req = json.loads(raw)
        except Exception as e:
            proto.write(json.dumps({'ok': False, 'error': f'bad request: {e}', 'oom': False}) + '\n')
            continue
        if req.get('op') != 'tts':
            proto.write(json.dumps({'ok': False, 'error': f"unknown op {req.get('op')!r}", 'oom': False}) + '\n')
            continue
        source_file = None
        try:
            text = req['text'].strip()
            voice = req.get('voice')
            # the request's speaker (a preset, or the language's default), a custom model's first one
            speaker = str(req.get('speaker') or next(iter(speakers.values()))).lower().replace('_', '-')
            if speaker not in speakers:
                raise ValueError(f"speaker {req.get('speaker')!r} not in this model: {list(speakers.values())}")
            audio = model.tts_to_file(text, spk2id[speakers[speaker]], None, sdp_ratio=float(req.get('sdp_ratio', 0.2)), noise_scale=float(req.get('noise_scale', 0.6)), noise_scale_w=float(req.get('noise_scale_w', 0.8)), speed=float(req.get('speed', 1.0)), quiet=True)
            if voice:
                # the source tone color: the base speaker's own embedding, a custom model's from its voice file; the
                # target: the voice file's. A voice file's embedding is also kept on disk, per file content
                for se_key in [voice] + ([custom_voice] if custom_voice else [speaker]):
                    if se_key in ses:
                        continue
                    if se_key == speaker:
                        ses[se_key] = torch.load(os.path.join(args.converter_dir, 'base_speakers', 'ses', f'{speaker}.pth'), map_location=device)
                        continue
                    with open(se_key, 'rb') as f:
                        se_dir = os.path.join(args.cache_dir, f'{hashlib.sha256(f.read()).hexdigest()[:16]}_{converter.version}')
                    se_file = os.path.join(se_dir, 'se.pth')
                    if os.path.exists(se_file):
                        ses[se_key] = torch.load(se_file, map_location=device)
                        continue
                    reference, _ = librosa.load(se_key, sr=converter_rate)
                    # split_audio_vad's split: round(duration / split) equal pieces, at least one
                    pieces_dir = os.path.join(se_dir, 'wavs')
                    os.makedirs(pieces_dir, exist_ok=True)
                    pieces = []
                    for index, piece in enumerate(np.array_split(reference, max(1, int(np.round(len(reference) / converter_rate / args.ref_split))))):
                        pieces.append(os.path.join(pieces_dir, f'seg{index}.wav'))
                        sf.write(pieces[-1], piece, converter_rate)
                    ses[se_key] = converter.extract_se(pieces, se_save_path=se_file)
                    shutil.rmtree(pieces_dir, ignore_errors=True)
                source_file = f"{os.path.splitext(req['file'])[0]}.source.wav"
                sf.write(source_file, audio, sampling_rate, subtype='FLOAT')
                audio = converter.convert(audio_src_path=source_file, src_se=ses[custom_voice or speaker], tgt_se=ses[voice], output_path=None, tau=float(req.get('tau', 0.3)))
                audio = librosa.resample(np.asarray(audio, dtype=np.float32), orig_sr=converter_rate, target_sr=sampling_rate)
            audio = np.asarray(audio, dtype=np.float32).reshape(-1)
            if audio.shape[0] == 0:
                raise ValueError(f'no audio generated for: {text[:80]}')
            sf.write(req['file'], audio, sampling_rate, subtype='FLOAT')
            reply = {'ok': True, 'file': req['file'], 'samplerate': sampling_rate, 'samples': int(audio.shape[0]), 'cloned': bool(voice)}
        except Exception as e:
            # no retry here: e2a's convert() returns False and core.py unloads the
            # engine, which closes stdin and ends this process.
            error = f'{type(e).__name__}: {e}'
            reply = {'ok': False, 'error': error, 'oom': 'out of memory' in error.lower()}
            try:
                if device == 'cuda':
                    torch.cuda.empty_cache()
                elif device == 'xpu':
                    torch.xpu.empty_cache()
                elif device == 'mps':
                    torch.mps.empty_cache()
            except Exception:
                pass
        finally:
            if source_file and os.path.exists(source_file):
                try:
                    os.unlink(source_file)
                except OSError:
                    pass
        proto.write(json.dumps(reply) + '\n')
    return 0

if __name__ == '__main__':
    sys.exit(main())
