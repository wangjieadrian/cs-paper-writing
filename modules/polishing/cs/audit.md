# Pre-submission audit

## Self-audit checklist (apply just before submission)

```
Argument logic
[ ] Intro ¶1 is a problem/deployment hook (not a bare AI-method hook).
[ ] The gap / counter-evidence thread is stated in the Intro.
[ ] (applied venues) Intro has the explicit AI-contribution + application split.
[ ] Each related-work theme closes with "Different from / Unlike / In contrast to <X>, we …".
[ ] Each ablation has a sub-additivity / interaction sentence.
[ ] Discussion has ≥ 1 "we caution against" / "we do not extrapolate" sentence.
[ ] Limitations has ≥ 4 explicit \textbf{(L1)…} entries (one a sample-size / power statement).
[ ] Conclusion contains the takeaway sentence; introduces no new content.

Vocabulary weight (claim ≤ evidence)
[ ] No "to the best of our knowledge" (Elsevier copyeditors strike it).
[ ] No "novel" in the first 3 Intro paragraphs.
[ ] No metaphor-based metaheuristic vocabulary unless structural.
[ ] Quantifiers scale to evidence: "consistent across N tested cells", not "uniformly".
[ ] Paired-test failure → "statistically indistinguishable from", never "comparable to".
[ ] Hedging verbs (suggests / indicates / is consistent with) wherever evidence is correlational.

Tables / figures
[ ] Each comparison table caption declares the bold convention.
[ ] Each figure caption embeds ≥ 1 interpretive sentence (not pure axis description).
[ ] Numerics use \, between number and unit; negatives use math minus ($-$0.4).
[ ] Every p-value reports the n it was computed on.
[ ] "from→to" in body prose uses words, not arrows (exception: pipeline ordering).

Consistency
[ ] Every headline number is triple-anchored with identical units (Directive C).
[ ] Every abstract number traces by grep to a body section or on-disk log.
[ ] One canonical method name (no v1/v2/pilot/prefix framing for your own method).
[ ] No inline Section/Table/Figure \ref in the Introduction body (roadmap paragraph excepted).
```

## Common reviewer complaints & pre-emptive sentences

| Complaint | Pre-emptive move |
| :-- | :-- |
| "Single backbone/seed, no error bars" | Rely on multi-axis consistency across N datasets, M settings, K methods — "collectively implausible as seed noise"; name multi-seed as future work. |
| "Why not compare to <recent X>?" | Faithful-port disclosure in Method + an explicit limitation entry naming which variants are future work and the gap they could close. |
| "Bold convention unclear" | Declare it in every comparison-table caption. |
| "Where's the failure analysis?" | Dedicated Limitations with ≥ 4 entries. |
| "Improvement is small / null" | Paired test p-value + faithful-port disclosure + mechanistic-verification section. |
| "Feels incremental over <prior>" | Name the differential in the related-work closing sentence + Method port disclosure quantifying what was preserved. |
| "Hyperparameters tuned on test set?" | "Defaults inherited from <prior>, not tuned on our benchmark." |
| "Negative result — why publish?" | Bundle the deliverable visibly in §1; elevate to family-level via ≥ 2 methods; give an actionable recipe. |
| "Reproducibility hand-wavy" | Name public datasets; release all contingency tables; artefact link in abstract; explicit n and α per cell. |

## Audit hooks (copy-paste)

**Abstract word count** (LaTeX abstract env):
```
python3 -c "import re,sys; t=open(sys.argv[1]).read(); m=re.search(r'\\\\begin\\{abstract\\}(.*?)\\\\end\\{abstract\\}',t,re.S); ab=re.sub(r'\\\\[a-zA-Z]+\\*?\\{?|[}\\$~]',' ',m.group(1)); print(len(ab.split()),'words')" manuscript.tex
```

**Orphan abstract numbers** (numbers in the abstract that appear nowhere in the body):
```
python3 -c "
import re
T=open('manuscript.tex').read()
m=re.search(r'\\\\begin\\{abstract\\}(.*?)\\\\end\\{abstract\\}',T,re.S); ab=m.group(1); body=T[m.end():]
nums=set(re.findall(r'(?<![a-zA-Z\\\\])(\\d{2,5}(?:[.,]\\d{1,4})?)',ab))
ignore={'50','30','10','500'}  # whitelist protocol constants
for n in sorted(nums-ignore,key=lambda s:-len(s)):
    if n not in body and n.replace(',','') not in body: print('ORPHAN:',n)
print('OK')
"
```

**Residual version-token grep** (catch v1/v2/pilot framing of your own method):
```
grep -nE '\bv1\b|\bv2\b|\bv3\b|\bpilot\b|\bprefix\b' manuscript.tex \
  | grep -vE 'Qwen2\.5|MiniGPT4-v2|Pinned versions'   # whitelist external model names
```

**No forward refs in Introduction body** (output should be empty except the roadmap paragraph):
```
sed -n '/\\section{Introduction}/,/\\section{/p' manuscript.tex \
  | grep -nE 'Section~\\\\ref|Table~\\\\ref|Figure~\\\\ref'
```

**End-to-end number audit** (the durable fix). Prose-level numbers — hand-typed, not
script-generated — are the single most common factual error in long papers. Write a one-shot
`scripts/audit_paper_numbers.py` that re-derives every empirical number (table cells, inline
claims, parameter counts, speedups, p-values) from the on-disk source-of-truth files (eval
JSON, latency JSON, checkpoint state-dicts) and exits non-zero on any discrepancy. Run it on
every rebuild; gate `make pdf` on it. A single such sweep routinely catches errors that
survived multiple human-read passes (rounding typos, order-of-magnitude slips, a hidden width
default, a casual range stated as a measurement).

## Self-containment ("Plan B") rule

Under double-anonymous review, the manuscript must read as if any unpublished companion work
does not exist as a citable artefact. Embed every backbone/setup detail a reader needs inline;
do not delegate to "our companion paper / forthcoming work / Stage-1 / internal version
codename". Cite the *external* prior literature normally. Audit:
```
grep -nE "companion paper|forthcoming|in preparation|under review|Stage.?1|Stage.?2|\bv21\b" manuscript.tex
```
A clean tree returns zero hits, or only hits inside `\texttt{...}` literal file paths.

## Venue formatting notes

**Elsevier / applied (EAAI, ESWA, KBS, Information Sciences):** `cas-sc.cls` single column;
Harvard author-year via `cas-model2-names.bst`; ≤ 50 pages; separate anonymised manuscript +
author-bearing title page; Highlights file (3–5 bullets ≤ 85 chars); keywords 4–6; tables
captioned above / figures below; mandatory CRediT, competing-interest, funding,
generative-AI-use, and data-availability statements; AI-method + application split must appear
in abstract AND intro AND conclusion; no metaphor-based metaheuristics unless structural.

**ML / CV (ICLR, NeurIPS, CVPR, AAAI):** numeric citations; hard page limit (check the year's
call); double-blind anonymity (no identifying links/acks in the body); reproducibility
checklist + ethics/impact statement where required; supplementary for overflow. The
claim-evidence calibration and consistency audits above remain mandatory.
