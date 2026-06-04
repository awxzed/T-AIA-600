#!/usr/bin/env python3
"""
bookworm.py - NLP engine for Project Gutenberg books.

Usage examples:
  python bookworm.py --lexdiv 11
  python bookworm.py --topics 11
  python bookworm.py --entities 11
  python bookworm.py --summarize 11
  python bookworm.py --similar 11
  python bookworm.py --card 11
"""

import argparse
import json
import sys


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bookworm",
        description="Lightweight NLP engine for Project Gutenberg books.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Book IDs come from Project Gutenberg (e.g. 11 = Alice in Wonderland).\n"
            "Results are cached in cache/ for faster subsequent runs."
        ),
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--lexdiv", type=int, metavar="ID", help="Lexical diversity metrics")
    group.add_argument("--topics", type=int, metavar="ID", help="Topic modeling (top words per section)")
    group.add_argument("--entities", type=int, metavar="ID", help="Named entity recognition (characters & locations)")
    group.add_argument("--summarize", type=int, metavar="ID", help="Extractive summary (TextRank)")
    group.add_argument("--similar", type=int, metavar="ID", help="5 most similar books by cosine similarity")
    group.add_argument("--card", type=int, metavar="ID", help="Full book card (all of the above)")
    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    try:
        from src.gutenberg import fetch_book_text
    except ImportError as exc:
        print(f"[error] Missing dependency: {exc}", file=sys.stderr)
        print("Run: pip install -r requirements.txt", file=sys.stderr)
        sys.exit(1)

    try:
        if args.lexdiv is not None:
            from src.lexdiv import compute_lexdiv
            text = fetch_book_text(args.lexdiv)
            result = compute_lexdiv(args.lexdiv, text)

        elif args.topics is not None:
            from src.topics import compute_topics
            text = fetch_book_text(args.topics)
            result = compute_topics(args.topics, text)

        elif args.entities is not None:
            from src.entities import extract_entities
            text = fetch_book_text(args.entities)
            result = extract_entities(args.entities, text)

        elif args.summarize is not None:
            from src.summarize import summarize
            text = fetch_book_text(args.summarize)
            result = summarize(args.summarize, text)

        elif args.similar is not None:
            from src.similarity import get_similar
            print("[info] Downloading all 21 reference books (first run only)…", file=sys.stderr)
            result = get_similar(args.similar, fetch_book_text)

        elif args.card is not None:
            from src.card import build_card
            print("[info] Building full book card…", file=sys.stderr)
            result = build_card(args.card)

    except ValueError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[interrupted]", file=sys.stderr)
        sys.exit(130)

    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
