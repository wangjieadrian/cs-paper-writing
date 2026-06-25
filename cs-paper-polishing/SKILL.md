---
name: cs-paper-polishing
description: >-
  Polish, revise, and self-audit computer-science / AI / engineering manuscripts
  (LaTeX or prose) to top-venue register without inflating claims. Applies three
  composable revision directives — verb up-levelling, de-hyperbole + syntactic
  complexification + critical stance, and claim/number consistency anchoring —
  plus calibrated vocabulary palettes, section skeletons, reviewer pre-emption,
  and grep/python audit hooks. Use when the user asks to polish, revise, refine,
  tighten, or de-hype a paper / abstract / intro / method / results / discussion,
  asks for academic-writing or 论文润色 / 改写 / 润色 / 学术润色 help, prepares a
  CS/AI paper for submission (ICLR, NeurIPS, CVPR, AAAI, TPAMI, EAAI, Elsevier),
  or wants a pre-submission language/consistency audit.
---

# CS Paper Polishing

A reusable polishing engine for computer-science, machine-learning, and AI-engineering
manuscripts. The governing principle: **polishing sharpens language and enforces
consistency; it never inflates a claim beyond its evidence.** Every edit must preserve
the paper's contributions, numbers, attributions, and — critically — the *strength* of
each claim.

## Prime directive: calibrate language to evidence

Before any edit, classify the evidence behind each claim, then choose vocabulary to match:

| Evidence | Allowed register | Forbidden |
| :-- | :-- | :-- |
| Proof / controlled experiment | *shows, implies, establishes, outperforms by X* | — |
| Strong empirical (multi-seed, tested) | *demonstrates, yields, achieves* | *proves* (unless formal) |
| Correlational / single-seed | *suggests, indicates, is consistent with, we attribute* | *shows, proves* |
| Failed significance test (p > α) | *is statistically indistinguishable from, fails to separate from* | *comparable to, on par, marginally better* |
| Speculation | *we hypothesise, we conjecture, we posit* | anything in abstract |

**Never** relax a paired-test claim ("statistically indistinguishable from") into a vague
one ("comparable to"), and never upgrade a verb past its evidence ceiling.

## Workflow

For a full pass, apply the three directives **in order**, then run the self-audit:

```
[ ] Directive A — Verb up-levelling (verb precision, claim strength preserved)
[ ] Directive B — De-hyperbole + complexify syntax + critical stance
[ ] Directive C — Claim/number consistency (triple-anchoring)
[ ] Self-audit checklist (audit.md) + grep/python audit hooks
```

Order depends on the section (see "Composition" below). After Directive B, recheck page
count — B inflates body word count by ~30–50%.

---

## Directive A — Verb up-levelling (高阶动词替换)

> **「在严丝合缝保留我的原创贡献的基础上，用高阶动词替换掉基础表达，重点增强学术严谨性。」**
> *(Preserve every original contribution claim with full fidelity; replace pedestrian
> expressions with higher-order academic verbs; emphasis on methodological rigor.)*

**Hard constraints — must NEVER change:**
1. The semantic *strength* of any contribution claim (*propose ↛ introduce* if original was *propose*).
2. Any number, dataset name, hyperparameter, or attribution.
3. The order of the contribution list.
4. Negation polarity ("not significant" stays "not significant").
5. Paired-test register (do not soften "statistically indistinguishable from" to "comparable to").

**Operational rule.** For each verb: locate its strength tier (see `vocabulary.md` §verbs).
If it is tier ≤ 2 (pedestrian) *and* evidence supports tier 3, upgrade. If it is tier ≥ 3
*and* evidence is weaker than implied, **downgrade** (rigor protection). Never upgrade past
the evidence ceiling.

Most useful upgrades (same strength, sharper vocabulary): *uses → leverages/employs;
gets → attains/yields; makes better → enhances/refines; shows (strong evid.) →
demonstrates/corroborates; we found → we observed/established; we think → we hypothesise/posit;
X because Y → X is attributable to Y*. Full table + the do-NOT-upgrade preservation list in
`vocabulary.md`.

Anti-patterns (reviewers penalise): *revolutionise, breakthrough, completely solves, wins/loses*
(sports metaphor), overuse of *Surprisingly*.

---

## Directive B — De-hyperbole + complexify + critical stance (改写夸张修饰语 + 复杂句式 + 批判性思维)

> **「请改写文中所有夸张的修饰语，增加句式的复杂性，确保每一句话都具备强烈的批判性思维。」**
> *(Rewrite every hyperbolic modifier; increase syntactic complexity; ensure every
> sentence carries a strong note of critical reflection.)*

Three sub-operations, applied **in order**:

