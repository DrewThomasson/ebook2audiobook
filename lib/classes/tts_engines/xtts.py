from lib.classes.tts_engines.common.headers import *
from lib.classes.tts_engines.common.preset_loader import load_engine_presets
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf import voices_dir
from lib.english_abbreviations import expand_english_abbreviations
from lib.lang import legends

#sys.stderr = StdoutFilter(sys.stdout)

class XTTS(TTSUtils, TTSRegistry, name='xtts'):

    def __init__(self, session:DictProxy):
        try:
            self.session = session
            self.cache_dir = tts_dir
            self.speakers_path = None
            self.tts_key = self.session['model_cache']
            self.tts_zs_key = default_vc_model.rsplit('/',1)[-1]
            self.pth_voice_file = None
            self.resampler_cache = {}
            self.resampled_wav_cache = {}
            self.audio_segments = []
            self.models = load_engine_presets(self.session['tts_engine'])
            self.params = {"latent_embedding":{}}
            # effective language for TTS (target when translating, else source)
            self.language = self.session.get('language')
            self.language_iso1 = self.session.get('language_iso1')
            if self.session.get('translate_enabled'):
                if self.session.get('translate'):
                    self.language = self.session['translate']
                if self.session.get('translate_iso1'):
                    self.language_iso1 = self.session['translate_iso1']
            fine_tuned = self.session.get('fine_tuned')
            if fine_tuned not in self.models:
                error = legends['error_invalid_fine_tuned'].format(model=fine_tuned, models=list(self.models.keys()))
                raise ValueError(error)
            model_cfg = self.models[fine_tuned]
            for required_key in ('repo', 'samplerate'):
                if required_key not in model_cfg:
                    error = legends['error_fine_tuned_missing_key'].format(model=fine_tuned, key=required_key)
                    raise ValueError(error)
            self.params['samplerate'] = model_cfg['samplerate']
            enough_vram = self.session['free_vram_gb'] > 4.0
            seed = 0
            #random.seed(seed)
            self.amp_dtype = self._apply_gpu_policy(enough_vram=enough_vram, seed=seed)
            self.xtts_speakers = self._load_xtts_builtin_list()
            self.device = devices['CUDA']['proc'] if self.session['device'] in [devices['CUDA']['proc'], devices['ROCM']['proc'], devices['JETSON']['proc']] else self.session['device']
            self.fine_tuned_params = {
                key.removeprefix('xtts_'): cast_type(self.session[key])
                for key, cast_type in {
                    'xtts_temperature': float,
                    #'xtts_codec_temperature': float,
                    'xtts_length_penalty': float,
                    'xtts_num_beams': int,
                    'xtts_repetition_penalty': float,
                    #'xtts_cvvp_weight': float,
                    'xtts_top_k': int,
                    'xtts_top_p': float,
                    'xtts_speed': float,
                    #'xtts_gpt_cond_len': int,
                    #'xtts_gpt_batch_size': int,
                    'xtts_enable_text_splitting': bool
                }.items()
                if self.session.get(key) is not None
            }
            self.engine = self.load_engine()
        except Exception as e:
            error = f'__init__() error: {e}'
            raise ValueError(error)

    def load_engine(self)->Any:
        try:
            msg = legends['msg_loading_tts_model'].format(model=self.tts_key)
            print(msg)
            self.cleanup_memory()
            if self.session['custom_model'] is not None:
                model_path = self.session['custom_model']
                custom_model_name = os.path.basename(os.path.normpath(model_path))
                self.tts_key = f"{self.session['tts_engine']}-{custom_model_name}"
            engine = loaded_tts.get(self.tts_key)
            if not engine:
                if self.session['custom_model'] is not None:
                    try:
                        config_path = os.path.join(model_path, default_engine_settings[TTS_ENGINES['XTTS']]['files'][0])
                        checkpoint_path = os.path.join(model_path, default_engine_settings[TTS_ENGINES['XTTS']]['files'][1])
                        vocab_path = os.path.join(model_path, default_engine_settings[TTS_ENGINES['XTTS']]['files'][2])
                        engine = self._load_checkpoint(tts_engine=self.session['tts_engine'], key=self.tts_key, checkpoint_path=checkpoint_path, config_path=config_path, vocab_path=vocab_path, device=self.device)
                    except Exception as e:
                        error = f'load_engine(): custom checkpoint loading failed: {e}'
                        raise RuntimeError(error) from e
                else:
                    try:
                        # byte progress in the terminal and the GUI
                        progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
                        hf_repo = self.models[self.session['fine_tuned']]['repo']
                        if self.session['fine_tuned'] == 'internal':
                            hf_sub = ''
                            if self.speakers_path is None:
                                self.speakers_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename='speakers_xtts.pth', cache_dir=self.cache_dir)
                        else:
                            hf_sub = self.models[self.session['fine_tuned']]['sub']
                        config_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f'{hf_sub}{self.models[self.session["fine_tuned"]]["files"][0]}', cache_dir=self.cache_dir)
                        checkpoint_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f'{hf_sub}{self.models[self.session["fine_tuned"]]["files"][1]}', cache_dir=self.cache_dir)
                        vocab_path = hf_download(progress_bar, msg, repo_id=hf_repo, filename=f'{hf_sub}{self.models[self.session["fine_tuned"]]["files"][2]}', cache_dir=self.cache_dir)
                        engine = self._load_checkpoint(tts_engine=self.session['tts_engine'], key=self.tts_key, checkpoint_path=checkpoint_path, config_path=config_path, vocab_path=vocab_path, device=self.device)
                    except Exception as e:
                        error = f'load_engine(): HuggingFace checkpoint loading failed: {e}'
                        raise RuntimeError(error) from e
            if engine:
                msg = legends['msg_tts_loaded'].format(model=self.tts_key)
                print(msg)
                return engine
            error = 'load_engine(): engine is None'
            raise RuntimeError(error)
        except Exception as e:
            error = f'load_engine() error: {e}'
            raise RuntimeError(error) from e

    def _builtin_latents(self, voice:str|None)->tuple|None:
        # the base model speaks its built-in speakers from speakers_xtts.pth, the latents coqui made from their studio
        # clips, the same in every language, not from the few seconds of voices/<lang> it would clone. Fine-tuned and
        # custom models have their own conditioning encoder: they clone the file
        import torch
        if voice is None or self.session['custom_model'] is not None or self.session['fine_tuned'] != 'internal':
            return None
        xtts_voices = default_engine_settings[TTS_ENGINES['XTTS']]['voices']
        speaker = Path(voice).stem
        if speaker not in xtts_voices:
            return None
        # only the voice library's file (voices/<lang>/...): one uploaded under the same name (voices/__sessions,
        # custom model dir) is the user's own voice
        try:
            rel = Path(os.path.abspath(voice)).relative_to(voices_dir)
        except ValueError:
            return None
        if not rel.parts or rel.parts[0].startswith('__'):
            return None
        latents = self.xtts_speakers.get(xtts_voices[speaker])
        if not latents:
            return None
        gpt_cond_latent, speaker_embedding = latents.values()
        # speakers_xtts.pth ships CPU tensors, not guaranteed fp32: on the model's device in fp32, autocast does the rest
        gpt_cond_latent = self._tensor_type(gpt_cond_latent).to(device=self.device, dtype=torch.float32)
        speaker_embedding = self._tensor_type(speaker_embedding).to(device=self.device, dtype=torch.float32)
        if not self._finite_latents(gpt_cond_latent, speaker_embedding):
            error = f'_builtin_latents() error: non-finite latents for {speaker}, cloning {voice} instead'
            print(error)
            return None
        return gpt_cond_latent, speaker_embedding

    def _char_limit(self)->int:
        char_limits = getattr(getattr(self.engine, 'tokenizer', None), 'char_limits', {})
        return char_limits.get(str(self.language_iso1).split('-')[0], 250)

    def _short_part(self, part:str)->str:
        # XTTS babbles after a one-word part ending with a period ("No." alone: up to 9 s of noise in the tests).
        # A part shorter than short_part_ratio of its language's char limit loses its end mark, a question mark stays
        stripped = re.sub(r'[\s.!…;:,。！、，]+$', '', part)
        if stripped and len(stripped) < max(3, round(self._char_limit() * default_engine_settings[TTS_ENGINES['XTTS']]['short_part_ratio'])):
            return stripped
        return part

    def _merge_short_parts(self, parts:list[str])->list[str]:
        # merge_short_parts languages (hi, ko) babble around any short part generated alone, end mark or not. A part
        # under merge_short_ratio of the char limit joins the next text part, else the previous one, over the [break]
        # and [pause] between them (their silence is lost) as long as both fit in the char limit
        settings = default_engine_settings[TTS_ENGINES['XTTS']]
        if str(self.language_iso1).split('-')[0] not in settings['merge_short_parts']:
            return parts
        limit = self._char_limit()
        gaps = {TTS_SML['break']['static'], TTS_SML['pause']['static']}

        def is_text(p:str)->bool:
            return any(c.isalnum() for c in p) and not SML_TAG_PATTERN.fullmatch(p.strip())

        def neighbour(i:int, step:int)->int|None:
            # the nearest text part with only [break], [pause] or blanks between
            j = i + step
            while 0 <= j < len(parts):
                if is_text(parts[j]):
                    return j
                if SML_TAG_PATTERN.fullmatch(parts[j].strip()) and re.sub(r'\s+', '', parts[j]).lower() not in gaps:
                    return None
                j += step
            return None

        merged = True
        while merged:
            merged = False
            for i, part in enumerate(parts):
                if not is_text(part) or len(part.strip()) >= limit * settings['merge_short_ratio']:
                    continue
                for j in (neighbour(i, 1), neighbour(i, -1)):
                    if j is None:
                        continue
                    a, b = sorted((i, j))
                    text = f'{parts[a].strip()} {parts[b].strip()}'
                    if len(text) <= limit:
                        parts = parts[:a] + [text] + parts[b + 1:]
                        merged = True
                        break
                if merged:
                    break
        return parts

    def convert(self, sentence_file:str, sentence:str, **kwargs)->tuple:
        try:
            import torch
            import numpy as np
            from lib.classes.tts_engines.common.audio import trim_audio, is_audio_data_valid
            if self.engine:
                sentence_parts = self._merge_short_parts(self._split_sentence_on_sml(sentence))
                self.params['block_voice'] = kwargs.get('block_voice', self.session['voice'])
                if self.params.get('inline_voice'):
                    self.params['current_voice'] = self.params['inline_voice']
                else:
                    self.params['current_voice'], error = self._set_voice(self.params['block_voice'])
                    if self.params['current_voice'] is None and error is not None:
                        return False, error
                self.audio_segments = []
                for part in sentence_parts:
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
                        trim_audio_buffer = 0.01
                        if part.endswith("'"):
                            part = part[:-1]
                        # Edited sentences bypass normalize_text(). Expand titles before XTTS
                        # turns the remaining periods into speech breaks.
                        if self.language == 'eng':
                            part = expand_english_abbreviations(part)
                        # the trim and the silence after the part below still follow its own end mark
                        text = self._short_part(part).replace('.', ' ;\n')
                        if self.params['current_voice'] is not None and self.params['current_voice'] in self.params['latent_embedding'].keys():
                            self.params['gpt_cond_latent'], self.params['speaker_embedding'] = self.params['latent_embedding'][self.params['current_voice']]
                        else:
                            msg = legends['msg_computing_latents']
                            print(msg)
                            builtin_latents = self._builtin_latents(self.params['current_voice'])
                            if builtin_latents is not None:
                                self.params['gpt_cond_latent'], self.params['speaker_embedding'] = builtin_latents
                            else:
                                self.params['gpt_cond_latent'], self.params['speaker_embedding'] = self.engine.get_conditioning_latents(audio_path=[self.params['current_voice']], load_sr=24000, sound_norm_refs=True)
                                # NaN latents make NaN logits at the GPT's first step: refused here, not cached, before
                                # the sampler turns them into a device-side assert (_finite_logits_guard())
                                if not self._finite_latents(self.params['gpt_cond_latent'], self.params['speaker_embedding']):
                                    error = legends['error_xtts_voice_latents'].format(engine=self.session['tts_engine'], voice=Path(self.params['current_voice']).stem)
                                    print(error)
                                    return False, error
                            self.params['latent_embedding'][self.params['current_voice']] = self.params['gpt_cond_latent'], self.params['speaker_embedding']
                        result = False
                        try:
                            with torch.inference_mode():
                                with torch.autocast(self.device, dtype=self.amp_dtype, enabled=(self.amp_dtype != torch.float32)):
                                    result = self.engine.inference(
                                        text=text,
                                        language=self.language_iso1,
                                        gpt_cond_latent=self.params['gpt_cond_latent'],
                                        speaker_embedding=self.params['speaker_embedding'],
                                        logits_processor=self._finite_logits_guard(),
                                        **self.fine_tuned_params
                                    )
                            if result:
                                audio_part = result.get('wav')
                                if audio_part is not None and len(audio_part) > 0:
                                    if torch.is_tensor(audio_part):
                                        audio_part = audio_part.detach().cpu()
                                    if not is_audio_data_valid(audio_part):
                                        error = 'audio_part not valid'
                                        return False, error
                                    part_tensor = self._tensor_type(audio_part).unsqueeze(0)
                                    if part_tensor.numel() == 0:
                                        error = 'part_tensor not valid'
                                        return False, error
                                    if part[-1].isalnum() or part[-1] == '—':
                                        part_tensor = trim_audio(part_tensor.squeeze(), self.params['samplerate'], 0.001, trim_audio_buffer).unsqueeze(0)
                                    self.audio_segments.append(part_tensor)
                                    if not re.search(r'\w$', part, flags=re.UNICODE) and part[-1] != '—':
                                        silence_time = int(np.random.uniform(0.3, 0.6) * 100) / 100
                                        self.audio_segments.append(torch.zeros(1, int(self.params['samplerate'] * silence_time)))
                                else:
                                    error = 'audio_part not valid'
                                    return False, error
                            else:
                                error = 'audio_part not valid'
                                return False, error
                        except IndexError as e:
                            self.cleanup_memory()
                            error = f'convert() error at {e} segment: {part}'
                            return False, error
                        except RuntimeError as e:
                            # degenerate GPT output (e.g., stop token emitted immediately for a
                            # very short part) makes F.interpolate fail with output size 0:
                            # "Input and output sizes should be greater than 0, but got input (W: 1)
                            # and output (W: 0)". Such a part carries no speech, so skip it
                            # instead of aborting the whole conversion.
                            if 'interpolate' in str(e).lower() or 'greater than 0' in str(e):
                                msg = f'{self.__class__.__name__}.convert(): skipped empty-synthesis part: {part[:80]!r} ({e})'
                                print(msg)
                                self.cleanup_memory()
                                continue
                            # free the failed part's tensors before returning False;
                            # core.py then unloads the engine via unload_tts_manager().
                            self.cleanup_memory()
                            return False, self.log_exception(f'{self.__class__.__name__}.convert() part loop', e)
                        except Exception as e:
                            # free the failed part's tensors before returning False;
                            # core.py then unloads the engine via unload_tts_manager().
                            self.cleanup_memory()
                            return False, self.log_exception(f'{self.__class__.__name__}.convert() part loop', e)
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
            self.cleanup_memory()
            self.audio_segments = []
            return False, self.log_exception(f'{self.__class__.__name__}.convert()',e)

    def create_vtt(self, all_sentences:list)->bool:
        if self._build_vtt_file(all_sentences):
            return True
        return False