# cs-paper-writing

A **single** [Cursor Agent Skill](https://docs.cursor.com/) that covers the whole
computer-science / AI / ML paper lifecycle for **top venues** (NeurIPS, ICLR, ICML, CVPR,
AAAI, TPAMI, Elsevier) and Nature-family / high-impact journals. It consolidates what used to
be several separate skills — the CS paper figures + polishing skills and the full Nature-family
writing/figure/citation/review skills plus the scipilot figure advisor — into **one entry
point** (`SKILL.md`) that routes internally to the right stage. You no longer invoke different
skills for drafting, polishing, figures, citations, review, etc.

## What it does

| Stage | Module | Capability |
| :-- | :-- | :-- |
| **Draft** | `writing` | Draft/restructure abstract, intro, related work, method, experiments, discussion, conclusion, title — from claims/results/notes or a Chinese draft. |
| **Polish** | `polishing` | Sharpen prose to top-venue register without inflating claims (verb up-levelling, de-hyperbole, claim/number triple-anchoring, Nature writing strategy, LaTeX layout/排版). **Default Path 0:** live-search recent authoritative related papers → close-read matching sections (structure/grammar/rhetoric) → Style card → then polish (`literature-grounding.md`). |
| **Figures** | `figures` | Publication-grade data viz (matplotlib/seaborn or R): data profiling, evidence-driven chart selection, pitfall interception, Type-42 vector export, colorblind-safe palettes, multi-panel, CJK/Chinese journals, visual-QA loop. |
| **Search** | `search` | Multi-source literature search + citation verification (PubMed/CrossRef/arXiv/Scopus via MCP) and `.nbib/.ris/.bib`/EndNote conversion. |
| **Cite** | `citation` | Add strict Nature/CNS or CS references to a passage. |
| **Respond** | `response` | Point-by-point reviewer response / rebuttal / 返修 letters. |
| **Review** | `reviewer` | Pre-submission mock peer review (referee perspective). |
| **Read** | `reader` | Full-paper 中英文对照, figure/table-aware reading & translation. |
| **Data** | `data` | Data Availability statements + FAIR metadata + repository selection. |
| **Patent** | `patent` | Convert a paper into a Chinese invention-patent draft. |
| **Slides** | `ppt` | Turn a paper into a Nature-style Chinese PPTX (组会 / 文献汇报). |

## Architecture

`SKILL.md` is a short **router**: it classifies the task, then opens the target
`modules/<name>/MODULE.md` and follows it. Nature-derived modules keep their router +
`manifest.yaml` + `static/` + `references/` split, so only the fragments a request needs enter
context. The `figures` and `polishing` modules are **genuine merges** of the CS and
Nature/scipilot sources with a single unified workflow each.

```
cs-paper-writing/
├── SKILL.md                     # single entry point (router)
├── README.md · LICENSE
└── modules/
    ├── figures/                 # cs-paper-figures + scipilot-figure + nature-figure
    │   ├── MODULE.md
    │   ├── scripts/             # paper_style, profile_data, setup_style, export_figure,
    │   │                        #   check_figure, layout_tools, visual_qa
    │   ├── cs/ · scipilot/ · nature/
    ├── polishing/               # cs-paper-polishing + nature-polishing
    │   ├── MODULE.md · literature-grounding.md · cs/ · nature/
    ├── writing/  citation/  search/  response/
    ├── reviewer/ reader/    data/    patent/   ppt/
```

Note: nested modules use `MODULE.md` (not `SKILL.md`) so the whole repo installs as **one**
skill rather than being discovered as many. The `figures/nature` module excludes the bulky
`figures4papers` example gallery from the upstream skill to keep the repo lean; its curated
10-panel chart atlas is retained under `modules/figures/nature/assets/chart-atlas/`.

## Install

Clone into your Cursor personal skills directory as a single skill folder:

```bash
git clone https://github.com/wangjieadrian/cs-paper-writing.git ~/.cursor/skills/cs-paper-writing
```

Project-scoped install: copy the folder into `.cursor/skills/` inside the project.
The literature-search module ships an optional MCP server — see
`modules/search/README.md` / `modules/search/install.sh` to enable it.

## Usage

Just describe the task in any project — the skill auto-loads from its description and routes
internally:

- *"Polish this Method section"* / *"润色这段方法"* → `polishing`
- *"Draw an ablation bar chart for CVPR"* / *"画一张消融柱状图"* → `figures`
- *"Draft the introduction from these contributions"* / *"帮我写引言"* → `writing`
- *"Respond to reviewer 2"* / *"回复审稿人"* → `response`
- *"Read and translate this paper"* / *"精读并翻译这篇论文"* → `reader`

## Credits

Merged from: `cs-paper-figures` and `cs-paper-polishing` (this repo's originals),
the `nature-*` skill family, and `scipilot-figure-skill`. Individual module docs and
licenses are preserved under `modules/`.

## License

MIT — see [LICENSE](LICENSE).
