# Bookworm — Nested Literary Puzzles

Moteur NLP léger qui analyse des livres du Projet Gutenberg via des commandes CLI.

## Installation

```bash
pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab stopwords averaged_perceptron_tagger averaged_perceptron_tagger_eng
```

## Utilisation

```bash
python bookworm.py --lexdiv 11       # métriques de diversité lexicale (+ métriques avancées)
python bookworm.py --summarize 11    # résumé extractif (TextRank)
python bookworm.py --topics 11       # modélisation thématique (NMF)
python bookworm.py --entities 11     # reconnaissance d'entités (personnages & lieux)
python bookworm.py --similar 11      # livres similaires (cosine similarity)
python bookworm.py --card 11         # fiche complète du livre
python bookworm.py --export 11       # [BONUS] exporter la fiche en HTML
```

Les IDs viennent de Project Gutenberg (ex : 11 = Alice's Adventures in Wonderland).
Les résultats sont mis en cache dans `cache/` pour éviter de recalculer à chaque fois.
Les exports HTML sont sauvegardés dans `exports/`.

## Structure

```
bookworm.py            ← point d'entrée CLI
src/
  gutenberg.py         ← téléchargement, nettoyage et métadonnées des livres
  lexdiv.py            ← métriques de diversité lexicale (base + avancées)
  summarize.py         ← résumé extractif (TextRank)
  topics.py            ← modélisation thématique (NMF)
  entities.py          ← reconnaissance d'entités nommées
  similarity.py        ← similarité entre livres (TF-IDF + cosine)
  card.py              ← fiche complète du livre
  export.py            ← [BONUS] export HTML de la fiche
cache/
  books/               ← textes bruts mis en cache
  results/             ← résultats JSON mis en cache
exports/               ← fiches HTML générées (bonus)
```

## Tâches implémentées

| Commande | Méthode | Statut |
|---|---|---|
| `--lexdiv` | Calcul statistique direct (NLTK) | ✅ |
| `--summarize` | TextRank extractif (TF-IDF + PageRank) | ✅ |
| `--topics` | NMF (TF-IDF + sklearn) | ✅ |
| `--entities` | NLTK pos_tag (séquences NNP/NNPS) | ✅ |
| `--similar` | TF-IDF + similarité cosine | ✅ |
| `--card` | Agrégation de toutes les tâches | ✅ |
| `--export` | Export HTML de la fiche (BONUS) | ✅ |
| métriques avancées | Guiraud, Herdan, Yule, Maas, Dugast, MATTR, MSTTR, Rarity (BONUS) | ✅ |
