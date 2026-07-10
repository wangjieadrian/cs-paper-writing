# Polishing module — sharpen prose without inflating claims (merged)

Unified polishing capability. Two sources:

- **`cs/`** — the CS/AI polishing engine: **calibrate language to evidence**, then three
  composable revision directives (A verb up-levelling, B de-hyperbole + syntactic
  complexification + critical stance, C claim/number triple-anchoring), calibrated verb/
  quantifier palettes, section skeletons, reviewer pre-emption, grep/python audit hooks.
- **`nature/`** — the Nature-leaning writing-strategy layer: paper-type playbooks,
  per-section jobs and failure modes, curated Nature/Nat-Comms patterns, Academic-Phrasebank
  phrase support, and a self-contained **LaTeX layout/排版** fixer.

Governing principle (both agree): **polishing sharpens language and enforces consistency; it
never inflates a claim beyond its evidence.** Preserve contributions, numbers, attributions,
and the *strength* of every claim.

**Literature grounding (mandatory for prose polish):** do **not** polish from memory alone.
Before Path 1, run `literature-grounding.md`: live-search related authoritative papers →
close-read matching sections (structure, rhetoric, grammar) → build a Style card → then
apply Path 1 under that card. Reuses `modules/search` and `modules/reader`.

---

## Prime directive: calibrate language to evidence (from cs)

Before any edit, classify the evidence behind each claim and match the register:

| Evidence | Allowed register | Forbidden |
| :-- | :-- | :-- |
| Proof / controlled experiment | shows, implies, establishes, outperforms by X | — |
| Strong empirical (multi-seed) | demonstrates, yields, achieves | proves (unless formal) |
| Correlational / single-seed | suggests, indicates, is consistent with, we attribute | shows, proves |
| Failed significance test (p>α) | is statistically indistinguishable from | comparable to, on par |
| Speculation | we hypothesise, we conjecture, we posit | anything in the abstract |

Never relax a paired-test claim into a vague one, and never upgrade a verb past its evidence
ceiling. Full detail: `cs/vocabulary.md`, `cs/ORIGINAL-SKILL.md`.

---

## Workflow

Pick the path from the request:

### Path 0 — literature grounding (default before Path 1)

**Required** for polish / revise / 润色 / 改写 of any section or full manuscript, unless the
user explicitly opts out or already supplies ≥2 style-exemplar PDFs/DOIs.

1. Read and follow [`literature-grounding.md`](literature-grounding.md) end-to-end.
2. Live-search (MCP via `modules/search`, WebSearch, WebFetch/arXiv/PDF) for **3–5** recent
   authoritative papers matched to the draft’s topic + target venue.
3. Close-read the **same section(s)** being polished in each exemplar (plus abstract/intro):
   paragraph jobs, rhetorical moves, grammar/register, negative patterns.
4. Emit a **Style card**; keep it in force for Path 1.
5. If search fails, **stop and report** — do not invent exemplars or “remember” papers.

Skip Path 0 only for Path 2 (layout) or an explicit offline/skip request (state that the
polish is then ungrounded).

### Path 1 — prose polish (default)

1. **Complete Path 0** (Style card ready).
2. Run the **nature router** to set writing strategy: read `nature/manifest.yaml`,
   detect axes (`paper_type` / `section` / `language` / `journal`), load only the matching
   fragments + `always_load` core. This gives the section job, paragraph logic, and
   journal/language framing (`nature/MODULE.md`).
3. Apply the **cs three directives in order** (order depends on section — see table),
   **constrained by the Style card** (see `literature-grounding.md` Step 4):
   - **Structure first** if the Style card shows a skeleton mismatch — re-paragraph without
     inventing claims/numbers.
   - **A — Verb up-levelling**: sharpen verbs, preserve claim strength; prefer verbs attested
     in the Style card; downgrade over-strong verbs (rigor protection). Palette in
     `cs/vocabulary.md`.
   - **B — De-hyperbole + complexify + critical stance**: scope/quantify intensifiers;
     match exemplar sentence complexity for that section (not abstract/topic/captions);
     add critical-stance markers. Recheck page count after B (+30–50% body words).
   - **C — Claim/number triple-anchoring**: every headline number consistent (same units) in
     ≥3 of {abstract, intro, results, discussion, conclusion}; abstract numbers grep-traceable
     to a non-abstract section or on-disk log. Exemplars never override the user’s numbers.
4. Self-audit: `cs/audit.md` checklist + grep/python hooks; nature `references/` for
   phrasebank alternatives or a stricter style pass.
5. End the reply with a short **Grounding note** (exemplars used + structural/register
   choices driven by them + any search limits).

### Composition — which directive first
| Section | Order |
| :-- | :-- |
| Freshly drafted Method | A → B → C |
| Intro / Abstract | B → A → C |
| Engineering-recipe / key-results | C → A → B |
| Rebuttal sentences | A only |
| Final pre-submission pass | A → B → C → self-audit |

Run **C last** in any multi-directive pass (A and B relocate numbers).

### Path 2 — LaTeX layout / 排版 fix (not wording)
If the user wants *placement* fixed — loose/sparse pages, stranded headings, figures that
don't fill/split the page, "Float too large", multi-panel arrangement, sparse Supplementary —
**skip Path 0 and the prose axes** and load `nature/references/latex-layout.md` directly.
Compile and visually inspect rendered pages before and after; never judge layout from `.tex`
alone.

---

## Reference map (read on demand)

- **Literature-grounded polish protocol (Path 0)** → `literature-grounding.md`
- Live search router → `../search/MODULE.md` (+ MCP / WebSearch / WebFetch)
- Close-read / PDF-HTML intake → `../reader/MODULE.md`
- Verb tiers, de-hyperbole table, quantifier/units palettes, before→after → `cs/vocabulary.md`
- Section skeletons + argument-logic + caption style → `cs/structure.md`
- Self-audit checklist + reviewer pre-emption + audit hooks + venue notes → `cs/audit.md`
- Writing-strategy core, failure-mode diagnosis, per-section jobs, journal/language fragments → `nature/static/`, `nature/manifest.yaml`
- Phrasebank phrase-level support / stricter style guardrails → `nature/references/`
- LaTeX layout/排版 fixer → `nature/references/latex-layout.md`

## Venue adaptation (from cs)

- **Elsevier/applied (EAAI, ESWA, KBS)**: explicit AI-contribution vs engineering-application
  split, Highlights, CRediT/competing-interest/funding/data/gen-AI statements, Harvard `\citep`.
- **ML/CV (ICLR, NeurIPS, CVPR, AAAI)**: numeric citations, page limits, anonymity,
  reproducibility checklist; claim-evidence calibration mandatory.
- Always: no undefined acronyms in title/abstract; declare the table bold convention.
  Path 0 exemplars should prefer the same venue family when ranking search hits.
