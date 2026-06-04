# Bookworm — Nested Literary Puzzles

Moteur NLP léger qui analyse des livres du Projet Gutenberg via des commandes CLI.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
python bookworm.py --lexdiv 11
python bookworm.py --summarize 11
python bookworm.py --card 11
```

Les résultats sont mis en cache dans `cache/` pour éviter de recalculer à chaque fois.

## Structure

```
bookworm.py       ← point d'entrée CLI
src/
  gutenberg.py    ← téléchargement et nettoyage des livres
  lexdiv.py       ← métriques de diversité lexicale
  summarize.py    ← résumé extractif (TextRank)
  card.py         ← fiche complète du livre
cache/
  books/          ← textes bruts mis en cache
  results/        ← résultats JSON mis en cache
```
