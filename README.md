# Bookworm — Nested Literary Puzzles

Moteur NLP léger qui analyse des livres du Projet Gutenberg via des commandes CLI.

## Installation

```bash
pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab stopwords
```

## Utilisation

```bash
python bookworm.py --lexdiv 11       # métriques de diversité lexicale
python bookworm.py --summarize 11    # résumé extractif (TextRank)
python bookworm.py --topics 11       # modélisation thématique (non implémenté)
python bookworm.py --entities 11     # reconnaissance d'entités (non implémenté)
python bookworm.py --similar 11      # livres similaires (non implémenté)
python bookworm.py --card 11         # fiche complète du livre
```

Les IDs viennent de Project Gutenberg (ex : 11 = Alice's Adventures in Wonderland).
Les résultats sont mis en cache dans `cache/` pour éviter de recalculer à chaque fois.

## Structure

```
bookworm.py        ← point d'entrée CLI
src/
  gutenberg.py     ← téléchargement, nettoyage et métadonnées des livres
  lexdiv.py        ← métriques de diversité lexicale
  summarize.py     ← résumé extractif (TextRank)
  topics.py        ← modélisation thématique (stub)
  entities.py      ← reconnaissance d'entités nommées (stub)
  similarity.py    ← similarité entre livres (stub)
  card.py          ← fiche complète du livre
cache/
  books/           ← textes bruts mis en cache
  results/         ← résultats JSON mis en cache
```

## Tâches implémentées

| Commande | Méthode | Statut |
|---|---|---|
| `--lexdiv` | Calcul statistique direct (NLTK) | ✅ |
| `--summarize` | TextRank extractif (TF-IDF + PageRank) | ✅ |
| `--topics` | LDA / LSA | ❌ non implémenté |
| `--entities` | NER (spaCy ou NLTK chunking) | ❌ non implémenté |
| `--similar` | TF-IDF + similarité cosine | ❌ non implémenté |
| `--card` | Agrégation des tâches ci-dessus | ⚠️ partiel |
