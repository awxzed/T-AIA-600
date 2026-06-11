#!/usr/bin/env python3
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch

OUTPUT_DIR = os.path.join("exports", "diagrams")

BLUE       = "#1a1a5e"
LIGHT_BLUE = "#2244aa"
ACCENT     = "#f9a825"
BG         = "#fafafa"
BOX_COLOR  = "#ffffff"
ARROW      = "#555555"


def draw_pipeline(title, steps, filename, notes=None):
    n = len(steps)
    fig_w = max(14, n * 2.4)
    fig, ax = plt.subplots(figsize=(fig_w, 4.2))
    ax.set_xlim(0, n)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor(BG)

    ax.text(
        n / 2, 0.97, title,
        ha="center", va="top",
        fontsize=14, fontweight="bold", color=BLUE,
    )

    box_w, box_h = 0.72, 0.30
    y_center = 0.52

    for i, (label, sub) in enumerate(steps):
        x = i + 0.5
        fancy = mpatches.FancyBboxPatch(
            (x - box_w / 2, y_center - box_h / 2),
            box_w, box_h,
            boxstyle="round,pad=0.03",
            linewidth=1.5,
            edgecolor=LIGHT_BLUE,
            facecolor=BOX_COLOR,
        )
        ax.add_patch(fancy)

        ax.text(x, y_center + 0.045, label,
                ha="center", va="center",
                fontsize=8.5, fontweight="bold", color=BLUE)
        if sub:
            ax.text(x, y_center - 0.065, sub,
                    ha="center", va="center",
                    fontsize=7, color="#555555", style="italic",
                    wrap=True)

        if i < n - 1:
            ax.annotate(
                "", xy=(i + 1 + 0.5 - box_w / 2, y_center),
                xytext=(x + box_w / 2, y_center),
                arrowprops=dict(arrowstyle="-|>", color=ARROW, lw=1.4),
            )

    if notes:
        ax.text(
            n / 2, 0.10, notes,
            ha="center", va="bottom",
            fontsize=7.5, color="#888888", style="italic",
        )

    plt.tight_layout(pad=0.4)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=BG)
    plt.close()
    print(f"  [ok] {path}")


def main():
    print("[...] Generating pipeline diagrams...")

    draw_pipeline(
        title="Pipeline — Diversité lexicale (--lexdiv)",
        steps=[
            ("Texte brut",      "Texte Gutenberg"),
            ("Tokenisation",    "nltk.word_tokenize"),
            ("Filtre & minus.", "alpha seulement\nminuscules"),
            ("Fréquences",      "mot → comptage"),
            ("Métriques base",  "tok, typ, hap\nttr, mwl, mwf"),
            ("Métriques bonus", "Guiraud, Herdan\nYule, Maas, MATTR…"),
            ("Cache + Sortie",  "JSON → cache/results/"),
        ],
        filename="pipeline_lexdiv.png",
        notes="MATTR/MSTTR utilisent une fenêtre glissante de 100 tokens pour corriger le biais de longueur du TTR.",
    )

    draw_pipeline(
        title="Pipeline — Modélisation thématique (--topics)",
        steps=[
            ("Texte brut",      "Texte Gutenberg"),
            ("Découpage",       "blocs de 1 000 mots"),
            ("TF-IDF",          "sklearn, 2 000 features\nstop words supprimés"),
            ("NMF",             "5 topics\nn_components=5"),
            ("Top-10 mots",     "par composante topic"),
            ("Cache + Sortie",  "JSON → cache/results/"),
        ],
        filename="pipeline_topics.png",
        notes="NMF choisi plutôt que LDA : plus rapide, plus stable sur petits corpus, topics plus nets.",
    )

    draw_pipeline(
        title="Pipeline — Reconnaissance d'entités nommées (--entities)",
        steps=[
            ("Texte brut",      "Texte Gutenberg"),
            ("Tokenis. phrases","nltk.sent_tokenize"),
            ("Tokenis. mots",   "nltk.word_tokenize"),
            ("POS tagging",     "nltk.pos_tag"),
            ("Séq. NNP",        "skip 1er mot phrase"),
            ("Filtrage",        "regex + blacklist"),
            ("Classification",  "mots-clés géo.\nvs. personnage"),
            ("Cache + Sortie",  "top-10 chaque · JSON"),
        ],
        filename="pipeline_entities.png",
        notes="ne_chunk ignoré (trop lent ~1s/phrase) ; le POS tagging seul donne des résultats comparables en quelques secondes.",
    )

    draw_pipeline(
        title="Pipeline — Résumé automatique (--summarize)",
        steps=[
            ("Texte brut",      "Texte Gutenberg"),
            ("Découpe phrases", "nltk.sent_tokenize"),
            ("Matrice TF-IDF",  "phrases × termes"),
            ("Sim. cosine",     "matrice phrase\n× phrase"),
            ("PageRank",        "algorithme TextRank\n(scipy / numpy)"),
            ("Top-5 phrases",   "triées par score"),
            ("Cache + Sortie",  "string · JSON"),
        ],
        filename="pipeline_summarize.png",
        notes="TextRank extractif : aucun modèle lourd, rapide, déterministe. Limite : peut sembler décousu.",
    )

    draw_pipeline(
        title="Pipeline — Similarité entre livres (--similar)",
        steps=[
            ("21 livres",       "téléchargement\n/ cache"),
            ("TF-IDF corpus",   "5 000 features\nstop words, min_df=2"),
            ("Matrice TF-IDF",  "livres × termes"),
            ("Sim. cosine",     "livre cible vs. tous"),
            ("Classement",      "tri décroissant\nexclure soi-même"),
            ("Top-5 titres",    "par score similarité"),
            ("Cache + Sortie",  "list[str] · JSON"),
        ],
        filename="pipeline_similar.png",
        notes="La similarité cosine est insensible à la longueur des textes, ce qui la rend robuste sur des livres de tailles différentes.",
    )

    print("[done] All diagrams saved to exports/diagrams/")


if __name__ == "__main__":
    main()
