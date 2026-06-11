import json
import os

import nltk
import numpy as np
from nltk.corpus import stopwords
from sklearn.decomposition import NMF
from sklearn.feature_extraction.text import TfidfVectorizer

nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

RESULTS_CACHE = os.path.join("cache", "results")
N_TOPICS    = 5
N_TOP_WORDS = 10
CHUNK_SIZE  = 1000


def compute_topics(book_id, text):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_topics.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
            return {int(k): v for k, v in raw.items()}

    words  = text.split()
    chunks = [" ".join(words[i:i + CHUNK_SIZE]) for i in range(0, len(words), CHUNK_SIZE)]
    chunks = [c for c in chunks if len(c.split()) >= 20]

    if not chunks:
        return {}

    stop_words = stopwords.words("english")
    vectorizer = TfidfVectorizer(
        stop_words=stop_words, max_features=2000, max_df=0.95, min_df=2
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(chunks)
    except ValueError:
        return {}

    n_topics = min(N_TOPICS, tfidf_matrix.shape[0] - 1)
    if n_topics < 2:
        return {}

    model = NMF(n_components=n_topics, random_state=42, max_iter=200)
    model.fit(tfidf_matrix)

    feature_names = vectorizer.get_feature_names_out()
    result = {}
    for idx, component in enumerate(model.components_):
        top_indices   = np.argsort(component)[-N_TOP_WORDS:][::-1]
        result[idx + 1] = [feature_names[i] for i in top_indices]

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)

    return result
