import gc
import sys
import regex as re
import torch

from typing import Optional, Callable
from tqdm import tqdm
from lib.lang import legends
from lib.conf import devices
from lib.conf_models import TTS_SML, SML_TAG_PATTERN
from lib.conf_lang import punctuation_split_hard_set
from lib.conf_emotion import emotion_classifier_repo, emotion_hypothesis_template, emotion_labels, emotion_neutral_value, emotion_min_score, emotion_tag_strength, emotion_min_letters, emotion_max_quote_chars, emotion_context_chars, emotion_batch_size

# a quote never crosses a paragraph: each paragraph is tagged on its own. „…“ / „…” (German, Polish…), »…« (German) and
# ‹…› are listed before the marks they reuse so their own pairing wins
quote_pattern = re.compile(r'„[^„“”\n]+[“”]|“[^“”\n]+”|«[^«»\n]+»|»[^«»\n]+«|‹[^‹›\n]+›|「[^「」\n]+」|『[^『』\n]+』|"[^"\n]+"')
# dialogue opened by a dash at the start of the paragraph (Spanish, French, Russian, Polish…): — Hola —dijo Juan—. ¿Qué tal?
dash_lead_pattern = re.compile(r'^\s*(?:[—―]|–(?=\s))')
dash_inner_pattern = re.compile(r'[—―]|(?<=\s)–|–(?=\s)')
# the marks normalize_text() switches to " and then drops, adding a comma where a word touches them: kept as is around
# a tag, they would no longer touch the word, so the comma is added here instead
comma_marks = set('“”«»„"')
# where the narration of a quote ends: a sentence end, but not the dashes that open and close a dash dialogue's narration
context_stops = punctuation_split_hard_set - {'—'}

