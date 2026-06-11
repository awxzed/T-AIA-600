from .entities  import extract_entities
from .gutenberg import fetch_book_metadata, fetch_book_text
from .lexdiv    import compute_lexdiv
from .similarity import get_similar
from .summarize import summarize
from .topics    import compute_topics


def build_card(book_id):
    text = fetch_book_text(book_id)
    return {
        "info":     fetch_book_metadata(book_id),
        "lexdiv":   compute_lexdiv(book_id, text),
        "topics":   compute_topics(book_id, text),
        "entities": extract_entities(book_id, text),
        "summary":  summarize(book_id, text),
        "similar":  get_similar(book_id, fetch_book_text),
    }
