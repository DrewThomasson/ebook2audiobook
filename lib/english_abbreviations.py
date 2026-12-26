import regex as re

from lib.conf_lang import abbreviations_mapping


_TITLES = {key.lower(): abbreviations_mapping['eng'][key] for key in ('Mr.', 'Mrs.', 'Dr.', 'St.')}
_STREETS = {'dr.': 'Drive', 'st.': 'Street'}
_DIRECTIONS = {'N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'}
_LOCATIONS = {'along', 'at', 'by', 'down', 'from', 'near', 'off', 'on', 'onto', 'past', 'to', 'toward', 'up'}
_OPEN = "“‘\"'(["
_CLOSE = "”’\"')]}»"
_MARKS = '.,:;!?…'
_ABBR = re.compile(
    rf"([{re.escape(_OPEN)}]*)(Mrs?|Dr|St)\.([{re.escape(_CLOSE + _MARKS)}]*)", re.IGNORECASE
)


_NAME_GROUP = re.compile(
    r'\b(?:Mister|Missus|Doctor|Saint)(?:\s+(?:and|or)\s+(?:Mister|Missus|Doctor))?\s+\p{Lu}\S*'
    r'|\b\p{Lu}\S*\s+(?:Street|Drive)\b'
)


def english_word_boundary(text:str, cut:int)->int:
    # A length limit may fall between a title and its name or inside a street name.
    for match in _NAME_GROUP.finditer(text):
        if match.start() >= cut:
            break
        if match.end() > cut and match.start() and text[match.start() - 1].isspace():
            return match.start() - 1
    return cut


def _name_word(word:str)->bool:
    word = word.lstrip(_OPEN)
    return word != 'I' and (word[:1].isupper() or word[:1].isdigit()) and word[-1:].isalnum()


def _in_address(words:list[str], index:int)->bool:
    # A house number or location cue distinguishes "on Oak Dr. Call" from "Then Dr. Call".
    for pos in range(index - 1, -1, -1):
        word = words[pos].lstrip(_OPEN)
        if word[:1].isdigit() or (pos < index - 1 and word.lower() in _LOCATIONS):
            return True
        if not _name_word(word) and word.lower() != 'st.':
            break
    return False


def expand_english_abbreviations(text:str)->str:
    """Expand titles and street suffixes, keeping periods that end sentences."""
    if not _ABBR.search(text):
        return text
    parts = re.split(r'(\s+)', text)
    words = parts[::2]
    if not words[-1]:
        words.pop()
    for index, word in enumerate(words):
        match = _ABBR.fullmatch(word)
        if not match:
            continue
        opening, abbreviation, trailing = match.groups()
        key = abbreviation.lower() + '.'
        following = words[index + 1] if index + 1 < len(words) else ''
        next_word = following.lstrip(_OPEN)
        capital = next_word[:1].isupper()
        if (key in _STREETS and index and _name_word(words[index - 1])
                and (not capital or _in_address(words, index))):
            direction = next_word.rstrip(_CLOSE + _MARKS) in _DIRECTIONS
            stop = not trailing.lstrip(_CLOSE) and not direction and (
                not following or capital or next_word[:1].isdigit()
            )
            parts[2 * index] = opening + _STREETS[key] + ('.' if stop else '') + trailing
        else:
            # Older imports expanded Mrs. to Misses before the first title was edited.
            if (key == 'mr.' and following.lower() in {'and', 'or'} and index + 3 < len(words)
                    and words[index + 2].lower() == 'misses' and words[index + 3].lstrip(_OPEN)[:1].isupper()):
                parts[2 * (index + 2)] = _TITLES['mrs.']
            stop = not trailing.lstrip(_CLOSE) and (not following or next_word[:1].isdigit())
            parts[2 * index] = opening + _TITLES[key] + ('.' if stop else '') + trailing
    return ''.join(parts)
