import json
import os

import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

RESULTS_CACHE = os.path.join("cache", "results")


def compute_lexdiv(book_id, text):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_lexdiv.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    tokens = [word.lower() for word in word_tokenize(text) if word.isalpha()]

    if len(tokens) == 0:
        raise ValueError("Book text contains no readable word tokens.")

    frequency = {}
    for word in tokens:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    total_words      = len(tokens)
    unique_words     = len(frequency)
    hapax            = sum(1 for count in frequency.values() if count == 1)
    ttr              = round(unique_words / total_words, 4)
    mean_word_length = round(sum(len(w) for w in tokens) / total_words, 4)
    mean_word_freq   = round(total_words / unique_words, 4)

    result = {
        "tok": total_words,
        "typ": unique_words,
        "hap": hapax,
        "ttr": ttr,
        "mwl": mean_word_length,
        "mwf": mean_word_freq,
    }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f)

    return result
