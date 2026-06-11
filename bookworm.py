#!/usr/bin/env python3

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
    group.add_argument("--lexdiv",    type=int, metavar="ID", help="Lexical diversity metrics")
    group.add_argument("--topics",    type=int, metavar="ID", help="Topic modeling (top words per section)")
    group.add_argument("--entities",  type=int, metavar="ID", help="Named entity recognition (characters & locations)")
    group.add_argument("--summarize", type=int, metavar="ID", help="Extractive summary (TextRank)")
    group.add_argument("--similar",   type=int, metavar="ID", help="5 most similar books by cosine similarity")
    group.add_argument("--card",      type=int, metavar="ID", help="Full book card (all of the above)")
    group.add_argument("--export",    type=int, metavar="ID", help="[BONUS] Export book card as HTML file")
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
            print(f"[...] Calcul de la diversité lexicale pour le livre {args.lexdiv}…", file=sys.stderr)
            text   = fetch_book_text(args.lexdiv)
            result = compute_lexdiv(args.lexdiv, text)
            print("[done] Diversité lexicale calculée.", file=sys.stderr)

        elif args.topics is not None:
            from src.topics import compute_topics
            print(f"[...] Extraction des thèmes pour le livre {args.topics}…", file=sys.stderr)
            text   = fetch_book_text(args.topics)
            result = compute_topics(args.topics, text)
            print("[done] Thèmes extraits.", file=sys.stderr)

        elif args.entities is not None:
            from src.entities import extract_entities
            print(f"[...] Extraction des entités nommées pour le livre {args.entities}…", file=sys.stderr)
            text   = fetch_book_text(args.entities)
            result = extract_entities(args.entities, text)
            print("[done] Entités extraites.", file=sys.stderr)

        elif args.summarize is not None:
            from src.summarize import summarize
            print(f"[...] Résumé du livre {args.summarize} en cours…", file=sys.stderr)
            text   = fetch_book_text(args.summarize)
            result = summarize(args.summarize, text)
            print("[done] Résumé généré.", file=sys.stderr)

        elif args.similar is not None:
            from src.similarity import get_similar
            print(f"[...] Recherche de livres similaires au livre {args.similar} (premier lancement : téléchargement des 21 livres)…", file=sys.stderr)
            result = get_similar(args.similar, fetch_book_text)
            print("[done] Livres similaires trouvés.", file=sys.stderr)

        elif args.card is not None:
            from src.card import build_card
            print(f"[...] Construction de la fiche du livre {args.card}…", file=sys.stderr)
            result = build_card(args.card)
            print("[done] Fiche du livre générée.", file=sys.stderr)

        elif args.export is not None:
            from src.card   import build_card
            from src.export import export_card_html
            print(f"[...] Génération de la fiche HTML pour le livre {args.export}…", file=sys.stderr)
            card   = build_card(args.export)
            result = export_card_html(args.export, card)
            print("[done] Fiche HTML exportée.", file=sys.stderr)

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
