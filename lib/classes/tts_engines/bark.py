from lib.classes.tts_engines.common.headers import *
from lib.classes.tts_engines.common.preset_loader import load_engine_presets
from lib.lang import legends

#sys.stderr = StdoutFilter(sys.stdout)

class Bark(TTSUtils, TTSRegistry, name='bark'):

    def __init__(self, session:DictProxy):
        try:
            self.session = session
            self.cache_dir = tts_dir
            self.speakers_path = None
            self.speaker = None
            self.tts_key = self.session['model_cache']
            self.resampler_cache = {}
            self.resampled_wav_cache = {}
            self.audio_segments = []
            self.models = load_engine_presets(self.session['tts_engine'])
            self.params = {}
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
            for required_key in ('repo', 'samplerate', 'voice'):
                if required_key not in model_cfg:
                    error = legends['error_fine_tuned_missing_key'].format(model=fine_tuned, key=required_key)
                    raise ValueError(error)
            self.params['samplerate'] = model_cfg['samplerate']
            self.model_path = model_cfg['repo']
            enough_vram = self.session['free_vram_gb'] > 4.0
            seed = 0
            #random.seed(seed)
            self.amp_dtype = self._apply_gpu_policy(enough_vram=enough_vram, seed=seed)
            self.xtts_speakers = self._load_xtts_builtin_list()
            self.device = devices['CUDA']['proc'] if self.session['device'] in [devices['CUDA']['proc'], devices['ROCM']['proc'], devices['JETSON']['proc']] else self.session['device']
            self.fine_tuned_params = {
                key.removeprefix('bark_'): cast_type(self.session[key])
                for key, cast_type in {
                    'bark_text_temp': float,
                    'bark_waveform_temp': float
                }.items()
                if self.session.get(key) is not None
            }
            self.engine = self.load_engine()
        except Exception as e:
            error = f'__init__() error: {e}'
            raise ValueError(error)
            
    ############ TO REMOVE ONCE COQUI-TTS FIXED ################
    def _patch_bark_attention(self, engine)->None:
        '''bark uses the nanoGPT attention: each block picks torch sdpa via a `flash`
        flag set at construction. on the jetson torch (2.4.x aarch64 wheel) that kernel
        returns NaN, which bark's own sampling loops turn into the same
        torch.multinomial() failure seen in tortoise. flip back to the manual masked
        softmax path. causal blocks only register their `bias` mask when the flag is
        already False, so the buffer has to be rebuilt here before flipping.
        '''
        import torch
        bark_model = engine.synthesizer.tts_model
        if getattr(bark_model, '_attention_patched', False):
            return
        for model_name in ('semantic_model', 'coarse_model', 'fine_model'):
            sub_model = getattr(bark_model, model_name, None)
            if sub_model is None:
                continue
            block_size = getattr(getattr(sub_model, 'config', None), 'block_size', 1024)
            for module in sub_model.modules():
                if getattr(module, 'flash', False) is not True:
                    continue
                if module.__class__.__name__ == 'CausalSelfAttention' and not hasattr(module, 'bias'):
                    mask = torch.tril(torch.ones(block_size, block_size)).view(1, 1, block_size, block_size)
                    module.register_buffer('bias', mask.to(next(module.parameters()).device))
                module.flash = False
        bark_model._attention_patched = True

    def _patch_bark_voice_gen(self, engine)->None:
        '''Two coqui bugs in bark's voice path:
        1. _generate_voice passes a CUDA tensor to transformers' EncodecFeatureExtractor.
        2. load_voice_file uses map_location='cpu' unconditionally, then torch.cat
           blows up against on-device encoded_text.
        Wrap both methods to keep tensors on bark_model.device throughout.
        '''
        bark_model = engine.synthesizer.tts_model
        if getattr(bark_model, '_voice_gen_patched', False):
            return
        # --- patch 1: _generate_voice (cpu-safe processor path) ---
        def _generate_voice_cpu_safe(speaker_wav):
            import torch
            import torchaudio
            from TTS.tts.layers.bark.hubert.hubert_manager import HubertManager
            from TTS.tts.layers.bark.hubert.kmeans_hubert import CustomHubert
            from TTS.tts.layers.bark.hubert.tokenizer import HubertTokenizer
            from lib.classes.tts_engines.common.mps_workarounds import mps_conv_limited
            audio, sr = torchaudio.load(speaker_wav)
            audio = torchaudio.transforms.Resample(sr, bark_model.config.sample_rate)(audio).to(bark_model.device)
            inputs = bark_model.processor(
                raw_audio=audio.squeeze(0).cpu(),
                sampling_rate=bark_model.config.sample_rate,
                return_tensors='pt'
            )
            input_values = inputs['input_values'].to(bark_model.device)
            padding_mask = inputs['padding_mask'].to(bark_model.device)
            codes = bark_model.encodec.encode(input_values, padding_mask, bark_model.encodec_bandwidth)[0][0, 0]
            hubert_manager = HubertManager()
            hubert_manager.make_sure_tokenizer_installed(model_path=bark_model.config.LOCAL_MODEL_PATHS['hubert_tokenizer'])
            # MPS on macOS < 15.1 refuses a convolution output over 65536 samples (mps_workarounds.py): HuBERT's resample
            # to 16 kHz and its feature extractor convolve over the whole clip, so it runs on CPU there
            hubert_device = torch.device('cpu') if bark_model.device.type == 'mps' and mps_conv_limited() else bark_model.device
            hubert_model = CustomHubert().to(hubert_device)
            tokenizer = HubertTokenizer.load_from_checkpoint(
                bark_model.config.LOCAL_MODEL_PATHS['hubert_tokenizer'],
                map_location=hubert_device
            )
            # Both are created fresh per call and default to train mode.
            hubert_model.eval()
            tokenizer.eval()
            with torch.inference_mode():
                semantic_vectors = hubert_model.forward(audio.to(hubert_device), input_sample_hz=bark_model.config.sample_rate)
            semantic_tokens = tokenizer.get_token(semantic_vectors).to(bark_model.device)
            return {
                'semantic_prompt': semantic_tokens,
                'coarse_prompt': codes[:2, :],
                'fine_prompt': codes
            }

        bark_model._generate_voice = _generate_voice_cpu_safe
        # --- patch 2: clone_voice/load_voice_file (migrate cached tensors to device) ---
        orig_clone_voice = bark_model.clone_voice
        def _clone_voice_on_device(speaker_wav, speaker_id=None, voice_dir=None, **kw):
            voice = orig_clone_voice(speaker_wav, speaker_id=speaker_id, voice_dir=voice_dir, **kw)
            import torch
            for k, v in list(voice.items()):
                if isinstance(v, torch.Tensor) and v.device != bark_model.device:
                    voice[k] = v.to(bark_model.device)
            return voice
        bark_model.clone_voice = _clone_voice_on_device
        bark_model._voice_gen_patched = True
    ##################################

    def load_engine(self)->Any:
        msg = legends['msg_loading_tts_model'].format(model=self.tts_key)
        print(msg)
        self.cleanup_memory()
        engine = loaded_tts.get(self.tts_key)
        if not engine:
            engine = self._load_api(self.tts_key, self.model_path, self.device)
            try:
                self._patch_bark_voice_gen(engine)
            except Exception as e:
                error = f'load_engine(): bark voice-gen patch failed: {e}'
                raise RuntimeError(error) from e
        if engine:
            try:
                self._patch_bark_attention(engine)
            except Exception as e:
                error = f'load_engine(): bark attention patch failed: {e}'
                raise RuntimeError(error) from e
            msg = legends['msg_tts_loaded'].format(model=self.tts_key)
            print(msg)
            return engine
        error = 'load_engine(): engine is None'
        raise RuntimeError(error)

    def convert(self, sentence_file:str, sentence:str, **kwargs)->tuple:
        try:
            import torch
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
                self.speaker = Path(self.params['current_voice']).stem if self.params['current_voice'] is not None else Path(self.models[self.session['fine_tuned']]['voice']).stem
                if self.speaker in default_engine_settings[self.session['tts_engine']]['voices'].keys():
                    bark_dir = default_engine_settings[self.session['tts_engine']]['speakers_path']
                else:
                    bark_dir = os.path.join(os.path.dirname(self.params['current_voice']), 'bark')
                pth_voice_dir = os.path.join(bark_dir, self.speaker)
                if not os.path.exists(pth_voice_dir):
                    os.makedirs(pth_voice_dir, exist_ok=True)
                self.engine.synthesizer.voice_dir = pth_voice_dir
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
                        if part.endswith("'"):
                            part = part[:-1]
                        '''
                            [laughter]
                            [laughs]
                            [sighs]
                            [music]
                            [gasps]
                            [clears throat]
                            — or … for hesitations
                            ♪ for song lyrics
                            CAPITALIZATION for emphasis of a word
                            [MAN] and [WOMAN] to bias Bark toward male and female speakers, respectively
                        '''
                        speaker_argument = {}
                        if (self.engine.speakers is not None and self.speaker not in self.engine.speakers) or self.engine.speakers is None:
                            bark_sr = self.engine.synthesizer.tts_model.config.sample_rate
                            voice_path = self.params['current_voice']
                            cache_key = (voice_path, bark_sr)
                            resampled_wav = self.resampled_wav_cache.get(cache_key)
                            if resampled_wav is None or not os.path.exists(resampled_wav):
                                resampled_wav = self._resample_wav(voice_path, bark_sr)
                                self.resampled_wav_cache[cache_key] = resampled_wav
                            speaker_argument['speaker_wav'] = resampled_wav
                        try:
                            with torch.inference_mode():
                                #with torch.autocast(self.device, dtype=self.amp_dtype, enabled=(self.amp_dtype != torch.float32)):
                                audio_part = self.engine.tts(
                                    text=part,
                                    speaker=self.speaker,
                                    voice_dir=pth_voice_dir,
                                    **speaker_argument,
                                    **self.fine_tuned_params
                                )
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
                                self.audio_segments.append(part_tensor)
                            else:
                                error = 'audio_part not valid'
                                return False, error
                        except IndexError as e:
                            self.cleanup_memory()
                            error = f'convert() error at {e} segment: {part}'
                            return False, error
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