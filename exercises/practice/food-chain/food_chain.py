ANIMAL = {
    1: "fly",
    2: "spider",
    3: "bird",
    4: "cat",
    5: "dog",
    6: "goat",
    7: "cow",
    8: "horse"
}

REACTIONS = {
    2: "It wriggled and jiggled and tickled inside her.",
    3: "How absurd to swallow a bird!",
    4: "Imagine that, to swallow a cat!",
    5: "What a hog, to swallow a dog!",
    6: "Just opened her throat and swallowed a goat!",
    7: "I don't know how she swallowed a cow!",
}

SPIDER_CLAUSE = " that wriggled and jiggled and tickled inside her."
FLY_ENDING = "I don't know why she swallowed the fly. Perhaps she'll die."
HORSE_ENDING = "She's dead, of course!"

def _verse(n):
    lines = [f"I know an old lady who swallowed a {ANIMAL[n]}."]

    if n in REACTIONS:
        lines.append(REACTIONS[n])

    if 1 < n < 8:
        for i in range(n, 1, -1):
            suffix = SPIDER_CLAUSE if i == 3 else "."
            lines.append(f"She swallowed the {ANIMAL[i]} to catch the {ANIMAL[i-1]}{suffix}")

    lines.append(HORSE_ENDING if n == 8 else FLY_ENDING)

    return lines
    
def recite(start_verse, end_verse):
    verses = []
    for n in range(start_verse, end_verse+1):
        if verses:
            verses.append("")
        verses.extend(_verse(n))
    return verses
        
