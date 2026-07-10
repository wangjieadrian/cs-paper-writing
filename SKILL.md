---
name: cs-paper-writing
description: >-
  End-to-end skill for writing computer-science / AI / ML papers for top venues
  (NeurIPS, ICLR, ICML, CVPR, AAAI, TPAMI, Elsevier) and Nature-family / high-impact
  journals. One entry point that internally routes to every stage of the paper
  lifecycle, so you never need a separate skill: DRAFTING sections (abstract, intro,
  related work, method, experiments, discussion, conclusion, title) from claims/results/
  notes or Chinese drafts; POLISHING / revising / de-hyping prose to top-venue register
  without inflating claims (verb up-levelling, de-hyperbole, claim/number consistency,
  Nature writing strategy, LaTeX layout/排版 fixes) — and, by default before polishing,
  LIVE literature search for recent authoritative related papers, close-reading of matching
  sections for structure/grammar/rhetoric, then Style-card-conditioned revision;
  FIGURES — publication-grade data
  visualization (matplotlib/seaborn or R), data profiling, chart selection, pitfall
  interception, Type-42 vector export, colorblind-safe palettes, multi-panel, CJK/Chinese
  journals, visual QA loop; LITERATURE SEARCH & citation verification (PubMed/CrossRef/
  arXiv/Scopus), reference-file conversion (.nbib/.ris/.bib/EndNote); CITATIONS — add
  strict Nature/CNS or CS references to text; REVIEWER RESPONSE letters / rebuttals /
  返修; pre-submission mock PEER REVIEW; paper READING / translation / 中英文对照 /
  精读; DATA availability statements & FAIR metadata; paper-to-PATENT drafting; paper-to-
  PPT / 组会 / 文献汇报 slides. Use for any request about academic/scientific/paper writing,
  论文写作、论文润色、改写、学术写作、SCI写作、科研绘图、论文配图、图表、可视化、文献检索、
  查文献、引用、参考文献、审稿意见回复、投稿前自审、论文翻译、精读、数据可用性声明、
  专利、论文做PPT、文献汇报. For polishing/润色, by default first search and close-read
  related authoritative papers, then revise. When the task spans stages, run the stages in order.
---

# CS Paper Writing — unified skill (router)

One skill that covers the whole CS / AI paper lifecycle. It **consolidates** the former
`cs-paper-figures` + `cs-paper-polishing` skills and the full Nature-family + scipilot
figure skills, so a single invocation can handle any paper task. Each capability lives under
`modules/<name>/`; this file only routes. **Read the target module's `MODULE.md` (or router)
before doing the work — do not act from memory.**

## Routing table

| The user wants to… | Module | Entry file |
| :-- | :-- | :-- |
| Draft / restructure / plan a section or whole manuscript | `writing` | `modules/writing/MODULE.md` (+ `manifest.yaml`) |
| Polish / revise / de-hype prose (default: live-search related papers → close-read → Style card → polish); LaTeX layout/排版 fixes | `polishing` | `modules/polishing/MODULE.md` (+ `literature-grounding.md`) |
| Make / revise / audit a data figure, chart, or multi-panel | `figures` | `modules/figures/MODULE.md` |
| Search literature; verify a citation; convert .nbib/.ris/.bib | `search` | `modules/search/MODULE.md` (+ MCP server) |
| Add strict Nature/CNS or CS citations to a passage | `citation` | `modules/citation/MODULE.md` |
| Write a reviewer response / rebuttal / 返修 letter | `response` | `modules/response/MODULE.md` |
| Get a pre-submission mock peer review | `reviewer` | `modules/reviewer/MODULE.md` |
| Read / translate a paper (中英对照, figure-aware) | `reader` | `modules/reader/MODULE.md` |
| Write a Data Availability statement / FAIR metadata | `data` | `modules/data/MODULE.md` |
| Convert a paper into a Chinese invention patent draft | `patent` | `modules/patent/MODULE.md` |
| Turn a paper into a Chinese PPTX (组会/文献汇报) | `ppt` | `modules/ppt/MODULE.md` |

## How to route

1. **Classify the task** against the table. If it maps to several stages (e.g. "draft the
   method, then polish it, then make the ablation figure"), handle them **in lifecycle order**:
   writing → figures → polishing → citation/search → data → response/reviewer → reader → ppt/patent.
2. **Open that module's `MODULE.md`** and follow it. Nature-derived modules (`writing`,
   `polishing/nature`, `figures/nature`, `citation`, `search`, `response`, `data`, `patent`,
   `ppt`) use a router + `manifest.yaml` + `static/` + `references/` split — read the manifest,
   load only the fragments the request selects, and pull `references/` on demand.
3. **Polishing / drafting for venue register:** before rewriting prose, run Path 0 in
   `modules/polishing/literature-grounding.md` (live search → close-read exemplars → Style
   card). Do not polish from memory alone. Skip only if the user opts out or supplies exemplars.
4. **Ambiguous?** Ask one concise question (e.g. figures: *Python or R?*; writing/polishing:
   *which section / target venue?*). Do not guess when the choice changes the output.
5. Keep the cross-cutting stance below.

## Cross-cutting stance (applies to every module)

- **Calibrate claims to evidence.** Never inflate a contribution or a number past what the
  data supports; preserve the *strength* of each claim (see `polishing`).
- **Numbers are triple-anchored and traceable** across abstract / intro / results /
  discussion / conclusion, identical units everywhere.
- **Figures make one claim, legibly, at print size, no chartjunk** — vector, Type-42,
  colorblind-safe, error semantics disclosed (see `figures`).
- **Ground in sources, don't fabricate.** For citations/search/reader/reviewer/response,
  use the module's real source basis and MCP tools; flag missing evidence rather than inventing it.
- **Ground polish in live literature.** Retrieve and close-read recent authoritative related
  papers before polishing; condition structure/grammar on a Style card; never invent exemplars
  or paste their prose (see `modules/polishing/literature-grounding.md`).
- **Respect the user's language.** Chinese in, Chinese-aware handling out (CJK fonts,
  zh-to-en drafting, 中英对照, etc.).

## Layout

```
cs-paper-writing/
├── SKILL.md                     # this router — the single entry point
├── README.md
└── modules/
    ├── figures/                 # MERGED: cs-paper-figures + scipilot + nature-figure
    │   ├── MODULE.md            # unified figure workflow
    │   ├── scripts/             # paper_style + profile_data/setup_style/export_figure/…
    │   ├── cs/  scipilot/  nature/
    ├── polishing/               # MERGED: cs-paper-polishing + nature-polishing
    │   ├── MODULE.md
    │   ├── literature-grounding.md  # live search → close-read → Style card → polish
    │   ├── cs/  nature/
    ├── writing/   citation/   search/   response/
    ├── reviewer/  reader/     data/     patent/    ppt/
```
