import re

ARTICLES = {
    "locker": "The locker code expires in 48 hours.",
    "address": "Change the delivery address before dispatch.",
    "returns": "Print a return label from your account.",
    "damage": "Report damage with a photo of the parcel.",
}
STOP_WORDS = {"a", "an", "the", "i", "can", "my", "your", "how", "where", "when", "of", "in", "do", "is", "it", "to", "with"}


def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP_WORDS


def search(question, min_hits=1, *, aliases=False):
    words = tokens(question)
    if aliases and "locker" in words and "pin" in words:
        words = (words - {"pin"}) | {"code"}

    scores = {key: len(words & tokens(text)) for key, text in ARTICLES.items()}
    best = max(scores.values())
    matches = [key for key, score in scores.items() if score == best]

    if best < min_hits or len(matches) != 1:
        return None
    return matches[0]


def retrieve(question):
    return search(question, min_hits=2, aliases=True)
