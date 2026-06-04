# Méthodologie — Choix techniques

## Diversité lexicale (`--lexdiv`)

**Méthode choisie : calcul statistique direct**

Je tokenise le texte avec NLTK (`word_tokenize`), je filtre les vrais mots avec `.isalpha()`, puis je compte les fréquences avec un dictionnaire Python pour calculer 6 métriques.

**Pourquoi ce choix ?**
Simple, rapide, aucune dépendance lourde. Les métriques sont calculées en une seule passe sur le texte.

**Limites**
Le TTR (Type-Token Ratio) est biaisé par la longueur du texte : plus un livre est long, plus le TTR baisse mécaniquement, même si l'auteur a un vocabulaire riche. Une alternative plus robuste serait le MSTTR (Moving-Average TTR) qui calcule le TTR sur des fenêtres glissantes de taille fixe.

---

## Résumé (`--summarize`)

**Méthode choisie : extractive — TextRank**

TextRank sélectionne les phrases les plus importantes du texte sans en générer de nouvelles. Le pipeline :
1. Découpage en phrases (NLTK)
2. Représentation de chaque phrase en vecteur TF-IDF (scikit-learn)
3. Calcul de la similarité cosine entre chaque paire de phrases
4. Algorithme PageRank pour scorer chaque phrase
5. Sélection des 5 meilleures phrases dans leur ordre d'apparition

**Pourquoi ce choix ?**
- Aucun modèle lourd, tourne sur CPU, résultat déterministe
- Fidèle au texte original (pas d'hallucination possible)
- Implémentation compréhensible et justifiable

**Alternatives explorées**

| Méthode | Pourquoi écartée |
|---|---|
| Résumé abstractif (T5, BART, GPT) | Modèles lourds, interdits par les contraintes du projet |
| Bibliothèque `sumy` | Même principe que TextRank mais boîte noire |
| Clustering K-Means sur TF-IDF | Plus complexe à implémenter pour un résultat similaire |
| LSA (Latent Semantic Analysis) | Moins intuitif, avantage marginal sur de la fiction |

**Limites**
TextRank favorise les phrases similaires à beaucoup d'autres. Une phrase stylistiquement unique ou une réplique clé peut être ignorée. L'approche est plus efficace sur des textes informatifs que sur des romans.

---

## Système de cache

Chaque résultat est sauvegardé dans `cache/results/{book_id}_{tache}.json` après le premier calcul. Les textes bruts sont mis en cache dans `cache/books/{book_id}.txt`. Cela évite de retélécharger ou de recalculer à chaque exécution.
