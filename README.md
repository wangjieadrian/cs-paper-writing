# cs-paper-writing

General-purpose [Cursor Agent Skills](https://docs.cursor.com/) for writing
computer-science / AI / ML papers aimed at **top venues** (NeurIPS, ICLR, ICML,
CVPR, AAAI, TPAMI, and Elsevier journals such as EAAI). The skills encode a
venue-agnostic methodology — calibrate language to evidence, sharpen without
inflating, and enforce consistency — distilled from top-venue author guides and
reference papers.

## Skills

| Skill | What it does |
| :-- | :-- |
| **`cs-paper-polishing`** | Polish, revise, and self-audit manuscripts (text). Three composable revision directives — verb up-levelling, de-hyperbole + syntactic complexification + critical stance, and claim/number consistency anchoring — plus calibrated vocabulary palettes, section skeletons, reviewer pre-emption, and grep/python audit hooks. |
| **`cs-paper-figures`** | Produce publication-quality figures matching top-venue aesthetics: vector PDF with embedded Type-42 fonts, exact column sizing, colorblind-safe Okabe-Ito palette, Computer-Modern math, de-chartjunked axes. Ships a ready-to-use matplotlib style helper and per-figure-type recipes. |

## Install

Clone (or copy) the skill folders into your Cursor personal skills directory:

```bash
git clone https://github.com/wangjieadrian/cs-paper-writing.git
cp -r cs-paper-writing/cs-paper-polishing ~/.cursor/skills/
cp -r cs-paper-writing/cs-paper-figures   ~/.cursor/skills/
```

Project-scoped install instead (shared with a repo): copy into `.cursor/skills/`
within the project. See the
[Cursor skills docs](https://docs.cursor.com/) for details.

## Usage

Invoke by name or describe the task in any project:

- *"Use cs-paper-polishing to polish this Method section"* / *"用 cs-paper-polishing 润色这段"*
- *"Use cs-paper-figures to draw an ablation bar chart"* / *"用 cs-paper-figures 画一张图"*

Each skill auto-loads from its description when the task matches (polishing,
revising, 润色/改写, drawing figures, 图表/绘图, pre-submission audits, etc.).

## Layout

```
cs-paper-polishing/
├── SKILL.md          # workflow + the 3 revision directives
├── vocabulary.md     # verb tiers, de-hyperbole table, quantifier/units palettes
├── structure.md      # section skeletons + argument-logic patterns
└── audit.md          # self-audit checklist + reviewer pre-emption + audit hooks

cs-paper-figures/
├── SKILL.md          # claim-first workflow + non-negotiables
├── figure-types.md   # per-figure-type recipes
├── aesthetics.md     # color/fonts/sizing + export pre-flight
└── scripts/
    └── paper_style.py # importable matplotlib publication-style helper
```

## License

MIT — see [LICENSE](LICENSE).
