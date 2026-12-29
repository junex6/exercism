import itertools
import unicodedata

_RTL_CLASSES = frozenset({
    "R",     # right-to-left
    "AL",    # arabic letter
    "RLE",   # explicit RTL embedding
    "RLO"    # explicit RTL override
})

_LTR_CLASSES = frozenset({
    "L",     # left-to-right
    "LRE",   # explicit LTR embedding
    "LRO"    # explicit LTR override
})

def _is_rtl(phrase: str) -> bool:
    for ch in phrase:
        # reading-direction category of a char
        cat = unicodedata.bidirectional(ch)
        if cat in _RTL_CLASSES:
            return True
        if cat in _LTR_CLASSES:
            return False
    return False
    
def truncate(phrase: str) -> str:
    # iterator of grapheme clusters
    graphemes = unicodedata.iter_graphemes(phrase)
    # [:5] on the iterator 
    truncated = itertools.islice(graphemes, 5)
    # convert into string
    strings = "".join(str(g) for g in truncated)
    if _is_rtl(phrase):
        return strings.lstrip()
    return strings.rstrip()