class EmotionTagger:

    def __init__(self, tts_engine:str, device:str='cpu', progress_bar:Optional[Callable]=None)->None:
        self.tts_engine = tts_engine
        self.device = str(device or 'cpu').lower()
        self.progress_bar = progress_bar
        self.classifier = None
        # set by core.filter_blocks() when the classifier could not load or run: the rest of the book goes untagged
        self.failed = False
        self.stats = {'quotes': 0, 'tagged': 0, 'emotions': {}}
        # the labels whose tag value this engine's _convert_sml() reads; neutral is always offered (it means no tag)
        sml = TTS_SML['emotion']
        names = set(sml['values']) | set(sml.get('engine_values', {}).get(tts_engine, []))
        mapping = set(sml.get('map', {})) | set(sml.get('engine_map', {}).get(tts_engine, {}))
        self.labels = {label: value for label, value in emotion_labels.items() if value == emotion_neutral_value or value in names or value in mapping or value in sml.get('aliases', {})}

    def load(self)->bool:
        if self.classifier is not None:
            return True
        from transformers import pipeline
        # CUDA (ROCm and Jetson are CUDA to torch) when the conversion runs there, else the CPU like the interludes'
        # classifier: about 1.1 GB of RAM, a few minutes for a whole novel
        gpu = self.device in (devices['CUDA']['proc'], devices['ROCM']['proc'], devices['JETSON']['proc']) and torch.cuda.is_available()
        msg = legends['msg_auto_emotion_loading'].format(model=emotion_classifier_repo, device='cuda' if gpu else 'cpu')
        print(msg)
        if self.progress_bar is not None:
            self.progress_bar(0.0, desc=msg)
        self.classifier = pipeline(
            'zero-shot-classification',
            model=emotion_classifier_repo,
            device=0 if gpu else -1,
            dtype=torch.float32,
            trust_remote_code=False
        )
        return True

    def unload(self)->None:
        self.classifier = None
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    @staticmethod
    def _letters(text:str)->int:
        return sum(1 for c in text if c.isalpha())

    def _dialogue_spans(self, paragraph:str)->list[tuple[int, int, bool]]:
        # (start, end, is_quote) of each spoken part, quote marks included
        spans = []
        if dash_lead_pattern.match(paragraph):
            first = dash_lead_pattern.match(paragraph).end()
            cuts = [first] + [m.start() for m in dash_inner_pattern.finditer(paragraph, first)] + [len(paragraph)]
            # the dashes alternate speech and narration: — speech —said he— speech
            for k in range(0, len(cuts) - 1, 2):
                start = cuts[k] if k == 0 else cuts[k] + 1
                end = cuts[k + 1]
                # —dijo Juan—. ¡Eres increíble!: the narration's closing punctuation is not part of the speech
                while start < end and (paragraph[start].isspace() or paragraph[start] in '.,;:'):
                    start += 1
                while end > start and paragraph[end - 1].isspace():
                    end -= 1
                if end > start:
                    spans.append((start, end, False))
        else:
            for m in quote_pattern.finditer(paragraph):
                spans.append((m.start(), m.end(), True))
        return [s for s in spans if emotion_min_letters <= self._letters(paragraph[s[0]:s[1]]) and s[1] - s[0] <= emotion_max_quote_chars and not SML_TAG_PATTERN.search(paragraph[s[0]:s[1]])]

    @staticmethod
    def _pieces(text:str)->list[tuple[int, int]]:
        # the quote cut where a sentence ends inside it, so each sentence get_sentences() makes later opens and closes its
        # own tag: a sentence converted again alone (resume, audiobook editor) keeps its emotion
        pieces = []
        start = 0
        i = 0
        n = len(text)
        while i < n:
            if text[i] in punctuation_split_hard_set:
                j = i
                while j + 1 < n and text[j + 1] in punctuation_split_hard_set:
                    j += 1
                k = j + 1
                while k < n and text[k].isspace():
                    k += 1
                # a cut needs a space after the punctuation, except after a full width one (。！？) which has none
                if k < n and (k > j + 1 or text[j] in '。！？') and any(c.isalpha() for c in text[k:]):
                    if any(c.isalpha() for c in text[start:j + 1]):
                        pieces.append((start, j + 1))
                        start = k
                i = k
                continue
            i += 1
        pieces.append((start, n))
        return pieces

    def _premise(self, paragraph:str, start:int, end:int, prev_end:int, next_start:int)->str:
        # the quote with its own narration only: the sentence it sits in, never past the quotes around it. A wider window
        # mixes the next speaker's anger into this one's joy and neither passes emotion_min_score
        left = max(prev_end, start - emotion_context_chars)
        for i in range(start - 1, left - 1, -1):
            if paragraph[i] in context_stops:
                left = i + 1
                break
        right = min(next_start, end + emotion_context_chars)
        for i in range(end, right):
            if paragraph[i] in context_stops:
                right = i + 1
                break
        return ' '.join(paragraph[left:right].split())

    def _classify(self, premises:list[str])->list[tuple[str, float]]:
        labels = list(self.labels.keys())
        results = []
        bar = tqdm(total=len(premises), desc='Auto Emotion', unit='line', file=sys.stdout, dynamic_ncols=True, leave=False)
        try:
            for k in range(0, len(premises), emotion_batch_size):
                batch = premises[k:k + emotion_batch_size]
                out = self.classifier(batch, labels, hypothesis_template=emotion_hypothesis_template, multi_label=False, batch_size=emotion_batch_size)
                out = out if isinstance(out, list) else [out]
                results.extend((self.labels[r['labels'][0]], float(r['scores'][0])) for r in out)
                bar.update(len(batch))
                if self.progress_bar is not None:
                    self.progress_bar(min(1.0, (k + len(batch)) / len(premises)), desc=f'Auto Emotion ({k + len(batch)}/{len(premises)})')
        finally:
            bar.close()
        return results

    def tag_paragraphs(self, paragraphs:list[str])->list[str]:
        # paragraphs: one chapter's text items before they are joined (core.filter_blocks()). Returns them with
        # [emotion:value=weight]...[/emotion] around each spoken part the classifier is sure about
        jobs = []
        for p_idx, paragraph in enumerate(paragraphs):
            if not isinstance(paragraph, str) or not paragraph.strip():
                continue
            # a paragraph already carrying a paired tag (the author's [voice:...] or [emotion:...]) is left as written:
            # a tag inserted in it could cross the existing one and break normalize_sml_tags()
            if any(TTS_SML.get(m.group('tag'), {}).get('paired') for m in SML_TAG_PATTERN.finditer(paragraph)):
                continue
            spans = self._dialogue_spans(paragraph)
            for k, (start, end, is_quote) in enumerate(spans):
                prev_end = spans[k - 1][1] if k > 0 else 0
                next_start = spans[k + 1][0] if k + 1 < len(spans) else len(paragraph)
                jobs.append((p_idx, start, end, is_quote, self._premise(paragraph, start, end, prev_end, next_start)))
        if not jobs:
            return paragraphs
        self.load()
        results = self._classify([job[4] for job in jobs])
        self.stats['quotes'] += len(jobs)
        edits = {}
        for (p_idx, start, end, is_quote, _), (value, score) in zip(jobs, results):
            if value == emotion_neutral_value or score < emotion_min_score:
                continue
            weight = round(min(1.0, score * emotion_tag_strength), 2)
            edits.setdefault(p_idx, []).append((start, end, is_quote, value, weight))
            self.stats['tagged'] += 1
            self.stats['emotions'][value] = self.stats['emotions'].get(value, 0) + 1
        tagged = list(paragraphs)
        for p_idx, spans in edits.items():
            paragraph = paragraphs[p_idx]
            # right to left: the offsets of the spans still to do stay valid
            for start, end, is_quote, value, weight in sorted(spans, reverse=True):
                text = paragraph[start:end]
                open_tag = f'[emotion:{value}={weight:g}]'
                close_tag = '[/emotion]'
                after = paragraph[end:]
                before = paragraph[:start]
                if is_quote and text[-1] in comma_marks and text[-2:-1].isalnum() and after.lstrip()[:1].isalnum():
                    # "Hello" he said -> "Hello," he said, the comma normalize_text() would have added
                    text = text[:-1] + ',' + text[-1]
                if is_quote and text[0] in comma_marks and before.rstrip()[-1:].isalnum():
                    before = before.rstrip() + ', '
                pieces = self._pieces(text)
                body = ''
                last = 0
                for p_start, p_end in pieces:
                    body += text[last:p_start]
                    piece = text[p_start:p_end]
                    body += f'{open_tag}{piece}{close_tag}' if any(c.isalpha() for c in piece) else piece
                    last = p_end
                body += text[last:]
                paragraph = before + body + after
            tagged[p_idx] = paragraph
        return tagged

    def summary(self)->str:
        emotions = ', '.join(f'{k} {v}' for k, v in sorted(self.stats['emotions'].items(), key=lambda i: -i[1])) or '-'
        return legends['msg_auto_emotion_done'].format(tagged=self.stats['tagged'], quotes=self.stats['quotes'], emotions=emotions)
