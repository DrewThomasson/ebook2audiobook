import regex as re
import unicodedata

from typing import Optional
from lib.conf_lang import abbreviations_mapping, punctuation_split_hard_set, punctuation_list_set, chars_remove, emojis_list, language_math_phonemes, language_number_words, number_abbr_lookahead

class NonTextFilter:

    '''Strip non-prose content (math, code, equations, chem formulas, urls, emoji)
    while preserving prose, numbers, dates, currencies, SML tags, and math
    symbols covered by language_math_phonemes (so the vocalizer can speak them).
    Language-agnostic via conf_lang tables — covers Latin, Cyrillic, Arabic, CJK,
    Indic, Ethiopic, Tibetan, Khmer, Thai, Hebrew, Lao scripts. Works for all
    supported languages: math symbols are preserved using the global union of
    language_math_phonemes, then vocalized per-language (or via fallback) by
    math2words downstream.
    Stateless during filter(); safe to share across threads/processes.
    '''

    _NO_SPACE_LANGS = frozenset({'zho', 'yue', 'hak', 'nan', 'nxq', 'jpn', 'kor', 'tha', 'lao', 'mya', 'khm', 'bod'})

    _NO_SPACE_RANGES = [
        (0x0E00, 0x0E7F),    # Thai
        (0x0E80, 0x0EFF),    # Lao
        (0x1000, 0x109F),    # Myanmar
        (0x1780, 0x17FF),    # Khmer
        (0x0F00, 0x0FFF),    # Tibetan
        (0x4E00, 0x9FFF),    # CJK unified
        (0x3040, 0x309F),    # Hiragana
        (0x30A0, 0x30FF),    # Katakana
        (0xAC00, 0xD7AF),    # Hangul
    ]

    _MATH_UNICODE_RANGES = [
        (0x2070, 0x209F),    # super/subscripts
        (0x2100, 0x214F),    # letterlike (ℝ, ℕ, ℏ, …)
        (0x2190, 0x21FF),    # arrows
        (0x2200, 0x22FF),    # math operators (∑, ∫, ∀, …)
        (0x2300, 0x23FF),    # misc technical
        (0x25A0, 0x25FF),    # geometric shapes
        (0x27C0, 0x27EF),    # misc math A
        (0x2900, 0x297F),    # supplemental arrows
        (0x2980, 0x29FF),    # misc math B
        (0x2A00, 0x2AFF),    # supplemental math operators
        (0x1D400, 0x1D7FF),  # math alphanumerics (𝐀, 𝛼, …)
    ]

    # Global union of single-char math symbols any language can vocalize.
    # Built once at import; identical for every language. math2words decides
    # the actual pronunciation per-language (with eng fallback for unsupported).
    _MATH_KEEP = frozenset(
        k for d in language_math_phonemes.values() for k in d
        if len(k) == 1 and not k.isalnum()
    )

    _SENT_TERMINATORS = ''.join(re.escape(c) for c in punctuation_split_hard_set)
    # never between a digit and a digit, an ordinal indicator or a lowercase letter: 3.5, 1.2.3 or 12.03.2024 were cut into
    # fragments, the short ones dropped (2.718 -> 2.), and 1.º, 1.ª, 1.er, 1.os into "1. º". Nor in n.º, n.°, n.os (número)
    _SENT_SPLIT = re.compile(
        rf'(?<=[{_SENT_TERMINATORS}])\s+'
        rf'|(?<=[{_SENT_TERMINATORS}])(?!(?<=\d[{_SENT_TERMINATORS}])[\dºª\p{{Ll}}]|[ºª°]|(?<=(?<!\p{{L}})[Nn]\.)os(?!\p{{L}}))(?=\S)'
    )

    # № is the number abbreviation (№ 7), read as a word by numero2words: never a symbol to strip, nor the ones
    # abbreviations2words reads (㈱, 〒)
    _TEXT_PUNCT = frozenset(
        punctuation_list_set | {'\'', '-', '/', '%', '$', '&', '№'} | {k for abbrs in abbreviations_mapping.values() for k in abbrs if len(k) == 1}
    )

    # quotation and title marks, left out of the text density: around one or two characters (“是。”, 「え？」, 《家》。) they
    # weighed more than the words and the sentence was dropped as non-prose. " and « » are already in _TEXT_PUNCT
    _QUOTE_MARKS = frozenset('“”„‟‘’‚‛「」『』｢｣〝〞〟﹁﹂﹃﹄《》〈〉')

    _CHARS_REMOVE_RE = re.compile('[' + re.escape(''.join(chars_remove)) + ']')
    _EMOJI_RE        = re.compile('[' + ''.join(emojis_list) + ']')

    _SPECIAL_CATEGORIES = frozenset({
        'So',    # Symbol, other (☆, ♠, ☢, ⚛, …)
        'Sm',    # Symbol, math (∑, ∫, ∇, …)
        'Sk',    # Symbol, modifier (˄, ˅, ˆ, …)
        'Sc',    # Symbol, currency
        'Co',    # Private use area
        'Cn',    # Unassigned
        'Cf',    # Format chars (ZWJ, ZWNJ, BOM)
    })
    _KEEP_CURRENCY = frozenset('$€£¥₹₽¢₩₪')

    _LATEX_BLOCK = re.compile(
        r'\\begin\{(equation|align|math|displaymath|gather|multline|array|matrix)\*?\}'
        r'.*?\\end\{\1\*?\}',
        re.DOTALL,
    )
    # '$' is also a price sign and a block reaches the filter as one line: a pair of '$' is only math with tight
    # delimiters (pandoc's rule), a math-looking body (_strip_latex) and a bounded length, which caps what a wrong
    # match can remove. In doubt the text stays and is spoken.
    _LATEX_INLINE  = re.compile(
        r'(?<![\\$])\$\$(?!\$)(?P<display>(?:\\.|[^$\\]){1,1000}?)\$\$(?!\$)'
        r'|(?<![\\$A-Za-z0-9])\$(?![\s$])(?P<inline>(?:\\.|[^$\\\n]){1,200}?)(?<!\s)\$(?![$A-Za-z0-9])'
        r'|\\\(.*?\\\)|\\\[.*?\\\]',
        re.DOTALL,
    )
    _LATEX_MARKUP   = re.compile(r'[\\^{}]')  # not '=' or '_': ordinary text has them too
    _MATH_VARIABLE  = re.compile(r'[A-Za-z\u0370-\u03FF]')
    _CODE_FENCE    = re.compile(r'```.*?```|~~~.*?~~~', re.DOTALL)
    _CODE_INLINE   = re.compile(r'`[^`\n]+`')
    _URL           = re.compile(r'https?://\S+|www\.\S+|ftp://\S+')
    _FILE_PATH     = re.compile(r'(?:[A-Za-z]:\\|(?<=\s)/)[\w./\\-]{3,}')
    _CHEM_EQUATION = re.compile(
        r'\b\d*[A-Z][a-z]?\d*(?:\s*[+\-]\s*\d*[A-Z][a-z]?\d*)*'
        r'\s*(?:->|→|⇌|↔)\s*'
        r'\d*[A-Z][a-z]?\d*(?:\s*[+\-]\s*\d*[A-Z][a-z]?\d*)*'
    )
    # an SML placeholder is never an operand: 'SMLZZ0ZZSML > Marty' took the [break] and the word with it
    _EQ_OPERAND = r'(?:\b(?!SMLZZ\d+ZZSML)[A-Za-z]\w*|\d+(?:\.\d+)?)'
    # both sides whole (a + b = c), or 2 + 2 = 4 lost its "2 = 4" and left "2 +". See _strip_equation()
    _BARE_EQUATION = re.compile(
        rf'{_EQ_OPERAND}(?:\s*[+\-*/^]\s*{_EQ_OPERAND})*'
        r'(?:\s*[\(\)])?'
        r'\s*[=≠≈≤≥<>]+\s*'
        rf'{_EQ_OPERAND}(?:\s*[+\-*/^]\s*{_EQ_OPERAND})*'
    )
    # an operator between two numbers (2 + 2, 5 > 3) is spoken by math2words: it counts as text in _filter_sentences()
    _NUMERIC_OPERATOR = re.compile(r'(?<=\d\s*)[+*^=≠≈≤≥<>×÷±](?=\s*\d)')
    # a degree sign after a number is spoken too (degrees): It is 30 °C (86 °F). was dropped as non-prose, ° and the
    # parentheses not counting as text
    _DEGREE_SIGN = re.compile(r'(?<=\d[ \u00A0]?)°')
    # '>' opening a paragraph quotes a message or an email (> Marty, I have bad news.): drop it, never say "greater than"
    _QUOTE_MARKER = re.compile(r'(?:^|(?<=\n)|(?<=SMLZZ\d+ZZSML))[ \t]*>+(?=\s)')
    _PLACEHOLDER_RE = re.compile(r'SMLZZ(\d+)ZZSML')

    def __init__(
        self,
        alpha_ratio:float = 0.75,
        min_words:int = 2,
        aggressive:bool = True,
        sml_pattern:Optional[re.Pattern] = None,
        lang:Optional[str] = None,
    )->None:
        '''
        alpha_ratio : min text-like density per sentence (0..1)
        min_words   : drop sentences with fewer alnum words (or chars*2 in
                      no-space scripts) than this, unless they hold a letter
                      and a hard punctuation (Ten? 你好。)
        aggressive  : also strip bare equations like 'x = y + 3'
        sml_pattern : compiled re.Pattern matching SML tags to preserve
        lang        : ISO-639-3 code, used for no-space-script handling and
                      the number and page abbreviations (see _split_sentences()).
                      Math symbol preservation is global (see _MATH_KEEP).
        '''
        self.alpha_ratio = alpha_ratio
        self.min_words   = min_words
        self.aggressive  = aggressive
        self.sml_pattern = sml_pattern
        self.lang        = lang
        self._no_space   = lang in self._NO_SPACE_LANGS if lang else None
        # the abbreviations read before a number by numero2words and page2words (No. 5, Nr. 6, p. 5, S. 7)
        number_words = language_number_words.get(lang, {}) if lang else {}
        number_abbrs = [
            number_words[f'{k}_abbr'] + number_abbr_lookahead for kind in ('number', 'page') if number_words.get(kind)
            for k in (kind, f'{kind}s') if number_words.get(f'{k}_abbr')
        ]
        # and by abbreviations2words (Kap. 5., Bd. 2., д. 5.)
        number_abbrs += [re.escape(k) + number_abbr_lookahead for k in abbreviations_mapping.get(lang, {}) if k.endswith('.')]
        self._number_abbr_re = (
            re.compile(r'(?<![\p{L}\p{M}\p{N}])(?:' + '|'.join(number_abbrs) + r')')
            if number_abbrs else None
        )

    def filter(self, text:str)->str:
        if not text:
            return ''

        tags:list = []
        if self.sml_pattern is not None:
            text = self._protect_tags(text, tags)

        text = self._QUOTE_MARKER.sub('', text)
        text = self._LATEX_BLOCK.sub(' ', text)
        text = self._CODE_FENCE.sub(' ', text)
        text = self._LATEX_INLINE.sub(self._strip_latex, text)
        text = self._CODE_INLINE.sub(' ', text)
        text = self._URL.sub(' ', text)
        text = self._FILE_PATH.sub(' ', text)
        text = self._CHEM_EQUATION.sub(' ', text)
        if self.aggressive:
            text = self._BARE_EQUATION.sub(self._strip_equation, text)
        text = self._strip_unicode_math(text)
        text = self._EMOJI_RE.sub(' ', text)
        text = self._CHARS_REMOVE_RE.sub(' ', text)
        text = self._strip_special_chars(text)
        text = self._filter_sentences(text)

        if self.sml_pattern is not None:
            text = self._restore_tags(text, tags)
        return re.sub(r'\s+', ' ', text).strip()

    __call__ = filter

    def filter_many(self, texts:list)->list:
        return [self.filter(t) for t in texts]

    def _protect_tags(self, text:str, store:list)->str:
        def repl(m:re.Match)->str:
            idx = len(store)
            store.append(m.group(0))
            return f'SMLZZ{idx}ZZSML'
        return self.sml_pattern.sub(repl, text)

    def _restore_tags(self, text:str, store:list)->str:
        return self._PLACEHOLDER_RE.sub(lambda m: store[int(m.group(1))], text)

    def _strip_latex(self, m:re.Match)->str:
        body = m.group('display') or m.group('inline')
        # no body: \(...\) or \[...\], which are never prices
        if body is None or self._LATEX_MARKUP.search(body):
            return ' '
        # formulas without markup, like $x + y$: single letter variables only, never two letters in a row
        letters = re.findall(r'\p{L}', body)
        if letters and not re.search(r'\p{L}{2}', body) and all(self._MATH_VARIABLE.match(c) for c in letters):
            return ' '
        return m.group(0)

    def _strip_equation(self, m:re.Match)->str:
        # a letter variable (x = y + 3) is not prose, numbers only (2 + 2 = 4, 5 > 3) is arithmetic math2words speaks
        return ' ' if re.search(r'\p{L}', m.group(0)) else m.group(0)

    def _strip_unicode_math(self, s:str)->str:
        ranges = self._MATH_UNICODE_RANGES
        keep   = self._MATH_KEEP
        punct  = self._TEXT_PUNCT
        # № sits in the letterlike block with ℝ and ℏ, it is prose (_TEXT_PUNCT)
        return ''.join(
            ch for ch in s
            if ch in keep or ch in punct or not any(lo <= ord(ch) <= hi for lo, hi in ranges)
        )

    def _strip_special_chars(self, s:str)->str:
        keep_punct    = self._TEXT_PUNCT
        keep_currency = self._KEEP_CURRENCY
        keep_math     = self._MATH_KEEP
        bad_cats      = self._SPECIAL_CATEGORIES
        out:list = []
        for ch in s:
            if (ch.isspace() or ch.isalnum()
                    or ch in keep_punct
                    or ch in keep_currency
                    or ch in keep_math):
                out.append(ch)
                continue
            if unicodedata.category(ch) in bad_cats:
                out.append(' ')
            else:
                out.append(ch)
        return ''.join(out)

    @staticmethod
    def _is_mark(ch:str)->bool:
        # Mn/Mc/Me: combining vowel signs, viramas, nukta, anusvara, etc.
        # In abugida scripts (Devanagari, Bengali, Telugu, Tamil, Gujarati,
        # Kannada, …) these are integral letters of a syllable, not noise,
        # so they must count as prose in the text-density ratio.
        return unicodedata.category(ch)[0] == 'M'

    def _detect_no_space(self, s:str)->bool:
        ranges = self._NO_SPACE_RANGES
        sample = [c for c in s if not c.isspace() and not c.isascii()][:30]
        if not sample:
            return False
        hits = sum(
            1 for c in sample
            if any(lo <= ord(c) <= hi for lo, hi in ranges)
        )
        return hits / len(sample) > 0.5

    def _split_sentences(self, text:str)->list:
        # a number or page abbreviation never ends a sentence (Nr. 6., No. 5., the Nos. 3–4., See p. 5.): its number,
        # cut off alone, was dropped as a lone digit and numero2words or page2words read "Nr." or "p." without it
        if self._number_abbr_re is None:
            return self._SENT_SPLIT.split(text)
        abbr_ends = {m.end() for m in self._number_abbr_re.finditer(text)}
        if not abbr_ends:
            return self._SENT_SPLIT.split(text)
        parts:list = []
        start = 0
        for m in self._SENT_SPLIT.finditer(text):
            if m.start() in abbr_ends:
                continue
            parts.append(text[start:m.start()])
            start = m.end()
        parts.append(text[start:])
        return parts

    def _filter_sentences(self, text:str)->str:
        kept:list = []
        punct = self._TEXT_PUNCT
        hard = punctuation_split_hard_set
        no_space = (
            self._no_space if self._no_space is not None
            else self._detect_no_space(text)
        )
        for sent in self._split_sentences(text):
            s = sent.strip() if sent else ''
            if not s:
                continue
            has_letter = any(c.isalpha() for c in s)
            # a fragment without a letter (”?, ”—) keeps its marks in the density: still a stray one
            marks = self._QUOTE_MARKS if has_letter else ()
            non_space = [c for c in s if not c.isspace() and c not in marks]
            if not non_space:
                continue
            text_chars = sum(
                1 for c in non_space
                if c.isalpha() or c.isdigit() or c in punct
                or self._is_mark(c)
            ) + sum(1 for m in self._NUMERIC_OPERATOR.finditer(s) if m.group() not in punct) + sum(
                1 for _ in self._DEGREE_SIGN.finditer(s)
            )
            if text_chars / len(non_space) < self.alpha_ratio:
                continue
            if no_space:
                if not any(c.isalnum() for c in s):
                    continue
                if sum(1 for c in s
                       if c.isalnum() or self._is_mark(c)) < self.min_words * 2:
                    # a short sentence is spoken like the single word below (你好。, はい。, 네.): only the ones without a
                    # letter (lone digits, stray symbols) or without sentence-ending punctuation are noise
                    if not (has_letter and any(c in hard for c in s)):
                        continue
            else:
                words = [w for w in re.split(r'\s+', s) if any(c.isalnum() for c in w)]
                # SML placeholders (SMLZZ0ZZSML…) are not prose words, several in a row neither: a chapter ending with
                # [/voice][break] lost both, and the next ones were read with the voice left open
                real_words = [w for w in words if any(c.isalnum() for c in self._PLACEHOLDER_RE.sub('', w))]
                if not real_words:
                    # fragment holds only SML tags — keep it so tags survive
                    kept.append(s)
                    continue
                if len(real_words) < self.min_words:
                    # FIX: a single alphabetic word carrying sentence-ending
                    # punctuation ("Ten?", "Really?!?", "Well...") is a valid
                    # spoken interjection, not noise. Real noise (lone digits,
                    # stray symbols) contains no letters at all.
                    if not (
                        any(c.isalpha() for c in real_words[0])
                        and any(c in hard for c in s)
                    ):
                        continue
            kept.append(s)
        return ' '.join(kept)
