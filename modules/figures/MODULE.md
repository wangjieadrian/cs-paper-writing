# Figures module — publication-grade scientific figures (merged)

Unified figure capability for `cs-paper-writing`. It fuses three sources:

- **`cs/`** — top CS-venue aesthetics (NeurIPS/ICLR/ICML/CVPR/AAAI/TPAMI/Elsevier):
  vector PDF, Type-42 fonts, exact column sizing, Okabe-Ito, Computer-Modern math,
  de-chartjunked axes, per-figure-type recipes, literature grounding.
- **`scipilot/`** — the *visualization-advisor* discipline: profile the data first, pick
  the chart from evidence, actively intercept the classic科研画图 mistakes, and close a
  visual-QA loop before export. Chinese-journal / CJK font support.
- **`nature/`** — the Nature figure *contract* (conclusion → evidence chain → archetype →
  export contract), design theory, the 10-panel chart atlas, and the QA contract. Supports
  a Python **or** R backend.

Governing principle (all three agree): **a figure makes one claim, legibly, at print size,
with no chartjunk.** Decide the claim first; profile the data; choose the type; style and
export last. The chart serves the scientific logic — aesthetic polish is subordinate.

---

## Backend gate (from nature)

Default to **Python (matplotlib/seaborn)** — the reproducible path for CS venues. Only switch
to **R (ggplot2/patchwork)** if the user's data/workflow is clearly R-native or they ask. If a
user with an R workflow has not chosen, ask once — *Python or R?* — and stop. Once selected,
the backend is exclusive for drawing, previewing, exporting, and QA. See
`nature/static/fragments/backend/` and `nature/references/backend-selection.md`.

The scripts under `scripts/` are the Python path. For R, follow `nature/references/r-workflow.md`.

---

## Unified workflow (do not skip steps)

```
[ ] 0. Define the claim (one sentence) + target venue + slot (column/full/double) + backend.
       Write the figure contract: conclusion → evidence chain → archetype → export contract
       (nature/references/figure-contract.md).
[ ] 1. Profile the data — python scripts/profile_data.py data.csv --group g
       (types / n per group / skew / outliers / correlation / first chart hints).
       Read scipilot/references/data_profiling.md if the report is unclear.
[ ] 2. Choose the chart type from EVIDENCE, not habit. Give a recommendation + 1–2 alternatives.
       - CS recipes: cs/figure-types.md (learning curves, ablation bars, Pareto, heatmaps,
         confusion matrices, scaling-law log-log, qualitative grids, architecture diagrams).
       - Data-driven decision tree: scipilot/references/chart_selection.md.
       - Nature archetypes / atlas: nature/references/chart-types.md, nature/references/common-patterns.md.
[ ] 3. INTERCEPT bad requests before drawing (advisor duty). If the request triggers a known
       pitfall (n<10 mean bars, dual-y, pie, 3D, truncated axis, rainbow, categorical line,
       one-figure-many-claims) — explain it, propose the better chart, let the user decide.
       Full lists: scipilot/references/viz_pitfalls.md (18) + cs/aesthetics.md reviewer table.
[ ] 4. Look up the venue/journal spec: column width (in/mm), font size, DPI, vector format.
       CS venues: cs/aesthetics.md sizing table. Journals: scipilot/references/journal_specs.md.
[ ] 5. Configure style, then plot at FINAL size (no post-scaling).
       - CS venues → from paper_style import apply_paper_style, fig_size, save_fig, OKABE_ITO
       - Journals / CJK → from setup_style import setup_style; setup_style(journal=..., lang=...)
[ ] 6. QA loop (three layers — all must pass):
       - Semantic: scipilot/references/viz_pitfalls.md (chart/color/error choices).
       - Formal: scipilot/references/publication_checklist.md + cs/aesthetics.md pre-flight
         (Type-42, embedded fonts, size, >=7pt, colorblind+grayscale, tight bbox).
       - Visual: visual_qa.render_preview → visual_qa.audit_layout (missing glyphs / clipped
         text / tick overlap) → Read the PNG and check against nature QA + scipilot
         visual_review.md (legend over data, panel-label alignment, grayscale separability)
         → fix → re-render until clean.
[ ] 7. Export vector PDF/SVG (+PNG preview, +grayscale). export_figure(...) then
       python scripts/check_figure.py --strict. Write a caption-coupled take-home sentence.
```

