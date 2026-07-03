# Figure-type recipes

Each recipe assumes `apply_paper_style()` was called. Pick the type that matches the *claim*.
Web-search the venue convention first (see the figures `MODULE.md` "Literature grounding").

## Learning / training curves (most common ML figure)

Claim: "method X converges faster / higher". Plot mean over seeds with a shaded band.

```python
import numpy as np
mean = runs.mean(0); lo, hi = np.percentile(runs, [25, 75], axis=0)  # IQR band (robust)
ax.plot(steps, mean, label="Ours")
ax.fill_between(steps, lo, hi, alpha=0.2, linewidth=0)
ax.set_xlabel("Step"); ax.set_ylabel("Val. accuracy")
```
- Always show a band (±1 std, 95% CI, or IQR) and **state which in the caption**. A single line
  with no variance reads as cherry-picked at top venues.
- Log-scale the x-axis for long training (`ax.set_xscale("log")`); use `$10^3$`-style ticks.
- Put "Ours" first in the cycle (blue) so it reads as the protagonist.

## Ablation / comparison bars

Claim: "each component contributes". Grouped bars, value labels, baseline reference line.

```python
ax.bar(x - w/2, ours, w, label="Ours"); ax.bar(x + w/2, base, w, label="Baseline")
ax.axhline(random_baseline, ls="--", lw=0.8, color="0.4")  # reference
ax.set_xticks(x); ax.set_xticklabels(labels, rotation=0)
ax.bar_label(ax.containers[0], fmt="%.1f", fontsize=6, padding=1)
```
- Start the y-axis at a meaningful baseline, **not necessarily 0**, but if you truncate, make it
  obvious and say so — a hidden truncated axis is a credibility hit.
- ≤ 6 bars per group; beyond that switch to a table or dot plot.
- Add error bars (`yerr=`) when you have variance; match the curve band semantics.

## Pareto / trade-off scatter (accuracy vs cost)

Claim: "we dominate the accuracy–efficiency frontier". Scatter + connect the frontier.

- x = cost (FLOPs / latency / params, often log), y = quality. Mark "Ours" with a distinct
  marker/size; annotate points with short labels (`ax.annotate`, small offset).
- Draw the Pareto frontier as a thin connecting line; shade the dominated region lightly.
- This is the highest-leverage efficiency-paper figure — invest in it.

## Heatmaps / attention maps

Claim: "the model attends to / correlates X with Y". Use a perceptually-uniform colormap.

```python
im = ax.imshow(M, cmap="viridis", aspect="auto"); fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
```
- `viridis`/`cividis` for sequential; `RdBu_r`/`PRGn` (diverging, centered at 0) for signed
  values — set `vmin=-v, vmax=v` so 0 is the neutral midpoint.
- Never `jet`/`rainbow` (perceptually non-uniform, not colorblind-safe).
- For attention overlays on images: export the overlay as PNG `dpi=300`; keep the colorbar.

## Confusion matrix

`imshow` + per-cell text; normalize by row (recall) and say so; annotate with `%`. Use a single
sequential colormap; keep class labels legible (rotate if needed).

## Scaling-law / power-law plots

Claim: "metric scales as a power law in N". Log-log axes; fit a line; show the exponent.
- `ax.set_xscale("log"); ax.set_yscale("log")`. Plot data as markers, fit as a line.
- Annotate the fitted slope/exponent in the legend or as text. Show the band of the fit.

## Qualitative image grids

Claim: "outputs look good / better". Tight grid, no axes, thin row/column labels.
```python
fig, axes = plt.subplots(r, c, figsize=fig_size("double", frac=1.0))
for a, img in zip(axes.ravel(), imgs): a.imshow(img); a.set_axis_off()
fig.subplots_adjust(wspace=0.02, hspace=0.02)
```
- Use `subplots_adjust`/`constrained_layout`, not large default gaps. Label rows (methods) and
  columns (inputs) once, on the edges. Keep all panels the same physical size.

## Architecture / system diagrams

Do **not** raster these. Prefer (in order): TikZ/PGF in the LaTeX source; draw.io / Excalidraw
exported to **PDF**; Inkscape SVG→PDF. Match the paper's font (Times/CM) and the Okabe-Ito
palette. Keep stroke widths ≥ 0.6pt. If you must mock one up, deliver an editable vector source,
not a flat PNG. (`GenerateImage` is for illustrative assets only, never for technical diagrams
that must be precise.)

## Multi-panel composite figures

Use `fig.subplots` / `GridSpec` / `constrained_layout=True`. Label panels `(a) (b) (c)` in the
top-left of each axis at the body font size. Keep a shared legend (one, outside or in a panel),
shared axis labels where sensible (`sharex/sharey`), and align y-labels (`fig.align_ylabels`).
