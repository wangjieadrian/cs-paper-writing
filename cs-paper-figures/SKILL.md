---
name: cs-paper-figures
description: >-
  Produce publication-quality figures and charts for computer-science / AI / ML
  papers (NeurIPS, ICLR, ICML, CVPR, AAAI, TPAMI, Elsevier) that match top-venue
  (顶刊/顶会) aesthetics: vector PDF with embedded Type-42 fonts, exact column
  sizing, colorblind-safe Okabe-Ito palette, Computer-Modern math, de-chartjunked
  axes, and caption-coupled layouts. Includes a ready-to-use matplotlib style
  helper and per-figure-type recipes (training curves, ablation bars, Pareto /
  scatter, heatmaps / attention maps, confusion matrices, scaling-law log-log,
  qualitative grids, architecture diagrams). Use when the user asks to draw,
  plot, design, or polish a paper figure / chart / 图表 / 配图 / 绘图, wants
  publication-ready or top-venue-style visuals, or asks how leading papers present
  a given figure type. Web-searches authoritative literature for figure
  conventions before drawing.
---

# CS Paper Figures

Generate figures that look like they came out of a top CS venue. Governing principle:
**a figure makes one claim, legibly, at print size, with no chartjunk.** Decide the claim
first; choose the figure type second; style and export last.

Companion to `cs-paper-polishing` (text) — together they cover CS paper writing.

## Workflow

```
[ ] 1. Define the claim (one sentence) + target venue + slot (column / full / double).
[ ] 2. Pick the figure type (see figure-types.md).
[ ] 3. Web-search authoritative conventions for that type (see "Literature grounding").
[ ] 4. Plot with scripts/paper_style.py (Type-42 fonts, Okabe-Ito, exact sizing).
[ ] 5. Export vector PDF + PNG preview; run the pre-flight checks (aesthetics.md).
[ ] 6. Write a caption-coupled take-home sentence (not an axis description).
```

## Literature grounding (do this before drawing)

The user expects figures to match how authoritative papers present results. Before plotting a
non-trivial figure, **web-search the convention** for that figure type and venue, e.g.:
- *"NeurIPS scaling law figure log-log shaded confidence band style"*
- *"CVPR ablation grouped bar chart figure convention"*
- *"attention map visualization figure paper colormap viridis"*

Extract: axis treatment, whether error bands/bars are shown and how (std vs CI vs IQR),
colormap choice, legend placement, annotation style. Then replicate the *convention*, not the
specific data. If the user names a reference paper, fetch its figure description to match.
Do not invent conventions when a dominant one exists.

## Quick start (matplotlib)

`scripts/paper_style.py` is the reliable path — use it rather than hand-setting rcParams:

```python
import sys; sys.path.insert(0, "<skill>/scripts")  # or copy paper_style.py into the repo
from paper_style import apply_paper_style, fig_size, save_fig, OKABE_ITO
import matplotlib.pyplot as plt

apply_paper_style()                                    # usetex=False default (no LaTeX needed)
fig, ax = plt.subplots(figsize=fig_size("column", venue="neurips"))
ax.plot(x, y, label="Ours")
ax.set_xlabel("Training step"); ax.set_ylabel("Accuracy")
ax.legend(loc="lower right")
save_fig(fig, "figs/curve")                            # -> figs/curve.pdf (+ .png)
```

Smoke-test the helper: `python scripts/paper_style.py` writes `_paper_style_demo.pdf/.png`.

## Non-negotiables (top-venue aesthetics)

1. **Vector PDF** for submission; PNG only as preview or for genuine bitmaps (photos, attention
   overlays) at `dpi=300`.
2. **Type-42 (TrueType) fonts** — `pdf.fonttype=42`, `ps.fonttype=42`. The matplotlib default
   (Type 3) is rejected by IEEE/ACM/ScholarOne/EDAS. The helper sets this.
3. **Size at creation, not via LaTeX scaling.** Build the figure at the physical column/text
   width so fonts render at the body size; in LaTeX use `\includegraphics[width=\linewidth]`.
   Widths: NeurIPS/ICLR 5.5in (single-column); CVPR/ICCV/ECCV 3.25in column / 6.875in double;
   AAAI 3.3 / 7.0; TPAMI/IEEE 3.5 / 7.16; Elsevier 90mm / 190mm. (`VENUE_WIDTHS` in the helper.)
4. **Final font size 7–9pt** so figure text matches 10pt body. Never ship 5pt tick labels.
5. **Colorblind-safe palette** (Okabe-Ito) for categories; **perceptually-uniform** colormaps
   (viridis / cividis / magma) for continuous data — never `jet`/`rainbow`.
6. **Match the body math font**: `mathtext.fontset='cm'` (default) or `usetex=True` for an exact
   Computer-Modern/Times match; use real LaTeX in axis labels (`$\times 10^3$`, `$\alpha$`).
7. **No chartjunk**: drop top/right spines, no 3D, no heavy gridlines, no redundant legends, no
   background fills. The helper applies this.

## Reference files

- `figure-types.md` — per-type recipes: line/learning curves with error bands, grouped/stacked
  ablation bars, Pareto & scatter, heatmaps & attention maps, confusion matrices, scaling-law
  log-log, qualitative image grids, architecture/system diagrams.
- `aesthetics.md` — color theory, fonts, per-venue sizing table, error-bar semantics, legend &
  annotation placement, multi-panel layout, caption coupling, and the export pre-flight checklist
  (Type-3 detection, font embedding, bbox).
- `scripts/paper_style.py` — importable styling helper (apply rcParams, `fig_size`, `save_fig`,
  `OKABE_ITO`, `VENUE_WIDTHS`). Execute its `__main__` for a smoke test.

## Tooling note

Default to **matplotlib** (most reproducible for CS venues). Use `seaborn` only for statistical
convenience plots, then re-apply `apply_paper_style()` afterwards (seaborn overrides rcParams).
For architecture/system diagrams, prefer vector tools (TikZ, draw.io export to PDF, or
Inkscape) over raster mockups — see `figure-types.md`. Do not use `GenerateImage` for data plots.
