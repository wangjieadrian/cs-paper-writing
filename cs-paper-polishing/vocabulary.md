# Vocabulary weight palettes

The same idea can be claimed at any strength. Pick deliberately; scale vocabulary to evidence.

## Method-introduction verbs (descending strength)

| Tier | Verb | Use when |
| :-- | :-- | :-- |
| 4 (boldest) | *We introduce* | A new task / dataset / metric / concept (rare; reserved). |
| 3 | *We propose* | New method, well-defined, evaluated. Most common. |
| 3 | *We design* | New mechanism with explicit per-component justification. |
| 3 | *We present* | ≈ propose; slight preference if framed as a clean abstraction. |
| 2 | *We develop* | More incremental; emphasises engineering. |
| 2 | *We construct / build* | Contribution is a benchmark / dataset / recipe assembly. |
| 1 | *We extend / adapt / port* | Modification of an existing method. |
| 1 (humble) | *We study / investigate / examine* | Empirical paper, no method contribution claimed. |

## Comparison verbs (calibrated for the paired-test register)

| Tier | Verb | Note |
| :-- | :-- | :-- |
| 4 | *outperforms (X by Y points)* | Need clear margin (≥ 1 std) **and** a statistical test. |
| 4 | *surpasses, exceeds, sets a new state-of-the-art* | SOTA, ≥ 0.5 gap, test-confirmed. |
| 3 | *yields significant gains over X* | Pair with p-value or absolute number. |
| 3 | *delivers comparable accuracy at substantially lower cost* | Multi-axis trade-off. |
| 2 | *improves over X* | Generic, no margin claim. |
| 2 | *is competitive with* | Behind by 0.5–1.0; respect-saving. |
| 1 | *is on par with / matches / ties* | Test fails to reject equality. |
| 1 (paired-test) | *is statistically indistinguishable from / fails to separate from* | Whenever p > α. The canonical negative-result register. |

The bottom row is the linguistic anchor of negative-result / invariance papers. Use it
instead of "performs similarly to".

## Hedging / causal-attribution verbs

| Phrase | Commitment |
| :-- | :-- |
| *implies, means, shows* | Strong logical claim; only with proof or controlled experiment. |
| *demonstrates* | Mid-strong; with empirical evidence. |
| *suggests / indicates / is consistent with* | Hedged; correlational. Default for null-result discussion. |
| *We attribute this to …* | Causal hypothesis without full proof; reviewers accept. |
| *This is consistent with the hypothesis that …* | Single-experiment evidence aligned with prior theory. |
| *We hypothesise / conjecture / posit* | Explicit speculation; OK in discussion, never in abstract. |
| *…, none falsifiable from this study alone* | Honest scoping clause; reviewers reward it. |

## Quantifier vocabulary

| Domain | Strong | Mid | Weak / Hedged |
| :-- | :-- | :-- | :-- |
| Scale | *substantially, by a non-trivial margin* | *materially, considerably* | *modestly, marginally* |
| Frequency | *across all N cells, in each of the K tests* | *consistently, in most cells* | *occasionally, on the cells we tested* |
| Generality | *on all three datasets tested* | *across multiple datasets* | *on two of three datasets* |
| Robustness | *robust under all settings tested* | *insensitive to X over [a,b]* | *appears robust within the tested range* |
| Margin | *3.5× uplift; +37% reduction* | *+1.4 pp difference* | *a marginal +0.2 pp difference* |

**Rule of thumb.** Single seed → "consistent", not "uniform". Paired test p ≥ α →
"statistically indistinguishable", never "marginally significant". Effect < 1 pp →
"sub-percentage-point", never "modest improvement".

## Limitation / failure-mode verbs

*We acknowledge that …; We leave X to future work; X falls outside the scope of this paper;
Our results are conservative under <protocol>; We do not extrapolate to <regime>;
We do not claim …; A faithful <variant> could in principle add X pp; we list this as future
work* (quantified future-work hedge — the most useful shape).

Never write *"our method has no major limitations"* — instant red flag.

---

## De-hyperbolisation table (B1)