---

## Non-negotiables (superset of all three)

1. **Vector PDF/SVG** for submission; PNG/TIFF only for true bitmaps (photos, attention
   overlays, micrographs) at dpi=300–600. Never JPEG for data figures.
2. **Type-42 (TrueType) fonts** embedded (`pdf.fonttype=42`, `ps.fonttype=42`). Type-3 is
   rejected by IEEE/ACM/ScholarOne/EDAS. `apply_paper_style()`/`setup_style()` set this. Verify
   with `pdffonts` (no "Type 3", `emb=yes`).
3. **Size at creation, not via LaTeX scaling.** Build at the physical column/text width;
   `\includegraphics[width=\linewidth]`. Widths in cs/aesthetics.md (CS venues) and
   scipilot/references/journal_specs.md (journals).
4. **Final font 7–9pt**, minimum ≥6pt, matching ~10pt body.
5. **Colorblind-safe** categorical palette (Okabe-Ito / seaborn `colorblind`) + redundant
   encoding (marker/linestyle); **perceptually-uniform** colormaps (viridis/cividis/magma;
   RdBu_r/PRGn for signed) — never jet/rainbow. Ship a grayscale check.
6. **Match the body math font** (`mathtext.fontset='cm'` or usetex); real LaTeX in labels.
7. **No chartjunk**: no top/right spines, no 3D, no heavy grid, no redundant legends.
8. **Error/variance always disclosed** in the caption: statistic (SD/SEM/95% CI/IQR), n,
   test + correction, significance symbols. ≥3 seeds before claiming a band.
9. **Caption coupling**: bold title noun phrase → setup → one interpretive take-home sentence
   → conventions. Never a bare axis description.

---

## Scripts (`scripts/`)

| Script | Role | Source |
| :-- | :-- | :-- |
| `paper_style.py` | CS-venue matplotlib style: `apply_paper_style`, `fig_size`, `save_fig`, `OKABE_ITO`, `VENUE_WIDTHS` | cs |
| `setup_style.py` | Journal presets + CJK-font config + SciencePlots wrapper: `setup_style(journal, lang, serif_for_zh)` | scipilot |
| `profile_data.py` | EDA: column types / n / distribution / outliers / correlation / first chart hints | scipilot |
| `export_figure.py` | Multi-format export at final size + grayscale preview | scipilot |
| `check_figure.py` | File compliance (format / DPI / font embedding), `--strict` | scipilot |
| `layout_tools.py` | Panel-label alignment + constrained/tight layout fallback | scipilot |
| `visual_qa.py` | Render PNG preview + programmatic audit (missing glyph / clip / tick overlap) | scipilot |

Smoke-test: `python scripts/paper_style.py` (writes a demo PDF/PNG).

## Reference map (read on demand — do not load all)

- CS venue aesthetics + export pre-flight → `cs/aesthetics.md`
- CS per-figure-type recipes → `cs/figure-types.md`
- Data profiling report reading → `scipilot/references/data_profiling.md`
- Chart selection decision tree + "same data, different claim → different chart" → `scipilot/references/chart_selection.md`
- 18 visualization pitfalls (self-audit) → `scipilot/references/viz_pitfalls.md`
- Journal specs (width/font/DPI/CJK fonts) → `scipilot/references/journal_specs.md`
- 9 plot recipes with code → `scipilot/references/plot_recipes.md`
- Publication compliance checklist → `scipilot/references/publication_checklist.md`
- Visual review — AI reads the PNG, 8-item checklist + fix loop → `scipilot/references/visual_review.md`
- Nature figure contract → `nature/references/figure-contract.md`
- Nature Python API / R workflow / design theory / chart types / QA contract → `nature/references/*`, `nature/manifest.yaml`
- Chart atlas (10 curated reference panels) → `nature/assets/chart-atlas/`

## CJK / Chinese-journal support (from scipilot)

`setup_style(lang='zh')` resolves a CJK font (`Noto Sans CJK SC` > `Source Han Sans SC` >
`SimHei` > `Microsoft YaHei`) and fixes the minus-sign box (`axes.unicode_minus=False`). For
Chinese journals wanting 宋体正文 + Times New Roman 数字, pass `serif_for_zh=True`. See
`scipilot/references/journal_specs.md`.
