import json
import os

import requests

BOOKS_CACHE   = os.path.join("cache", "books")
RESULTS_CACHE = os.path.join("cache", "results")

BOOK_COLLECTION = {
    11:    "Alice's Adventures in Wonderland",
    12:    "Through the Looking-Glass",
    16:    "Peter Pan",
    55:    "The Wonderful Wizard of Oz",
    113:   "The Secret Garden",
    120:   "Treasure Island",
    236:   "The Jungle Book",
    108:   "The Return of Sherlock Holmes",
    834:   "The Memoirs of Sherlock Holmes",
    863:   "The Mysterious Affair at Styles",
    1661:  "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The Murder of Roger Ackroyd",
    70114: "The Big Four",
    35:    "The Time Machine",
    36:    "The War of the Worlds",
    84:    "Frankenstein; Or, The Modern Prometheus",
    159:   "The Island of Doctor Moreau",
    164:   "Twenty Thousand Leagues under the Sea",
    345:   "Dracula",
    68283: "The Call of Cthulhu",
}


def _remove_gutenberg_header_footer(text):
    start = text.find("*** START OF")
    if start != -1:
        start = text.find("\n", start) + 1
    else:
        start = 0

    end = text.find("*** END OF")
    if end == -1:
        end = text.find("End of Project Gutenberg")
    if end == -1:
        end = len(text)

    return text[start:end].strip()


def fetch_book_text(book_id):
    os.makedirs(BOOKS_CACHE, exist_ok=True)
    cache_path = os.path.join(BOOKS_CACHE, f"{book_id}.txt")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            return f.read()

    urls = [
        f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt",
        f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt",
        f"https://www.gutenberg.org/files/{book_id}/{book_id}.txt",
    ]

    text = None
    for url in urls:
        try:
            response = requests.get(url, timeout=30, headers={"User-Agent": "BookwormNLP/1.0"})
            if response.status_code == 200:
                text = response.text
                break
        except requests.RequestException:
            continue

    if text is None:
        raise ValueError(f"Could not download book with ID {book_id}. Check your internet connection.")

    text = _remove_gutenberg_header_footer(text)

    with open(cache_path, "w", encoding="utf-8") as f:
        f.write(text)

    return text


def fetch_book_metadata(book_id):
    os.makedirs(RESULTS_CACHE, exist_ok=True)
    cache_path = os.path.join(RESULTS_CACHE, f"{book_id}_metadata.json")

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            cached = json.load(f)
        if "cover_url" in cached:
            return cached

    try:
        response = requests.get(f"https://gutendex.com/books/{book_id}", timeout=10)
        response.raise_for_status()
        data = response.json()

        authors     = ", ".join(a["name"] for a in data.get("authors", []))
        subjects    = data.get("bookshelves") or data.get("subjects", [])
        bookshelves = ", ".join(subjects[:3]) if subjects else "Unknown"

        cover_url = ""
        for fmt_key, fmt_url in data.get("formats", {}).items():
            if "image" in fmt_key or fmt_url.endswith(".jpg") or fmt_url.endswith(".png"):
                cover_url = fmt_url
                break

        metadata = {
            "id":          str(book_id),
            "authors":     authors or "Unknown",
            "bookshelves": bookshelves,
            "cover_url":   cover_url,
        }
    except Exception:
        metadata = {
            "id":          str(book_id),
            "authors":     "Unknown",
            "bookshelves": "Unknown",
            "cover_url":   "",
        }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False)

    return metadata
