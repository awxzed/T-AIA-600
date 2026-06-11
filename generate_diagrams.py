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
        title="Pipeline — Lexical Diversity (--lexdiv)",
        steps=[
            ("Raw text",        "Gutenberg plain text"),
            ("Tokenisation",    "nltk.word_tokenize"),
            ("Filter & lower",  "alpha only, lowercase"),
            ("Frequency map",   "word → count"),
            ("Base metrics",    "tok, typ, hap\nttr, mwl, mwf"),
            ("Bonus metrics",   "Guiraud, Herdan\nYule, Maas, MATTR…"),
            ("Cache + Output",  "JSON → cache/results/"),
        ],
        filename="pipeline_lexdiv.png",
        notes="MATTR/MSTTR use a sliding window of 100 tokens to correct TTR length bias.",
    )

    draw_pipeline(
        title="Pipeline — Topic Modeling (--topics)",
        steps=[
            ("Raw text",        "Gutenberg plain text"),
            ("Chunking",        "1 000-word blocks"),
            ("TF-IDF",          "sklearn, 2 000 features\nstop words removed"),
            ("NMF",             "5 topics\nn_components=5"),
            ("Top-10 words",    "per topic component"),
            ("Cache + Output",  "JSON → cache/results/"),
        ],
        filename="pipeline_topics.png",
        notes="NMF chosen over LDA: faster, more stable on small corpora, cleaner topics.",
    )

    draw_pipeline(
        title="Pipeline — Named Entity Recognition (--entities)",
        steps=[
            ("Raw text",        "Gutenberg plain text"),
            ("Sent. tokenise",  "nltk.sent_tokenize"),
            ("Word tokenise",   "nltk.word_tokenize"),
            ("POS tagging",     "nltk.pos_tag"),
            ("NNP sequences",   "skip sent-initial word"),
            ("Filter",          "regex + blacklist"),
            ("Classify",        "location keywords\nvs. person"),
            ("Cache + Output",  "top-10 each · JSON"),
        ],
        filename="pipeline_entities.png",
        notes="ne_chunk skipped (too slow ~1s/sentence); POS tagging gives comparable results in seconds.",
    )

    draw_pipeline(
        title="Pipeline — Book Summarization (--summarize)",
        steps=[
            ("Raw text",        "Gutenberg plain text"),
            ("Sentence split",  "nltk.sent_tokenize"),
            ("TF-IDF matrix",   "sentences × terms"),
            ("Cosine sim.",     "sentence × sentence\nsimilarity matrix"),
            ("PageRank",        "TextRank algorithm\n(scipy / numpy)"),
            ("Top-5 sentences", "sorted by score"),
            ("Cache + Output",  "string · JSON"),
        ],
        filename="pipeline_summarize.png",
        notes="Extractive TextRank: no heavy model, fast, deterministic. Limit: may feel disjointed.",
    )

    draw_pipeline(
        title="Pipeline — Books Similarity (--similar)",
        steps=[
            ("21 books",        "fetch / cache all"),
            ("TF-IDF corpus",   "5 000 features\nstop words, min_df=2"),
            ("TF-IDF matrix",   "books × terms"),
            ("Cosine sim.",     "target vs. all books"),
            ("Rank",            "sort descending\nexclude self"),
            ("Top-5 titles",    "by similarity score"),
            ("Cache + Output",  "list[str] · JSON"),
        ],
        filename="pipeline_similar.png",
        notes="Cosine similarity is length-invariant, making it robust across books of different sizes.",
    )

    print("[done] All diagrams saved to exports/diagrams/")


if __name__ == "__main__":
    main()
