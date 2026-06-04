import json
import os

import nltk
import numpy as np
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

RESULTS_CACHE = os.path.join("cache", "results")

N_SENTENCES = 5
DAMPING     = 0.85
ITERATIONS  = 30


def _textrank(sentences, n):
    if len(sentences) <= n:
        return " ".join(sentences)

    stop_words = stopwords.words("english")
    vectorizer = TfidfVectorizer(stop_words=stop_words)
    try:
        vectors = vectorizer.fit_transform(sentences)
    except ValueError:
        return " ".join(sentences[:n])

    similarities = cosine_similarity(vectors)

    for i in range(len(sentences)):
        similarities[i][i] = 0.0

    for i in range(len(similarities)):
        total = similarities[i].sum()
        if total > 0:
            similarities[i] = similarities[i] / total

    scores = np.ones(len(sentences)) / len(sentences)
    for _ in range(ITERATIONS):
        scores = DAMPING * similarities.T.dot(scores) + (1 - DAMPING) / len(sentences)

    best_indices = np.argsort(scores)[-n:]
    best_indices = sorted(best_indices)
    return " ".join(sentences[i] for i in best_indices)


def summarize(book_id, text, n_sentences=N_SENTENCES):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_summary.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)["summary"]

    all_sentences = sent_tokenize(text)
    sentences = [s.strip() for s in all_sentences if len(s.split()) >= 6]

    summary = _textrank(sentences, n_sentences)

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump({"summary": summary}, f, ensure_ascii=False)

    return summary
