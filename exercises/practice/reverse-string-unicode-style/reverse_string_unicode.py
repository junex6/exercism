import unicodedata

def reverse(text):
    # iterator of grapheme clusters
    graphemes = unicodedata.iter_graphemes(text)
    # turn iterator into a reversible list of strings
    strings = [str(g) for g in graphemes]
    return "".join(reversed(strings))

    # return text[::-1]
