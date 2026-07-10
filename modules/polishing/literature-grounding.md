# Literature-grounded polishing — mandatory pre-pass

**Do not polish from memory or from generic academic English alone.** Before Path 1
(prose polish), run this protocol: **live-search → select exemplars → close-read
matching sections → extract a style card → then polish.** The polish must be
*conditioned* on the style card; inventing “top-venue style” without retrieved
exemplars is a protocol failure.

This file is the operational contract. It reuses `modules/search` (retrieval) and
`modules/reader` (close reading), but the *purpose* here is **style/structure
grounding for the user’s draft**, not a literature review and not citation stuffing.

---

## When this runs

| Request | Grounding required? |
| :-- | :-- |
| Polish / revise / 润色 / 改写 any section or full paper | **Yes — default** |
| Draft a new section (`writing`) when user wants venue-matched register | **Yes** (same protocol) |
| LaTeX layout / 排版 only (Path 2) | No |
| User explicitly says “skip literature / no search / offline only” | Skip, and state that polish is ungrounded |
| User already supplies ≥2 exemplar PDFs/DOIs for style | Skip search; still run close-read + style card |

---

## Step 0 — Extract the query seed from the user’s manuscript

From the draft (title, abstract, intro, keywords, method nouns), write a short seed:

1. **Topic phrase** (2–6 words): the technical problem, not the paper’s brand name.
2. **Method family** (optional): e.g. 3DGS, diffusion, transformers, RLHF.
3. **Target venue / register**: NeurIPS / CVPR / TPAMI / Nature Comm / Elsevier / …
4. **Section(s) being polished**: abstract | intro | related work | method | experiments | discussion | conclusion.
5. **Time window**: default **last 2–3 years** for “latest”; widen only if the field is sparse.
6. **Authority filter**: prefer the venue the user targets, then peer venues of equal or higher prestige in the same area (e.g. CVPR↔ICCV↔ECCV; NeurIPS↔ICLR↔ICML; TPAMI↔IJCV).

State the seed in one short line to the user before searching (so they can correct topic/venue cheaply).

---

## Step 1 — Live literature search (must be real network I/O)

**Hard rule:** use live tools. Do **not** cite or “remember” papers from training data as
exemplars unless you have just retrieved them in this session and can point to a URL/DOI/arXiv id.

### Preferred tool chain (try in order until you have enough candidates)

1. **`modules/search`** — read `modules/search/MODULE.md` + `manifest.yaml`; run
   `multi-source-search` via MCP (CrossRef / arXiv / Scopus / ScienceDirect / PubMed as
   appropriate for the field). For CS/AI, **arXiv + CrossRef** are the usual first pair.
2. **WebSearch** — venue-scoped queries, e.g.
   - `"<topic>" site:openreview.net 2024 OR 2025`
   - `"<topic>" CVPR OR ICCV OR ECCV 2024 OR 2025 filetype:pdf`
   - `"<topic>" NeurIPS OR ICLR OR ICML 2024 OR 2025`
   - `"<topic>" IEEE TPAMI OR "Nature Communications" 2023..2026`
3. **WebFetch / arXiv abs+PDF / publisher HTML** — open the actual paper page or PDF.
4. Fallback script (no MCP): `modules/search/scripts/academic_search.py` if present.

### Query design

- Run **≥2 complementary queries** (problem-centric + method-centric).
- Prefer **peer-reviewed camera-ready / journal** over bare arXiv when both exist; keep a
  strong recent arXiv only if it is clearly the field’s reference implementation paper.
- Deduplicate by DOI / arXiv id / title.

### Selection quota

Keep **3–5 exemplar papers** (never 1). Ranking criteria, in order:

1. Topical closeness to the user’s claim (same problem + comparable setting).
2. Venue authority matching the target register.
3. Recency within the time window.
4. Section richness: the exemplar must *have* the section you are polishing (e.g. a short
   workshop abstract is useless for Method structure).

Output a compact **Exemplar shortlist** to the user before close-reading:

```
Exemplar shortlist (N):
1. Author et al., Venue Year — title — DOI/arXiv — why selected
2. ...
```

If search returns nothing usable, **stop and tell the user**; do not fake exemplars.

---

## Step 2 — Close-read matching sections (structure + grammar + rhetoric)

For each exemplar, retrieve the full text of the **same section(s)** being polished
(plus abstract + intro always, even if polishing Method — they set claim strength and
contribution grammar).

Use, as available:

- PDF text extraction / publisher HTML via WebFetch
- `modules/reader` fragments for PDF/HTML/DOI-arXiv intake when the source is messy
- Direct Read of a local PDF the user or search just saved

