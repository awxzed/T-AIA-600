# Méthodologie

## Outils

`nltk` — tokenisation · `scikit-learn` — TF-IDF, NMF, cosine · `numpy` — calculs · `requests` — téléchargement

---

## `--lexdiv` — Diversité lexicale

Tokenisation → comptage des fréquences → calcul des métriques.

Le TTR de base baisse mécaniquement avec la longueur du texte. Les métriques avancées (Guiraud, Herdan, MATTR, MSTTR…) corrigent ce biais en travaillant sur des fenêtres de 100 mots ou en utilisant des formules logarithmiques.

---

## `--summarize` — Résumé (TextRank)

Chaque phrase est vectorisée en TF-IDF. On calcule la similarité entre toutes les paires, puis PageRank sélectionne les 5 phrases les plus "centrales".

Méthode légère, sans modèle lourd. Limite : peut sembler décousu. Les modèles abstractifs (T5, BART) seraient meilleurs mais sont interdits par le sujet.

---

## `--topics` — Thèmes (NMF)

Texte découpé en blocs → TF-IDF → NMF → 10 mots par topic.

NMF choisi sur LDA : topics plus nets, plus rapide, plus stable sur de petits corpus.

---

## `--entities` — Entités nommées

POS tagging → extraction des séquences NNP → classification lieu/personnage par mots-clés géographiques.

`ne_chunk` (NLTK) était trop lent (~1s/phrase). Le POS tagging seul donne des résultats comparables en quelques secondes.

---

## `--similar` — Similarité

TF-IDF sur les 21 livres → similarité cosine → 5 plus proches. La cosine est insensible à la longueur des textes.

---

## `--export` — Export HTML *(bonus)*

Génère une fiche HTML complète avec couverture (API Gutendex), métriques, topics, entités, résumé et livres similaires.
