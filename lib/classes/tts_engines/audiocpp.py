import json
from lib.classes.tts_engines.common.headers import *
from lib.classes.tts_engines.common.preset_loader import load_engine_presets
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.bug_reporter import bug_reporter
from lib.classes.tts_engines.common.voice_conversion import VoiceConversion
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf_models import TTS_VOICE_CONVERSION, default_vc_model, default_vc_model_cpu, audiocpp_packages, audiocpp_asr, audiocpp_engines, audiocpp_repo
from lib.lang import legends

class AudioCpp(TTSUtils):

    def __init__(self, session:DictProxy):
        # audio.cpp (0xShug0/audio.cpp): a native audiocpp_server package per platform (audiocpp_packages, shared by
        # every audio.cpp engine) plus the GGUF weights of the fine_tuned preset, driven by workers/audiocpp_worker.py.
        # No torch, no venv
        try:
            self.session = session
            self.cache_dir = tts_dir
            self.speakers_path = None
            self.speaker = None
            self.tts_key = self.session['model_cache']
            self.pth_voice_file = None
            self.resampler_cache = {}
            self.resampled_wav_cache = {}
            self.audio_segments = []
            self.models = load_engine_presets(self.session['tts_engine'])
            self.params = {}
            tts_engine = self.session.get('tts_engine')
            # effective language for TTS (target when translating, else source)
            self.language = self.session.get('language')
            self.language_iso1 = self.session.get('language_iso1')
            if self.session.get('translate_enabled'):
                if self.session.get('translate'):
                    self.language = self.session['translate']
                if self.session.get('translate_iso1'):
                    self.language_iso1 = self.session['translate_iso1']
            if tts_engine not in default_engine_settings:
                error = legends['error_invalid_tts_engine'].format(engine=tts_engine)
                raise ValueError(error)
            settings = default_engine_settings[tts_engine]
            fine_tuned = self.session.get('fine_tuned')
            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
            progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
            if fine_tuned not in self.models:
                error = legends['error_invalid_fine_tuned'].format(model=fine_tuned, models=list(self.models.keys()))
                raise ValueError(error)
            model_cfg = self.models[fine_tuned]
            for required_key in ('repo', 'files', 'samplerate', 'voice'):
                if required_key not in model_cfg:
                    error = legends['error_fine_tuned_missing_key'].format(model=fine_tuned, key=required_key)
                    raise ValueError(error)
            self.family_cfg = settings['audiocpp']
            self.family = self.family_cfg['family']
            # a preset may speak fewer languages than its engine (IndexTTS2 v2)
            languages = model_cfg.get('languages') or settings['languages']
            if self.language not in languages:
                error = legends['error_language_not_supported_engine'].format(lang=self.language, engine=f'{tts_engine} ({fine_tuned})')
                raise ValueError(error)
            self.language_code = languages[self.language]
            # built-in voice for this language (engines that do not clone)
            self.voice_id = self.family_cfg['voice_ids'].get(self.language, self.family_cfg['voice_ids'].get('*', ''))
            # one package per language (PocketTTS), with its load options
            model_files = model_cfg.get('files_by_language', {}).get(self.language, model_cfg['files'])
            self.load_options = {**self.family_cfg['load'], **self.family_cfg['load_by_language'].get(self.language, {})}
            self.params['samplerate'] = model_cfg['samplerate']
            self.model_repo = model_cfg['repo']
            self.xtts_speakers = self._load_xtts_builtin_list()
            self.device = devices['CUDA']['proc'] if self.session['device'] in [devices['CUDA']['proc'], devices['ROCM']['proc'], devices['JETSON']['proc']] else self.session['device']
            # --- GGUF weights through e2a's Hugging Face cache (tts_dir), byte progress in the terminal and the GUI ---
            # cloning engines taking a reference transcript also get the ASR model, loaded by the worker only for a voice it
            # has never transcribed, then unloaded. Built-in voice engines get default_vc_model for a picked voice file, run in
            # the same server; one that speaks the text again (task "tts") would only replace this engine, so they take its
            # fallback then. On a CPU device they take kNN-VC instead (default_vc_model_cpu, its own torch worker through
            # _load_engine_zs()): the server speaks its own voice only, no VC model in it
            asr_files = audiocpp_asr['files'] if self.family_cfg['clone'] and self.family_cfg['ref_text'] else []
            self.knnvc = not self.family_cfg['clone'] and self.session['device'] == devices['CPU']['proc']
            self.tts_zs_key = default_vc_model.rsplit('/', 1)[-1] if self.knnvc else None
            self.vc_model = default_vc_model.rsplit('/', 1)[-1]
            self.vc_model = self.vc_model if TTS_VOICE_CONVERSION[self.vc_model]['task'] == 'vc' else TTS_VOICE_CONVERSION[self.vc_model]['fallback']
            self.vc_cfg = TTS_VOICE_CONVERSION[self.vc_model]
            vc_preset = load_engine_presets(self.vc_cfg['engine'])['internal'] if self.vc_cfg.get('engine') else {'repo': self.vc_cfg.get('repo', audiocpp_repo), 'files': self.vc_cfg['files']}
            vc_files = vc_preset['files'] if not self.family_cfg['clone'] and not self.knnvc else []
            if self.knnvc:
                self.vc_model = default_vc_model_cpu.rsplit('/', 1)[-1]
            # --- the audiocpp_server package for this machine (VoiceConversion: shared with the VC stage of the built-in voice engines),
            # holding this family (in this language) and, for a built-in voice engine, the VC model's ---
            min_version = max(self.family_cfg['min_version'], self.family_cfg['min_version_by_language'].get(self.language, '0.0'), self.vc_cfg.get('min_version', '0.0') if vc_files else '0.0', key=VoiceConversion.version)
            attempts, gpu_wanted = VoiceConversion.packages(self.session['device'], tts_engine, min_version=min_version)
            session_files = [f for data in self.family_cfg['session_files'].values() for f in data['files']]
            msg = legends['msg_zonos2_models'].format(engine=tts_engine, files=', '.join(os.path.basename(f) for f in model_files + asr_files + vc_files + session_files))
            print(msg)
            if progress_bar is not None:
                progress_bar(0.0, desc=msg)
            # real files under models/tts/audiocpp/<repo>/, not the Hugging Face cache: a cache file is a symlink to an
            # extension-less blob (huggingface_hub 2's shared store, models/tts/blobs/<xx>/<hash>), and audiocpp_server
            # resolves symlinks (weakly_canonical) then picks the tensor format from the file extension, so it rejects the
            # blob ("unsupported tensor source format"). local_dir keeps the repo layout, so sidecars (pocket_tts
            # embeddings/) land beside the model file, and a file already in the cache is copied instead of downloaded
            self.model_path = [hf_download(progress_bar, msg, repo_id=self.model_repo, filename=f, revision=model_cfg.get('revision'), cache_dir=self.cache_dir, local_dir=os.path.join(self.cache_dir, 'audiocpp', self.model_repo.replace('/', '--'))) for f in model_files][0]
            self.asr_path = [hf_download(progress_bar, msg, repo_id=audiocpp_repo, filename=f, cache_dir=self.cache_dir, local_dir=os.path.join(self.cache_dir, 'audiocpp', audiocpp_repo.replace('/', '--'))) for f in asr_files][0] if asr_files else ''
            self.vc_path = [hf_download(progress_bar, msg, repo_id=vc_preset['repo'], filename=f, cache_dir=self.cache_dir, local_dir=os.path.join(self.cache_dir, 'audiocpp', vc_preset['repo'].replace('/', '--'))) for f in vc_files][0] if vc_files else ''
            engine_dir = os.path.dirname(os.path.abspath(__file__))
            self.worker_script = os.path.join(engine_dir, 'workers', 'audiocpp_worker.py')
            # the worker is stdlib only. conf.py's OMP_NUM_THREADS=1 is for e2a's torch: the server (OpenMP build) sizes its own pool
            self.worker_env = {k: v for k, v in os.environ.items() if k not in ('PYTHONHOME', 'PYTHONPATH', 'PYTHONSTARTUP', '__PYVENV_LAUNCHER__', 'OMP_NUM_THREADS')}
            self.worker_env['PYTHONUNBUFFERED'] = '1'
            self.session_options = dict(self.family_cfg['session'])
            for option, data in self.family_cfg['session_files'].items():
                # files the GGUF does not carry, given to the session option as their folder (gigaedge_tts: its CC BY-SA
                # dictionaries) or as the first one's path (miotts: its MioCodec decoder). Optional ones are left out, with
                # a note, when they cannot be had (offline); a required one stops here, the server would not start without it
                try:
                    data_paths = [hf_download(progress_bar, msg, repo_id=data['repo'], filename=f, revision=data.get('revision'), cache_dir=self.cache_dir, local_dir=os.path.join(self.cache_dir, 'audiocpp', data['repo'].replace('/', '--'))) for f in data['files']]
                    data_path = os.path.abspath(data_paths[0])
                    self.session_options[option] = data_path if data.get('file') else os.path.dirname(data_path)
                except Exception as e:
                    if data.get('required'):
                        raise
                    print(f'{tts_engine}: {option} left out, {", ".join(os.path.basename(f) for f in data["files"])} not available: {e}')
            # the model cannot stay resident whole in the free memory (VRAM, RAM on CPU), 1 GB kept for its compute buffers:
            # the family's memory savers from the start (DramaBox: 17.6 GiB of weights, 11 GB free on a 16 GB Mac). Those an
            # out of memory turned on stay on when convert() runs __init__ again after a GPU crash
            self.low_memory = getattr(self, 'low_memory', False)
            model_gb = os.path.getsize(self.model_path) / 1024 ** 3
            if self.family_cfg['session_low_memory'] and (self.low_memory or model_gb + 1.0 > self.session.get('free_vram_gb', 0)):
                self._set_low_memory(f"{model_gb:.1f} GB model, {self.session.get('free_vram_gb', 0)} GB free")
            if self.family_cfg['espeak']:
                # the family phonemizes through eSpeak-ng: the library and data lib/conf.py resolves (else eSpeak's own
                # defaults), in the environment for Kokoro, in the session options for kale_tts and kitten_tts2 (family
                # kitten_tts). audio.cpp refuses a data folder not named espeak-ng-data
                espeak_library = os.environ.get('PHONEMIZER_ESPEAK_LIBRARY', '')
                espeak_data = os.environ.get('ESPEAK_DATA_PATH', '')
                espeak_paths = {}
                if espeak_library and os.path.isfile(espeak_library):
                    espeak_paths['library'] = espeak_library
                if espeak_data and os.path.isfile(os.path.join(espeak_data, 'phontab')) and os.path.basename(os.path.normpath(espeak_data)) == 'espeak-ng-data':
                    espeak_paths['data'] = espeak_data
                if self.family_cfg['espeak'] == 'session':
                    self.session_options.update({f'{self.family}.espeak_{key}_path': value for key, value in espeak_paths.items()})
                else:
                    self.worker_env.update({f'AUDIOCPP_ESPEAK_{key.upper()}': value for key, value in espeak_paths.items()})
            for attempt, self.package_name in enumerate(attempts):
                package = audiocpp_packages[self.package_name]
                self.backend = package.get('backend', 'cpu') if package['gpu'] and gpu_wanted else 'cpu'
                try:
                    self.server_bin = VoiceConversion.install(self.package_name, tts_engine, self.worker_env)
                    self.engine = self.load_engine()
                    break
                except Exception as e:
                    if attempt + 1 >= len(attempts):
                        if gpu_wanted:
                            # no GPU package left to try: stop, no switch to a CPU package
                            error = legends['error_zonos2_gpu_failed'].format(engine=tts_engine, package=self.package_name, error=e)
                            raise RuntimeError(error) from e
                        raise
                    bug_reporter.event(f'{self.package_name} failed to start: {e}')
                    msg = legends['msg_zonos2_gpu_failed'].format(engine=tts_engine, package=self.package_name, error=e)
                    if show_alert is not None:
                        show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
                    else:
                        print(msg)
        except Exception as e:
            error = f'__init__() error: {e}'
            raise ValueError(error)

    def _set_low_memory(self, reason:str)->None:
        # the family's memory savers (session_low_memory) in the session options: the next worker started runs with them
        self.low_memory = True
        self.session_options.update(self.family_cfg['session_low_memory'])
        print(f"{self.session['tts_engine']}: low memory mode ({reason}): {', '.join(f'{k}={v}' for k, v in self.family_cfg['session_low_memory'].items())}, slower")

    def load_engine(self)->Any:
        try:
            msg = legends['msg_loading_tts_model'].format(model=self.tts_key)
            print(msg)
            self.cleanup_memory()
            cmd = [
                sys.executable, '-u', self.worker_script, '--server', self.server_bin, '--model', self.model_path, '--family', self.family, '--backend', self.backend, '--backend-impl', VoiceConversion.cpu_impl(self.package_name, self.backend) if self.family_cfg['cpu_impl'] else '',
                '--load-options', json.dumps(self.load_options), '--session-options', json.dumps(self.session_options), '--request-options', json.dumps(self.family_cfg['request']),
                '--ref-min', str(self.family_cfg['ref_min']), '--ref-max', str(self.family_cfg['ref_max'] if self.family_cfg['clone'] else self.vc_cfg['ref_max']), '--ref-text', self.family_cfg['ref_text'] or 'none', '--ref-fallback', json.dumps(self.family_cfg['ref_fallback']),
                '--asr-model', self.asr_path, '--asr-family', audiocpp_asr['family'], '--vc-model', self.vc_path, '--vc-family', self.vc_cfg['family'], '--vc-route', self.vc_cfg.get('route', ''),
                '--vc-task', self.vc_cfg.get('server_task', 'vc'), '--vc-options', json.dumps(self.vc_cfg.get('options', {})), '--samplerate', str(self.params['samplerate'])
            ] + (['--language-option'] if self.family_cfg['language_option'] else []) + (['--clone'] if self.family_cfg['clone'] else []) + (['--speaker-label'] if self.family_cfg['speaker_label'] else [])
            engine = loaded_tts.get(self.tts_key)
            if isinstance(engine, SubprocessPipe) and (engine.cmd != cmd or engine.process is None or engine.process.poll() is not None):
                # dead worker, or one serving another model/package/backend under this key
                loaded_tts.pop(self.tts_key, None)
                engine.stop()
                engine = None
            if not engine:
                msg = legends['msg_worker_starting'].format(engine=self.session['tts_engine'], model=os.path.basename(self.model_path), device=f'{self.package_name}, {self.backend}')
                print(msg)
                progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                if progress_bar is not None:
                    progress_bar(0.0, desc=msg)
                engine = SubprocessPipe(cmd, is_gui_process=self.session['is_gui_process'], total_duration=0, msg=msg, keep_alive=True, env=self.worker_env)
                if not engine.result:
                    error = legends['error_worker_failed'].format(engine=self.session['tts_engine'], error=engine.ready_info.get('error'))
                    raise RuntimeError(error)
                # always cached, whatever the free VRAM: the worker must stay reachable by
                # unload_tts_manager() / cleanup_models_cache(), which stop it
                loaded_tts[self.tts_key] = engine
            self.params['samplerate'] = int(engine.ready_info.get('samplerate', self.params['samplerate']))
            msg = legends['msg_tts_loaded'].format(model=self.tts_key)
            print(msg)
            return engine
        except Exception as e:
            error = f'load_engine() error: {e}'
            raise RuntimeError(error) from e

    def convert(self, sentence_file:str, sentence:str, **kwargs)->tuple:
        part_file = f'{os.path.splitext(sentence_file)[0]}.{self.session["tts_engine"]}.wav'
        try:
            import torch
            import numpy as np
            import soundfile as sf
            from lib.classes.tts_engines.common.audio import trim_audio, is_audio_data_valid
            if self.engine:
                sentence_parts = self._split_sentence_on_sml(sentence)
                self.params['block_voice'] = kwargs.get('block_voice', self.session['voice'])
                if self.params.get('inline_voice'):
                    self.params['current_voice'] = self.params['inline_voice']
                else:
                    self.params['current_voice'], error = self._set_voice(self.params['block_voice'])
                    if self.params['current_voice'] is None and error is not None:
                        return False, error
                self.audio_segments = []
                # (text, splits so far): a text the model cannot end comes back as its two halves
                pending = [(part, 0) for part in sentence_parts]
                while pending:
                    part, splits = pending.pop(0)
                    part = part.strip()
                    if not part:
                        continue
                    if SML_TAG_PATTERN.fullmatch(part):
                        success, error = self._convert_sml(part)
                        if not success:
                            return False, error
                        continue
                    if not any(c.isalnum() for c in part):
                        continue
                    else:
                        trim_audio_buffer = 0.002
                        # only the voice path crosses the pipe: the worker cuts one reference clip per voice file and keeps it.
                        # Built-in voice engines: voice None = their own voice (voice_id), a voice file = converted to it, in the
                        # server, or by kNN-VC after it on a CPU device (knnvc_voice)
                        knnvc_voice = self.params['current_voice'] if self.knnvc else None
                        if not self.family_cfg['clone'] and self.params['current_voice'] is not None:
                            self._alert_vc(self.vc_model)
                        reply = self.engine.send({
                            'op': 'tts',
                            'text': part,
                            'language': self.language_code,
                            'voice': None if self.knnvc else self.params['current_voice'],
                            'voice_id': self.voice_id,
                            'file': part_file
                        })
                        if not reply.get('ok') and reply.get('oom') and self.family_cfg['session_low_memory'] and not self.low_memory:
                            # out of memory with every stage resident (the free memory read at the start overstates what the
                            # backend holds: Metal's working set is about 2/3 of the RAM): the memory savers, a new worker (a
                            # Metal backend stays in error after an out of memory) and the whole sentence again, once
                            bug_reporter.event(f"{self.package_name} out of memory, low memory mode: {reply.get('error')}")
                            self._set_low_memory('out of memory')
                            loaded_tts.pop(self.tts_key, None)
                            self.engine.stop()
                            self.engine = self.load_engine()
                            return self.convert(sentence_file, sentence, **kwargs)
                        if not reply.get('ok') and reply.get('server_exited') and self.backend != 'cpu':
                            # the GPU server died mid-sentence (driver abort): restart it once, drop the package on its second
                            # death, and redo the whole sentence with a fresh engine (__init__ picks the next GPU package,
                            # none left stops the conversion)
                            crashes = VoiceConversion.gpu_crashes[self.package_name] = VoiceConversion.gpu_crashes.get(self.package_name, 0) + 1
                            error = str(reply.get('error') or '')
                            bug_reporter.event(f'{self.package_name} died mid-sentence (crash {crashes}): {error}')
                            error = self._crash_cause(error)
                            msg = legends['msg_zonos2_gpu_restart' if crashes < 2 else 'msg_zonos2_gpu_dropped'].format(engine=self.session['tts_engine'], package=self.package_name, error=error)
                            show_alert = getattr(sys.modules.get('lib.core'), 'show_alert', None)
                            if show_alert is not None:
                                show_alert(self.session['id'], {'type': 'warning', 'msg': msg})
                            else:
                                print(msg)
                            loaded_tts.pop(self.tts_key, None)
                            self.engine.stop()
                            self.engine = None
                            self.__init__(self.session)
                            return self.convert(sentence_file, sentence, **kwargs)
                        if not reply.get('ok'):
                            halves = self._split_halves(part) if reply.get('runaway') and splits < 2 else None
                            if halves:
                                # every try of the worker went astray on this text (Higgs: no end before max_tokens):
                                # shorter halves end more easily, as audio.cpp's own UI splits a long text
                                print(f"{self.session['tts_engine']}: no end reached on this text after every try, split in two: {part}")
                                pending[0:0] = [(half, splits + 1) for half in halves]
                                continue
                            # no retry: core.py unloads the engine, which stops the worker
                            error = f"convert() error: {reply.get('error')} segment: {part}"
                            print(error)
                            return False, error
                        if knnvc_voice is not None:
                            # the built-in voice -> the voice file, written back at the server's samplerate
                            if not self.engine_zs:
                                self.engine_zs = self._load_engine_zs(self.device)
                            vc_file = f'{os.path.splitext(part_file)[0]}.vc.wav'
                            reply = self.engine_zs.send({
                                'op': 'vc',
                                'source': os.path.abspath(part_file),
                                'voice': os.path.abspath(knnvc_voice),
                                'file': os.path.abspath(vc_file),
                                'text': part,
                                'language': self.language
                            })
                            if not reply.get('ok'):
                                # no retry: core.py unloads the engine, which stops both workers
                                if os.path.exists(vc_file):
                                    os.unlink(vc_file)
                                error = f"convert() error: {reply.get('error')} segment: {part}"
                                print(error)
                                return False, error
                            os.replace(vc_file, part_file)
                        audio_part, samplerate = sf.read(part_file, dtype='float32')
                        os.unlink(part_file)
                        if audio_part.ndim > 1:
                            audio_part = audio_part.mean(axis=1)
                        if not is_audio_data_valid(audio_part):
                            error = 'audio_part not valid'
                            return False, error
                        if int(samplerate) != self.params['samplerate']:
                            # the preset's rate was a guess: silences already queued ([break] before the first reply) are
                            # rebuilt at the real one
                            self.audio_segments = [torch.zeros(1, int(seg.shape[-1] * int(samplerate) / self.params['samplerate'])) for seg in self.audio_segments]
                            self.params['samplerate'] = int(samplerate)
                        part_tensor = self._tensor_type(audio_part).reshape(1, -1)
                        if part_tensor.numel() == 0:
                            error = 'part_tensor not valid'
                            return False, error
                        if part[-1].isalnum() or part[-1] == '—':
                            part_tensor = trim_audio(part_tensor.squeeze(0), self.params['samplerate'], 0.001, trim_audio_buffer).unsqueeze(0)
                        self.audio_segments.append(part_tensor)
                        if not re.search(r'\w$', part, flags=re.UNICODE) and part[-1] != '—':
                            silence_time = int(np.random.uniform(0.3, 0.6) * 100) / 100
                            self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * silence_time)))
                if self.audio_segments:
                    segment_tensor = torch.cat(self.audio_segments, dim=-1)
                    if not self.audio_save(sentence_file, segment_tensor, self.params['samplerate']):
                        error = f'audio_save() error: cannot save {sentence_file}'
                        return False, error
                    self.audio_segments = []
                    if not os.path.exists(sentence_file):
                        error = legends['error_cannot_create'].format(file=sentence_file)
                        return False, error
                return True, None
            else:
                error = legends['error_tts_engine_load_failed'].format(engine=self.session['tts_engine'])
                return False, error
        except Exception as e:
            self.audio_segments = []
            return False, self.log_exception(f'{self.__class__.__name__}.convert()', e)
        finally:
            if os.path.exists(part_file):
                try:
                    os.unlink(part_file)
                except OSError:
                    pass

    @staticmethod
    def _split_halves(text:str)->list|None:
        # text cut in two near its middle: after a sentence stop, else a clause one, else a space. None under four words
        if len(text.split()) < 4:
            return None
        middle = len(text) / 2
        for pattern, band in ((r'[.!?…;:]+\s+', True), (r'[,—–]+\s+', True), (r'\s+', False)):
            cuts = [m.end() for m in re.finditer(pattern, text) if m.start() > 0 and m.end() < len(text)]
            if band:
                cuts = [cut for cut in cuts if len(text) / 4 <= cut <= len(text) * 3 / 4]
            if cuts:
                cut = min(cuts, key=lambda c: abs(c - middle))
                return [text[:cut].strip(), text[cut:].strip()]
        return None

    def create_vtt(self, all_sentences:list)->bool:
        if self._build_vtt_file(all_sentences):
            return True
        return False

# one registered engine per audio.cpp family (TTS_ENGINES), all run by AudioCpp
for _acpp_engine in audiocpp_engines:
    type(f"AudioCpp_{_acpp_engine}", (AudioCpp, TTSRegistry), {}, name=_acpp_engine)
