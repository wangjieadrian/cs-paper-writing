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

### Path 1 — prose polish (default)
1. Run the **nature router first** to set writing strategy: read `nature/manifest.yaml`,
   detect axes (`paper_type` / `section` / `language` / `journal`), load only the matching
   fragments + `always_load` core. This gives the section job, paragraph logic, and
   journal/language framing (`nature/MODULE.md`).
2. Apply the **cs three directives in order** (order depends on section — see table):
   - **A — Verb up-levelling**: sharpen verbs, preserve claim strength; downgrade over-strong
     verbs (rigor protection). Palette + do-NOT-upgrade list in `cs/vocabulary.md`.
   - **B — De-hyperbole + complexify + critical stance**: scope/quantify intensifiers;
     complexify Method/Experiments/Discussion body sentences (not abstract/topic/captions);
     add critical-stance markers. Recheck page count after B (+30–50% body words).
   - **C — Claim/number triple-anchoring**: every headline number consistent (same units) in
     ≥3 of {abstract, intro, results, discussion, conclusion}; abstract numbers grep-traceable
     to a non-abstract section or on-disk log.
3. Self-audit: `cs/audit.md` checklist + grep/python hooks; nature `references/` for
   phrasebank alternatives or a stricter style pass.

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
**skip the prose axes** and load `nature/references/latex-layout.md` directly. Compile and
visually inspect rendered pages before and after; never judge layout from `.tex` alone.

---

## Reference map (read on demand)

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
