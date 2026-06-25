"""Publication-quality matplotlib styling for CS/ML papers (NeurIPS, ICLR, CVPR, AAAI, TPAMI).

Usage:
    from paper_style import apply_paper_style, fig_size, save_fig, OKABE_ITO
    apply_paper_style()                      # set rcParams (Type-42 fonts, CM math, Okabe-Ito cycle)
    fig, ax = plt.subplots(figsize=fig_size("column"))
    ...
    save_fig(fig, "figs/ablation")          # writes figs/ablation.pdf (vector) + .png (preview)

Run directly for a smoke test that writes _paper_style_demo.pdf/.png:
    python paper_style.py
"""
from __future__ import annotations

import matplotlib

# Set non-interactive backend before pyplot import so this works headless.
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Okabe-Ito colorblind-safe categorical palette (Wong 2011, Nature Methods).
OKABE_ITO = [
    "#0072B2",  # blue
    "#D55E00",  # vermillion
    "#009E73",  # bluish green
    "#CC79A7",  # reddish purple
    "#E69F00",  # orange
    "#56B4E9",  # sky blue
    "#F0E442",  # yellow (avoid for thin lines)
    "#000000",  # black
]

# Text-area / column widths in INCHES (set physical size at creation; never let LaTeX upscale).
VENUE_WIDTHS = {
    "neurips": {"column": 5.5, "full": 5.5, "double": 5.5},   # single-column, 5.5in text
    "iclr": {"column": 5.5, "full": 5.5, "double": 5.5},      # single-column, 5.5in text
    "icml": {"column": 6.75, "full": 6.75, "double": 3.25},   # two-column body
    "cvpr": {"column": 3.25, "full": 3.25, "double": 6.875},  # two-column
    "iccv": {"column": 3.25, "full": 3.25, "double": 6.875},
    "eccv": {"column": 3.25, "full": 3.25, "double": 6.875},
    "aaai": {"column": 3.3, "full": 3.3, "double": 7.0},      # two-column
    "tpami": {"column": 3.5, "full": 3.5, "double": 7.16},    # IEEE two-column
    "elsevier": {"column": 3.54, "full": 3.54, "double": 7.48},  # 90mm / 190mm
}

_GOLDEN = (5 ** 0.5 - 1) / 2  # ~0.618


def fig_size(width: str = "column", venue: str = "neurips", ratio: float = _GOLDEN,
             height: float | None = None, frac: float = 1.0):
    """Return (w, h) inches. `width` in {column, full, double}; ratio = height/width.

    `frac` scales the target width (e.g. 0.8 for \\includegraphics[width=0.8\\linewidth]).
    Pass `height` to override the aspect-derived height.
    """
    w = VENUE_WIDTHS.get(venue, VENUE_WIDTHS["neurips"])[width] * frac
    h = height if height is not None else w * ratio
    return (w, h)


def apply_paper_style(usetex: bool = False, base_font_pt: float = 8.0,
                      font_family: str = "serif"):
    """Apply publication rcParams.

    usetex=True shells out to a real LaTeX install (exact body-font match); requires latex +
    dvipng/ghostscript on PATH. usetex=False uses matplotlib mathtext with Computer Modern glyphs
    (no LaTeX needed) — the safe default.
    """
    rc = {
        # --- font embedding: Type-42 (TrueType). Default 3 is REJECTED by IEEE/ACM/ScholarOne. ---
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",          # keep SVG text editable (Illustrator/Inkscape/Office)
        # --- typography: 7-9pt at final size so it matches 10pt body text without scaling ---
        "font.size": base_font_pt,
        "font.family": font_family,
        "axes.titlesize": base_font_pt,
        "axes.labelsize": base_font_pt,
        "xtick.labelsize": base_font_pt - 1,
        "ytick.labelsize": base_font_pt - 1,
        "legend.fontsize": base_font_pt - 1,
        "figure.titlesize": base_font_pt,
        # --- lines / ticks ---
        "axes.linewidth": 0.6,
        "lines.linewidth": 1.2,
        "lines.markersize": 3.5,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.direction": "out",
        "ytick.direction": "out",
        # --- de-chartjunk: drop top/right spines, light grid ---
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.linewidth": 0.4,
        "grid.alpha": 0.35,
        "legend.frameon": False,
        # --- colorblind-safe categorical cycle ---
        "axes.prop_cycle": plt.cycler(color=OKABE_ITO),
        # --- export ---
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "savefig.transparent": False,
    }
    if usetex:
        rc.update({
            "text.usetex": True,
            "font.serif": ["Times", "Computer Modern Roman"],
            "text.latex.preamble": r"\usepackage{amsmath}\usepackage{siunitx}",
        })
    else:
        rc.update({
            "text.usetex": False,
            "mathtext.fontset": "cm",     # Computer Modern-like math glyphs
            "font.serif": ["DejaVu Serif", "Times New Roman", "Computer Modern Roman"],
        })
    plt.rcParams.update(rc)


def save_fig(fig, path_stem: str, formats=("pdf", "png")):
    """Save to multiple formats from one figure. PDF (vector) is the submission artefact;
    PNG is a quick preview. `path_stem` has no extension."""
    import os
    os.makedirs(os.path.dirname(path_stem) or ".", exist_ok=True)
    out = []
    for fmt in formats:
        p = f"{path_stem}.{fmt}"
        fig.savefig(p, format=fmt)
        out.append(p)
    return out


if __name__ == "__main__":
    import numpy as np

    apply_paper_style()
    x = np.linspace(0, 10, 200)
    fig, ax = plt.subplots(figsize=fig_size("column", venue="neurips"))
    for i, lbl in enumerate(["Ours", "Baseline A", "Baseline B"]):
        ax.plot(x, np.sin(x + i) / (1 + 0.1 * i), label=lbl)
    ax.set_xlabel("Training step ($\\times 10^3$)")
    ax.set_ylabel("Accuracy")
    ax.legend(loc="lower right")
    paths = save_fig(fig, "_paper_style_demo")
    print("wrote:", paths)
