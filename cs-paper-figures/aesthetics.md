# Top-venue aesthetics & export

## Color

**Categorical** → Okabe-Ito (colorblind-safe, Wong 2011 *Nature Methods*). Hex, in cycle order:

| Order | Name | Hex | Note |
| :-- | :-- | :-- | :-- |
| 1 | Blue | `#0072B2` | "Ours" / protagonist |
| 2 | Vermillion | `#D55E00` | strongest contrast vs blue |
| 3 | Bluish green | `#009E73` | |
| 4 | Reddish purple | `#CC79A7` | |
| 5 | Orange | `#E69F00` | |
| 6 | Sky blue | `#56B4E9` | |
| 7 | Yellow | `#F0E442` | fills only — invisible as thin lines |
| 8 | Black | `#000000` | reference lines / text |

Rules: ≤ 6 colors per figure; if you need more, you have too many series — facet instead.
Encode "Ours" with both color *and* a distinct marker/linestyle so it survives grayscale
printing. Test grayscale: `convert fig.pdf -colorspace Gray gray.pdf` (or print preview).

**Continuous** → perceptually uniform: `viridis`/`cividis` (sequential), `magma`/`inferno`
(emphasis on highs). **Diverging signed data** → `RdBu_r`/`PRGn` centered at 0 (`vmin=-v,vmax=v`).
**Never** `jet`, `rainbow`, `hsv` — non-uniform and not colorblind-safe.

## Fonts & math

- Final on-page size **7–9pt**; the helper uses 8pt base, 7pt ticks. Match the 10pt body — a
  reviewer should not notice a font-size jump between text and figure.
- `mathtext.fontset='cm'` (default) gives Computer-Modern-like math without LaTeX. For an exact
  match to a Times/CM paper, `apply_paper_style(usetex=True)` (needs latex+dvipng on PATH).
- Use math mode in labels: `$\alpha$`, `$\times 10^{3}$`, `$\mathcal{L}$`, units with `\,`.
- One typeface family throughout all figures in the paper (consistency reads as polish).

## Sizing per venue (text/column width, inches)

| Venue | Single column | Double / full text | Layout |
| :-- | :-- | :-- | :-- |
| NeurIPS / ICLR | 5.5 | 5.5 | single-column body |
| ICML | 3.25 | 6.75 | two-column |
| CVPR / ICCV / ECCV | 3.25 | 6.875 | two-column |
| AAAI | 3.3 | 7.0 | two-column |
| TPAMI / IEEE | 3.5 | 7.16 | two-column |
| Elsevier (mm) | 90mm (3.54) | 190mm (7.48) | varies |

Build at the real width; in LaTeX use `\includegraphics[width=\linewidth]{fig.pdf}` (or
`figure*` + `\textwidth` for double). If you set `width=0.8\linewidth`, build with `frac=0.8`.

## Error bars / bands — semantics (state in caption)

- ±1 std: spread of the data. 95% CI: uncertainty of the mean (`1.96·std/√n`). IQR: robust to
  outliers. Pick one, use it consistently across the paper, and name it in the caption.
- ≥ 3 seeds before claiming variance; with 1 seed, say "single run" — do not fake a band.
- Bars/markers without any variance indicator invite "no error bars" reviewer complaints.

## Legend, ticks, annotation

- Legend frameless (`frameon=False`), inside the plot if space allows, else above in one row
  (`ncol=`, `loc="upper center", bbox_to_anchor=(.5,1.15)`).
- Minimize ticks; label only meaningful values. Use `ax.margins(x=0.02)` to avoid clipped data.
- Annotate the single number that carries the claim (peak, crossover, final gap) directly on the
  plot rather than forcing the reader to the caption.
- Drop top/right spines (helper does this). No boxed axes unless the venue's own figures use them.

## Caption coupling

Figure caption = bold title noun phrase → setup parenthetical → **one interpretive take-home
sentence** → conventions ("Shaded band = 95% CI over 5 seeds.", "Lower is better."). A caption
that only describes axes ("Accuracy vs step.") gets revision requests at strict venues.

## Export pre-flight checklist

```
[ ] Saved as PDF (vector). PNG only for true bitmaps, at dpi=300.
[ ] No Type-3 fonts (helper sets pdf.fonttype=42). Verify:
       pdffonts fig.pdf      # every row should say "TrueType"/"Type 1"/"Type 1C", NEVER "Type 3"
[ ] Fonts embedded:
       pdffonts fig.pdf      # 'emb' column = 'yes' for every font
[ ] Physical size == target column/text width (no LaTeX upscaling that shrinks text).
[ ] Tick/label text ≥ 7pt at final size.
[ ] Colorblind-safe (Okabe-Ito / viridis) and legible in grayscale.
[ ] Tight bbox, pad 0.02in; no giant whitespace margins.
[ ] "Ours" distinguishable by color AND marker/linestyle.
```

If a PDF still shows Type-3 fonts (e.g. from a non-matplotlib source), post-process:
`gs -o fixed.pdf -dNoOutputFonts -sDEVICE=pdfwrite fig.pdf` (rasterizes text — last resort), or
re-open in Inkscape with "Replace PDF fonts by closest-named installed fonts" and re-save.

## Common reviewer figure complaints (pre-empt)

| Complaint | Fix |
| :-- | :-- |
| "Fonts too small / illegible when printed" | Build at column width, 7–9pt; never upscale in LaTeX. |
| "No error bars" | Add band/bars over ≥ 3 seeds; name the statistic in the caption. |
| "Can't tell methods apart (colorblind/grayscale)" | Okabe-Ito + distinct markers/linestyles. |
| "Misleading axis" | Don't truncate y silently; declare log scales; equal aspect for spatial data. |
| "Rainbow colormap" | Switch to viridis/cividis. |
| "Caption just describes axes" | Add the interpretive take-home sentence. |
| "Type-3 font upload rejected" | pdffonts check + Type-42 embedding. |
