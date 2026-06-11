import json
import os
import re
from collections import Counter

import nltk
from nltk import pos_tag, word_tokenize
from nltk.tokenize import sent_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("averaged_perceptron_tagger", quiet=True)
nltk.download("averaged_perceptron_tagger_eng", quiet=True)

RESULTS_CACHE = os.path.join("cache", "results")
TOP_N = 10

_LOCATION_WORDS = {
    "land", "island", "sea", "ocean", "river", "lake", "forest",
    "mountain", "valley", "castle", "city", "town", "street",
    "road", "avenue", "park", "garden", "house", "hall", "manor",
    "shire", "field", "wood", "bridge", "port", "bay", "cape",
    "palace", "cave", "hill", "cliff", "shore", "beach", "coast",
    "square", "lane", "place", "moor", "marsh", "pass", "strait",
}

_BLACKLIST = {
    "Chapter", "Vol", "Volume", "Part", "Book", "Section",
    "Oh", "Ah", "Ha", "Yes", "No", "Amen", "Hurrah", "Indeed",
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
    "English", "French", "German", "Russian", "Dutch", "Greek", "Latin",
    "Christian", "Catholic", "Protestant", "Jewish",
    "God", "Lord", "Heaven", "Hell",
}

_NAME_RE = re.compile(r"^[A-Z][a-z]+(?:\s[A-Z][a-z]+)*$")


def _is_location(name):
    words = name.lower().split()
    if len(words) == 1 and words[0] in _LOCATION_WORDS:
        return False
    return any(w in _LOCATION_WORDS for w in words)


def extract_entities(book_id, text):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_entities.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    persons = Counter()
    locations = Counter()

    for sentence in sent_tokenize(text):
        tokens = word_tokenize(sentence)
        tagged = pos_tag(tokens)

        i = 1
        while i < len(tagged):
            word, tag = tagged[i]
            if tag in ("NNP", "NNPS"):
                span = [word]
                j = i + 1
                while j < len(tagged) and tagged[j][1] in ("NNP", "NNPS"):
                    span.append(tagged[j][0])
                    j += 1
                name = " ".join(span)
                if _NAME_RE.match(name) and name not in _BLACKLIST:
                    if _is_location(name):
                        locations[name] += 1
                    else:
                        persons[name] += 1
                i = j
            else:
                i += 1

    result = {
        "characters": [name for name, _ in persons.most_common(TOP_N)],
        "locations": [name for name, _ in locations.most_common(TOP_N)],
    }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)

    return result
