import json
import os

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .gutenberg import BOOK_COLLECTION

RESULTS_CACHE = os.path.join("cache", "results")
TOP_N = 5


def get_similar(book_id, fetch_fn):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_similar.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    texts = []
    valid_ids = []
    for bid in BOOK_COLLECTION:
        try:
            texts.append(fetch_fn(bid))
            valid_ids.append(bid)
        except Exception:
            continue

    if book_id not in valid_ids:
        raise ValueError(f"Book {book_id} could not be loaded.")

    vectorizer = TfidfVectorizer(
        max_features=5000, stop_words="english", max_df=0.95, min_df=2
    )
    tfidf_matrix = vectorizer.fit_transform(texts)

    target_idx = valid_ids.index(book_id)
    scores = cosine_similarity(tfidf_matrix[target_idx], tfidf_matrix)[0]
    scores[target_idx] = -1

    top_indices = np.argsort(scores)[-TOP_N:][::-1]
    result = [BOOK_COLLECTION[valid_ids[i]] for i in top_indices]

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)

    return result
