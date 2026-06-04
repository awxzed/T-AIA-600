from .gutenberg import fetch_book_metadata, fetch_book_text
from .lexdiv import compute_lexdiv
from .summarize import summarize


def build_card(book_id):
    text = fetch_book_text(book_id)
    return {
        "info":     fetch_book_metadata(book_id),
        "lexdiv":   compute_lexdiv(book_id, text),
        "topics":   "(not implemented)",
        "entities": "(not implemented)",
        "summary":  summarize(book_id, text),
        "similar":  "(not implemented)",
    }
