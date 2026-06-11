import json
import math
import os

import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

RESULTS_CACHE = os.path.join("cache", "results")
MATTR_WINDOW = 100
MATTR_SAMPLES = 1000


def compute_lexdiv(book_id, text):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_lexdiv.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            cached = json.load(f)
        if "guiraud" in cached:
            return cached

    tokens = [word.lower() for word in word_tokenize(text) if word.isalpha()]

    if len(tokens) == 0:
        raise ValueError("Book text contains no readable word tokens.")

    frequency = {}
    for word in tokens:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    N = len(tokens)
    V = len(frequency)
    hapax = sum(1 for count in frequency.values() if count == 1)

    ttr  = round(V / N, 4)
    mwl  = round(sum(len(w) for w in tokens) / N, 4)
    mwf  = round(N / V, 4)

    guiraud = round(V / math.sqrt(N), 4)

    herdan = round(math.log(V) / math.log(N), 4) if N > 1 and V > 1 else 0.0

    freq_of_freq = {}
    for count in frequency.values():
        if count in freq_of_freq:
            freq_of_freq[count] += 1
        else:
            freq_of_freq[count] = 1
    yule_sum = sum(fx * (x ** 2) for x, fx in freq_of_freq.items())
    yule_k = round(10000 * (yule_sum - N) / (N ** 2), 4) if N > 1 else 0.0

    yule_i = round(1 / yule_k, 4) if yule_k != 0 else 0.0

    log_diff = math.log(N) - math.log(V)
    maas = round(log_diff / (math.log(N) ** 2), 4) if N > 1 and V > 1 else 0.0

    dugast = round((math.log(N) ** 2) / log_diff, 4) if log_diff > 0 else 0.0

    rarity = round(hapax / N, 4)

    segments = [
        tokens[i:i + MATTR_WINDOW]
        for i in range(0, N - MATTR_WINDOW + 1, MATTR_WINDOW)
    ]
    if segments:
        msttr = round(sum(len(set(seg)) / len(seg) for seg in segments) / len(segments), 4)
    else:
        msttr = ttr

    total_windows = max(1, N - MATTR_WINDOW + 1)
    step = max(1, total_windows // MATTR_SAMPLES)
    window_ttrs = []
    for i in range(0, total_windows, step):
        window = tokens[i:i + MATTR_WINDOW]
        window_ttrs.append(len(set(window)) / len(window))
    mattr = round(sum(window_ttrs) / len(window_ttrs), 4) if window_ttrs else ttr

    result = {
        "tok": N,
        "typ": V,
        "hap": hapax,
        "ttr": ttr,
        "mwl": mwl,
        "mwf": mwf,
        "guiraud": guiraud,
        "herdan":  herdan,
        "yule_k":  yule_k,
        "yule_i":  yule_i,
        "maas":    maas,
        "dugast":  dugast,
        "rarity":  rarity,
        "msttr":   msttr,
        "mattr":   mattr,
    }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f)

    return result