| Hyperbolic | Replace with | Reason |
| :-- | :-- | :-- |
| *dramatically, drastically, vastly, hugely* | *substantially, considerably, by a non-trivial margin* | Editorial, not technical |
| *significantly* (no test) | *consistently, by X.Y points* | "Significant" is reserved for tested claims |
| *significantly* (p > α) | *statistically indistinguishable from / fails to separate from* | Calibrated post-test language |
| *perfect, perfectly* | *near-optimal, closely, to within tolerance* | Perfection rarely warranted |
| *crucial, critical, essential* (3+ uses) | *central, important, decisive, indispensable in this regime* | Calibrate to context |
| *all, every, never, always* | *across the configurations tested, in no setting we evaluated* | Scope universals |
| *clearly, obviously, evidently* | *as Table X shows, the data indicate* | Defer to evidence |
| *much better, far superior* | *consistently superior by [X.Y, Z.W] across <axes>* | Quantify |
| *novel, brand-new, innovative* | *new (not used before in <regime>), to our knowledge unreported in <axis>* | Specify the novelty axis |
| *very, extremely, highly* | *(delete; if needed, quantify)* | Intensifiers without numbers are rhetoric |
| *tremendous, remarkable, striking* | *substantive, non-trivial, of practical magnitude* | Subjective evaluation belongs to the reader |
| *seamlessly, effortlessly, naturally* | *with minimal modification (X lines / Y params)* | Quantify the integration cost |
| *tomorrow, instantly, out-of-the-box* | *within a single iteration cycle, under the released-code interface* | Colloquial deployment language gets flagged |
| *(method) wins / loses* | *separates from <baseline> at α / fails to separate at α* | Keep paired-test register |
| *the best / state-of-the-art* (no head-to-head) | *the most accurate among the X methods evaluated in this study* | Scope to the study |

## Verb-preservation list (do NOT up-level — already correct register)

`propose, present, introduce, develop, design, extend, port`;
`outperforms, surpasses, is on par with, is statistically indistinguishable from,
fails to separate from`;
`we attribute, suggests, indicates, is consistent with, we hypothesise,
none falsifiable from this study alone`.

---

## Numbers and units (Elsevier/strict; safe everywhere)

- Non-breaking thin space between number and unit: `100\,ms`, `34.4\,\%`, `5.5\,M`.
- Math minus, not hyphen, for negatives in tables: `$-$0.4`.
- Decimals `0.25` (not `0,25`).
- Ranges with en-dash: `20--35`, not `20-35` or `20—35`.
- Thousands: `2{,}975` or `siunitx` `\sisetup{group-separator={\,},group-minimum-digits=4}`.
- p-values in math: `p\!=\!0.092`; never `p < 0.001` without "approximately" in running text.
- Sample sizes `n\!=\!500`; on first use declare whether n is pairs, samples, or cells.
- Symbols that replace a spoken word → write the word in body prose (`⇒` → "implies"),
  except `\times` in throughput/memory/param register (`3.5×`), which is standard.

---

## §B-example — combined before → after

**Before** (hyperbolic, no critical stance):
> *"Our method dramatically improves throughput. The improvements are huge across all
> settings. This clearly proves the importance of domain adaptation."*

**After** (calibrated, complex, critical, claim strength preserved):
> *"Throughput improves substantively across the long-context regime tested — by 3.5×
> end-to-end at zero accuracy cost — a pattern consistent with the domain adapter being a
> non-trivial driver of acceleration, although the present design does not isolate this
> effect from the concurrent pruning contribution and we therefore caution against
> attributing the entire 3.5× to the adapter in isolation; on the short-context dataset the
> latency gain is absent, suggesting — but not establishing — that the deliverable is
> long-context-specific."*

Decomposition: *dramatically → substantively* (B1); *huge across all settings → across the
long-context regime tested* + numbers (B1+B2); *clearly proves → consistent with … a
non-trivial driver* (B1+B3); concessive clause added (B3); negative-axis clause bundled (B3);
merged into one syntactically rich sentence (B2).

## §A-example — verb up-levelling before → after

| Before | After | Rationale |
| :-- | :-- | :-- |
| "Our method gets +3.5× speedup." | "Our method **attains** a 3.5× throughput uplift." | gets→attains; quantity unchanged |
| "X uses a weighted question pool." | "X **leverages** a content-word-weighted question pool." | uses→leverages; mechanism preserved |
| "We did tests to show …" | "We **conducted** tests **establishing that** …" | up-level + restructure; strength unchanged |
| "We think this is because the base model already extracts informative patches." | "We **attribute** this to the domain-adapted base model having already extracted the informative patches." | we think→we attribute; marks causal hypothesis |