**(B1) De-hyperbolise.** Replace editorial intensifiers with scoped/quantified language:
*dramatically/vastly → substantially/by a non-trivial margin; significantly (no test) →
by X.Y points; all/every/never → across the configurations tested; clearly/obviously →
as Table X shows; novel → new, to our knowledge unreported in <axis>; very/extremely →
(delete or quantify); seamlessly → with minimal modification (X lines)*. Full table in
`vocabulary.md` §de-hyperbole.

**(B2) Complexify syntax** (body sentences of Method/Experiments/Discussion only — keep
abstract, topic sentences, captions, and bullets short). Three scaffolds:
- *Concessive subordination*: "While X provides the headline evidence (…), Y — where … —
  corroborates the finding under a different regime."
- *Causal-conditional embedding*: "The observed Z — robust across N cells — is consistent
  with the hypothesis that …, leaving … such that …."
- *Contrastive parallelism with quantification*: "Whereas A operates …, B trains …; despite
  this divergence, the two deliver indistinguishable … (|Δ| = …), and B adds at most … overhead."

**(B3) Critical-stance markers.** Every body sentence should answer one of: *what is the
evidence? what is the alternative reading? what does the data NOT support?* Insert markers:
*…, although <alt reading> remains compatible with the data; …, with the caveat that <scope>;
…; we caution against extrapolating to <untested regime>; …, suggesting — but not establishing
— that …; …, none falsifiable from this study alone; …, which would be implausible as seed
noise given …; …, conservative under our <protocol>; a stronger <variant> could in principle
<quantified delta>.*

Combined example (before → after) in `vocabulary.md` §B-example.

---

## Directive C — Claim/number consistency anchoring (关键数字三处对齐)

> **「请审视全文，确保每一处可量化的核心结果都在摘要、引言 headline、实验、讨论/结论中一致出现，
> 且数字、单位、口径完全一致。」**
> *(Audit the whole manuscript; ensure every quantifiable headline result appears
> consistently in abstract, intro headline, experiments, and discussion/conclusion, with
> identical numbers, units, and conventions everywhere.)*

Top venues spot-check that the headline number is **triple-anchored** and self-consistent.

**Operational rule.** For each headline token (`X× speedup`, `Δ = Y pp`, `Z ms`, `n %`,
`p = …`):
1. Search the whole document for the same number.
2. Verify it appears in **≥ 3** of {abstract, intro, results, discussion, conclusion} with
   consistent units.
3. If it appears once and is a headline number → propagate. If non-headline → leave.
4. If units disagree across appearances (`3.5× throughput` vs `−72% latency`) → pick one
   canonical form, add a parenthetical for the others on first introduction.

**Source-of-truth rule.** Every number in the abstract must be traceable by `grep` to a
non-abstract section (datasets / method / results) or an on-disk log. The most common factual
error in long papers is a **prose-level number** (hand-typed) that drifts from the
script-generated tables. Prefer a re-derivation script over manual checking — see the
end-to-end number-audit pattern in `audit.md`.

---

## Composition: which directive first

| Section being polished | Order | Why |
| :-- | :-- | :-- |
| Freshly drafted Method | A → B → C | Verb precision before stylistic complexification |
| Intro / Abstract | B → A → C | De-hype the marketing pass first, then sharpen verbs |
| Engineering-recipe / key-results section | C → A → B | Anchor numbers first; A and B move text around |
| Rebuttal sentences | A only | Keep rebuttals short — skip B's complexification |
| Final pre-submission pass | A → B → C → self-audit | Full pipeline |

Run **C last** in any multi-directive pass — A and B relocate numbers.

---

## Reference files

- `vocabulary.md` — verb strength tiers, comparison verbs, hedging/causal verbs, quantifier
  palette, de-hyperbole replacement table, numbers/units conventions, before→after examples.
- `structure.md` — section-by-section skeletons (title, abstract, intro, related work,
  method, experiments, discussion, limitations, conclusion) + reusable argument-logic patterns
  + table/figure caption style.
- `audit.md` — pre-submission self-audit checklist, common reviewer complaints + pre-emptive
  sentences, copy-paste grep/python audit hooks, venue-formatting notes, and self-containment /
  forward-reference rules.

## Venue adaptation

The engine is venue-agnostic. Adapt emphasis per target:
- **Elsevier/applied (EAAI, ESWA, KBS)**: require explicit *AI-contribution vs engineering-
  application* split (abstract+intro+conclusion), Highlights file, CRediT/competing-interest/
  funding/data/gen-AI-use statements, Harvard `\citep` author-year. See `audit.md`.
- **ML/CV (ICLR, NeurIPS, CVPR, AAAI)**: numeric citations, hard page limits, anonymity,
  reproducibility checklist; the deliverable framing is optional, the claim-evidence
  calibration is mandatory.
- Always: no undefined acronyms in title/abstract; declare table bold convention in captions.
