import time

from typing import Any
from lib.classes.tts_registry import TTSRegistry

class TTSManager:

    def __init__(self, session:Any)->None:
        self.session = session
        engine_name = session.get("tts_engine")
        if engine_name is None:
            raise ValueError("session['tts_engine'] is missing")
        try:
            engine_cls = TTSRegistry.ENGINES[engine_name]
        except KeyError:
            raise ValueError(
                f"Invalid tts_engine '{engine_name}'. "
                f"Expected one of: {', '.join(TTSRegistry.ENGINES)}"
            )
        # a native crash while loading (no Python exception, no session in the report) then says what loaded and the RAM left
        from lib.classes.bug_reporter import bug_reporter
        from lib.classes.models_storage import disk_full, models_reclaim, models_used, size_text
        from lib.conf import tts_dir
        from lib.lang import legends
        bug_reporter.note(f"loading {engine_name} ({session.get('fine_tuned')}) on {session.get('device')}", ram=True)
        # a full models drive while the engine downloads its models (worker processes, coqui, piper: sizes unknown
        # beforehand): the least recently used models are removed and the engine loads again, its downloads resume, as
        # long as each round frees some space. Every folder the engine points to is stamped as used first, the ones a
        # failed load set too: never removed to make room for itself
        for attempt in range(8):
            since = time.time()
            engine = engine_cls.__new__(engine_cls)
            try:
                engine.__init__(session)
            except Exception as e:
                models_used(engine)
                if attempt == 7 or not disk_full(e, tts_dir):
                    raise
                freed = models_reclaim(since)
                if freed <= 0:
                    raise
                msg = legends['msg_models_evicted_reload'].format(size=size_text(freed))
                print(msg)
                continue
            models_used(engine)
            break
        self.engine = engine
        bug_reporter.note(f'{engine_name} loaded')
    
    def convert_sentence2audio(self, sentence_file:str, sentence:str, **kwargs)->tuple:
        # every engine convert() answers (success, error), core.py convert_chapters2audio() and the gradio sentence
        # preview unpack it. A bare bool stopped the whole conversion on "TypeError: cannot unpack non-iterable bool
        # object" instead of the engine's own alert (crash report e0b08007a274fa52, XTTS): the answer is made a pair
        # here, the one place both go through, and the engine that broke the contract is named in the console
        result = self.engine.convert(sentence_file, sentence, **kwargs)
        if isinstance(result, (tuple, list)) and len(result) == 2:
            return tuple(result)
        engine_name = self.session.get('tts_engine')
        msg = f'TTSManager.convert_sentence2audio(): {engine_name} convert() returned {type(result).__name__} {result!r:.80}, not (success, error)'
        print(msg)
        if result is True:
            return True, None
        error = f'{engine_name} could not convert: {sentence[:80]}'
        return False, error