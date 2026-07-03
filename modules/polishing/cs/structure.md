# Section skeletons & argument-logic patterns

Use these to verify a section is structurally complete before polishing its prose. Each
skeleton lists the *function* of each move so nothing is missing. Adapt slot-fillers to the
paper; drop venue-specific moves (engineering-application split, Highlights) for ML venues.

## Title

| Pattern | Function |
| :-- | :-- |
| **`<Mechanism>` for `<Goal>`: `<Sub-claim>`** | Mechanism + application + scope in one line. Safest default. |
| **`<Adjective Method>`: `<Means>`** | Promise + means; works when application is implicit. |
| **`<Surprising Finding>`: `<Mechanism>`** | Headline-finding-as-title. |
| **`<Negative-Result Header>`: `<What was tested>`** | Honest negative framing; pair with a constructive deliverable. |

No undefined acronyms in the title. For applied venues, do not drop the domain qualifier.

## Abstract (single paragraph; ML ≈ 150–200 words, Elsevier ≤ 250)

Move skeleton:
1. **Hook** — one sentence on the problem/deployment context.
2. **Gap** — quantitative cost or open question.
3. **Contribution lead-in** — *We design / propose / present <Method> …*.
4. **Mechanism** — one sentence on what is new.
5. **Evaluation declaration** — explicit protocol (datasets, metric, test, n).
6. **Findings lead-in** — *Three findings emerge…*.
7. **Quantitative claims** — 2–4 numbers, including the headline deliverable.
8. **Scope / artefact** — code, data, link.

Rules: cap statistics at ~30 words (test name + one discriminative number + one scope clause;
move Bonferroni / power / discordance to the body). Every number must trace to a body section.
If the headline finding is *negative* and your method is one of the compared methods,
**explicitly disambiguate** that your method is a family representative, not the failed
method — otherwise reviewers read "your method also lost". Define acronyms on first use.

## Highlights (Elsevier only; 3–5 bullets, ≤ 85 chars, present-tense, no undefined acronyms)

First three bullets answer: *what contribution / what evidence / what deliverable*.

## Introduction (5–7 paragraphs)

| ¶ | Move |
| :-: | :-- |
| 1 | **Deployment/problem hook** (where the technology lands; the bottleneck). |
| 2 | **Method-family review** (one paragraph naming the playing field). |
| 3 | **Gap / concurrent counter-evidence** (the gap this paper closes). |
| 4 | **Open questions** (what neither thread addresses). |
| 5 | **"In this paper we …"** proposal (≤ 2 declarative sentences). |
| 6 | **Contributions** (one numbered list, 4–5 self-contained items). |
| 7 | **(applied venues) AI-contribution vs application split**, mapping onto numbered items. |
| last | **Roadmap** (one sentence/section). |

Critical rule: **no inline `Section~\ref{}` / `Table~\ref{}` / `Figure~\ref{}` in the Intro
body** (motivation, gap, contributions). Each contribution item must read as a stand-alone
sentence — never *"see Section X for proof"*. The roadmap paragraph is the only sanctioned
place for forward refs. Inline forward refs in contributions signal "the contribution is not
self-evident". Do not re-derive abstract statistics here — one headline sentence suffices.

## Related Work

**Theme-based** (preferred): sub-heading per mechanism family; each theme 4–7 sentences,
**ending with how the proposed method differs** — *"In contrast to / Unlike / Different from
<prior>, we …"*. This closing move anchors reviewer trust; include it in every theme.
Keep neutral adjectives; use parenthetical `\citep` for author-year venues, `\citet` for
textually-integrated citations.

## Method

| Sub-section | Move |
| :-- | :-- |
| Problem setup | Define notation, frozen-vs-trained components, regime. |
| Core primitive | The mechanism enabling training/inference (e.g. differentiable selector). |
| Baseline component | Simpler comparator the reader needs first. |
| Headline contribution | One paragraph per design choice; each names the choice and the failure mode it fixes. |
| Faithful-port disclosure | Every gap between your port of a SOTA baseline and the original. |

Two moves often missed: (1) state the **deployment cost of the method itself** (params,
memory, wall-clock overhead) in the Method, not buried in experiments; (2) **acknowledge
alternatives in the Method**, before they surface as a reviewer FAQ.

## Experiments (expected order)

Datasets → backbone/setup → configurations → training protocol → metrics & statistical
protocol → latency/memory benchmark → main results table → headline-result analysis →
secondary/elbow analysis → latency/VRAM section → mechanistic verification (prove the
pathway is *active* when the result is null) → per-axis breakdown → limitations.

## Discussion (distinct from related work and conclusion)

Four moves: (1) **why-it-works hypothesis** (give *a* mechanism even if unproven);
(2) **reconciliation with prior claims** (when your number contradicts a published one,
decompose the plausible drivers and mark which are falsifiable); (3) **concurrent-literature
placement**; (4) **actionable deliverable** (a numbered recipe the reader can implement).

## Limitations & failure modes (≥ 4 entries; required at applied venues)

```
\begin{itemize}
\item \textbf{<L1>}: <explanation + future work>.
\item \textbf{<L2>}: <…>.
\item \textbf{<L3>}: <…>.
\item \textbf{<L4>}: <…>.
\item \textbf{<L5 sample-size / power constraint>}: <quantitative power statement>.
\end{itemize}
```

## Conclusion (3–5 sentences, no new content, no bullet list)

Restate problem → restate method + 1 mechanism → restate headline result(s) →
takeaway sentence → one forward-looking sentence (optional).

---

## Argument-logic patterns (reusable rhetorical moves)

- **Statistical-rigor-first motivation** — frame the universe of tests → the discriminative
  number → plain-English interpretation. Use when the central claim is the *absence* of an effect.
- **Deliverable framing** — give the practitioner number (throughput, latency, params) its own
  sentence; repeat it verbatim in §1, results, discussion (triple-anchoring).
- **Negative-result + constructive bundle** — pair a null/negative headline with a concrete
  deliverable in the same paragraph; this is what makes a null result publishable.
- **Method-family-level elevation** — evaluate ≥ 2 architecturally distinct comparators so a
  single-method null becomes a family-level finding ("would a different method break it?" → answered).
- **Faithful-port disclosure** — disclose every gap between your baseline port and the
  original; pre-empts straw-man-baseline complaints.
- **Power-bound framing for near-significant cells** — give the explicit power statement and the
  n that would resolve it; never "trending toward significance".
- **Mechanistic-verification appendix** — for a null result, show sanity checks proving the
  pathway is active, ruling out an implementation bug.
- **Reconciliation-with-larger-prior-number** — decompose the 3–4 plausible drivers, name each
  by mechanism, mark which you can falsify.
- **"Why this isn't just <obvious baseline>"** — one sentence per closely related prior method.
- **Surprising-finding** (use sparingly) — *Surprisingly, <family> all <uniform behaviour>,
  despite <axis of distinction>*. Must be genuinely unexpected given the related-work review.
- **Engineering recipe as numbered atomic steps** — each step one-sentence-actionable.

---

## Tables & figures

**Bold convention** — pick one and **declare it in the caption**; never mix across tables:
(1) per-row best across the comparison group (most reviewer-friendly); (2) per-column best;
(3) headline metric on "Ours" rows only.

**Captions** — favour self-contained captions: bold title noun phrase → setup parenthetical →
one declarative take-home sentence → conventions ("Bold marks …", "Δ is relative to …").
Figure captions should **embed an interpretive sentence**, not just describe axes. Tables
captioned *above*; figures captioned *below*.
