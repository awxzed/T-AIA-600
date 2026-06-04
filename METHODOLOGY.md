# Méthodologie — Choix techniques

## Langage — Python 3.10

Python est utilisé pour sa large compatibilité avec les outils d'analyse de texte.
Pas de modèles IA lourds : les romans sont trop grands et la contrainte est CPU uniquement.

| Bibliothèque | Rôle |
|---|---|
| `nltk` | Découper le texte en mots/phrases, retirer les mots courants |
| `scikit-learn` | Représenter les mots en chiffres, mesurer la similarité entre textes |
| `numpy` | Calculs mathématiques |
| `requests` | Télécharger les livres depuis Gutenberg |

---

## Diversité lexicale (`--lexdiv`)

Le texte est découpé en mots, puis on calcule 6 indicateurs (ex : nombre de mots uniques sur total).

**Limite :** plus le texte est long, plus le score baisse — même si l'auteur a un grand vocabulaire.

---

## Résumé (`--summarize`)

On mesure à quel point chaque phrase ressemble aux autres. Les phrases les plus *représentatives* du texte sont gardées (5 au total). Aucun texte n'est inventé, on sélectionne des phrases existantes.

**Limite :** les phrases marquantes mais atypiques peuvent être ignorées. Le résultat peut sembler décousu.

---

## Thèmes (`--topics`) — à faire

On regroupe les phrases par thème automatiquement, puis on affiche les 10 mots les plus représentatifs de chaque groupe.

---

## Personnages et lieux (`--entities`) — à faire

On détecte automatiquement les noms de personnes, pays et villes dans le texte via la bibliothèque spaCy.

---

## Livres similaires (`--similar`) — à faire

On compare le contenu de chaque livre de la collection (21 livres) et on retourne les 5 les plus proches du livre demandé.

---

## Cache

Les résultats sont sauvegardés localement pour éviter de tout recalculer à chaque fois.
