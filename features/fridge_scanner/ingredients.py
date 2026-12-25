"""Tidy up the names a vision model returns so the planner gets a clean list."""
import re

SYNONYMS = {
    "capsicum": "bell pepper",
    "courgette": "zucchini",
    "aubergine": "eggplant",
    "coriander": "cilantro",
    "spring onion": "scallion",
}


def _singular(word: str) -> str:
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith("oes"):
        return word[:-2]
    if word.endswith("s") and not word.endswith(("ss", "us")) and len(word) > 3:
        return word[:-1]
    return word


def normalise(name: str) -> str:
    cleaned = re.sub(r"[^a-z\s]", " ", name.lower())
    words = [w for w in cleaned.split() if w]
    if not words:
        return ""
    words[-1] = _singular(words[-1])
    phrase = " ".join(words)
    return SYNONYMS.get(phrase, phrase)


def merge(names: list[str]) -> list[str]:
    """Normalise, drop blanks and duplicates, keep first-seen order."""
    seen: dict[str, None] = {}
    for name in names:
        n = normalise(name)
        if n:
            seen.setdefault(n)
    return list(seen)