**Do not** stop at the abstract. For each exemplar × section, extract a structured note:

### A. Macro structure (paragraph jobs)

- How many paragraphs? What is the job of each (context → gap → claim → roadmap / setup →
  mechanism → training → complexity / …)?
- Where do contributions / hypotheses appear? Numbered list vs running prose?
- How are related works clustered (by task / by method / by failure mode)?
- Method: overview figure callout? formal definition order? loss before or after architecture?

### B. Micro rhetoric (moves you can reuse)

- Opening move of the section (problem first vs application first vs challenge first).
- Gap sentence pattern (what prior work fails to do — scoped, not theatrical).
- Claim / contribution verbs and their strength relative to evidence.
- Transition devices between paragraphs (however / in contrast / building on / here we …).
- Hedging and boundary language (scope, assumptions, limitations placement).

### C. Grammar & register (patterns, not plagiarism)

- Typical sentence length and subordination (especially Method/Experiments body).
- Preferred person/voice (we-propose vs nominalizations).
- How numbers, units, and comparisons are phrased in Results.
- Caption / table callout habits if Experiments is in scope.
- Notation introduction style (inline vs definition environment).

### D. Negative patterns (what *not* to copy)

- Field-specific hype the exemplars avoid.
- Structural dead ends (e.g. Related Work as annotated bibliography with no synthesis).

Write one **Exemplar card** per paper (short). Then merge into a single **Style card**
(next step). Quote at most a few short phrases as *pattern labels*; never paste long
passages into the user’s manuscript.

---

## Step 3 — Build the Style card (the polish conditioner)

Produce a single Style card before editing the user’s text:

```
## Style card
- Target venue / register: …
- Exemplars used: [1] … [2] … [3] …
- Section under polish: …
- Paragraph skeleton to emulate: (ordered job list, 4–8 bullets)
- Preferred claim verbs / comparison verbs: …
- Hedging / boundary habits: …
- Sentence complexity target: (abstract = short; method body = concessive/causal embedding OK)
- Number / unit / table-callout conventions: …
- Forbidden moves seen as non-idiomatic in exemplars: …
- Gaps vs user draft: (structure mismatches to fix first; grammar second)
```

Show the Style card to the user in compressed form (or full if they asked). Then proceed
to Path 1 in `MODULE.md` **with the Style card in force**.

---

## Step 4 — Polish under the Style card (how grounding changes Path 1)

Order remains the composition table in `MODULE.md` (A/B/C), but each directive is
**constrained**:

1. **Structure first when the Style card says the skeleton mismatches.** Re-paragraph /
   re-order jobs to match the exemplar skeleton *without* inventing new scientific claims
   or numbers. If evidence is missing for a move the exemplars make, flag it — do not fabricate.
2. **Directive A (verbs):** prefer verbs attested in the Style card’s register; still never
   upgrade past evidence.
3. **Directive B (de-hype + complexify + critical stance):** match exemplar sentence
   complexity for that section; do not complexify abstracts/captions; copy *habits*, not
   sentences.
4. **Directive C (numbers):** unchanged — triple-anchor; exemplars do not override the
   user’s numbers.
5. **Attribution:** if polish surfaces a need to cite an exemplar or a retrieved paper,
   add a real citation via `modules/citation` / `modules/search` verification — never a
   hallucinated reference.

After polish, a short **Grounding note** in the reply:

```
Grounded on: [1] Venue Year; [2] …; [3] …
Structural changes driven by exemplars: …
Register choices driven by exemplars: …
Search/read limitations (if any): …
```

---

## Anti-patterns (protocol failures)

| Failure | Why it fails |
| :-- | :-- |
| Polishing with “NeurIPS style” from memory only | Not literature-grounded |
| Using one old textbook paper as the sole exemplar | Not latest / not field-matched |
| Reading only abstracts | Misses section structure & grammar |
| Copying exemplar sentences into the draft | Plagiarism risk; skill forbids it |
| Changing the user’s numbers/claims to “sound like” exemplars | Violates calibrate-to-evidence |
| Padding Related Work with retrieved papers the user did not ask to cite | Scope creep; ask first |
| Skipping search because “I know this field” | Hard rule: live I/O required |

---

## Minimal checklist (tick before delivering polished prose)

```
[ ] Seed stated (topic / venue / section / time window)
[ ] Live search run (≥2 queries); shortlist of 3–5 exemplars with DOI/arXiv/URL
[ ] Matching sections close-read (structure + rhetoric + grammar)
[ ] Style card written and applied
[ ] Path 1 directives A/B/C run under the Style card
[ ] No invented citations; no pasted exemplar prose
[ ] Grounding note included in the reply
```
