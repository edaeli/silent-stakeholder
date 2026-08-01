# A label-free significance test for the MISUNDERSTOOD verdict

**2026-08-01, block-e.** Read-only over `out/wp-current`. 20,000 permutations.

Asked whether "accuracy" can rest on something other than a model. It already
does — the verdict is a deterministic lexical rule and confidence is arithmetic,
with no Gemini involvement in either. The real question is whether that arithmetic
*says* anything. This tests it, using no labels.

## The test

MISUNDERSTOOD fires when the symptom probe's IDF-weighted coverage of a roadmap
item clears a cutoff while the job probe's does not. The cutoff was **chosen, not
derived**, and each probe holds only three or four terms. Nobody had asked whether
a gap that size is surprising.

**Null hypothesis:** the split of a need's distinctive terms into "symptom" and
"job" carries no information about which ones a roadmap item covers. Under that
null, pooling both probes and re-partitioning at random should reproduce the
observed gap often.

**Statistic:** `symptom_coverage − job_coverage`, against the item the verdict
cites, using the pipeline's own `term_coverage` and IDF corpus.

## Results

| need | verdict | sym | job | gap | **p** |
|---|---|---|---|---|---|
| **Lossless drafting and publishing** | **MISUNDERSTOOD** | 0.671 | 0.190 | **0.481** | **0.066** |
| Responsive, crash-free mobile work | UNDER-PRIORITIZED | 0.356 | 0.126 | 0.229 | 0.137 |
| Recoverable media uploads | UNDER-PRIORITIZED | 0.152 | 0.000 | 0.152 | 0.167 |
| Actionable engagement notifications | UNDER-PRIORITIZED | 0.107 | 0.000 | 0.107 | 0.325 |
| Unambiguous multi-site management | UNDER-PRIORITIZED | 0.175 | 0.000 | 0.175 | 0.484 |
| **Dependable account and self-hosted access** | UNDER-PRIORITIZED | **0.000** | **0.000** | 0.000 | 1.000 |

## The headline verdict does not reach p < 0.05 — and it *cannot*

`p = 0.066` fails the conventional bar. But read the combinatorics before drawing
the obvious conclusion:

- symptom probe: `save, fail, chang` — **3 terms**
- job probe: `preserve, transition, edit` — **3 terms**
- pool of 6, split 3/3 → **20 distinct partitions**
- **minimum achievable p = 1/20 = 0.050**

So the observed partition is the **most extreme one available**, and the test's
floor is 0.05. `p = 0.066` is roughly "the real split, plus about one tie, out of
twenty." **The method cannot produce a significant result at this probe size, no
matter how right it is.**

That is the finding. Not "the verdict is wrong" — **"the coverage arithmetic
cannot certify it, by construction."**

## What this changes

**Do not present the coverage numbers as statistical evidence.** 67% vs 19% looks
authoritative and is one draw from a 20-element space. On stage, the arithmetic
identifies the candidate; the *substantive* argument carries it — the roadmap item
is titled *"**Perceived** content loss when users **mistakenly** overwrite…"*, and
#10187 with the same reproduction steps was closed "Failed to reproduce" the same
day #10292 was filed. Those are facts a judge can check, and they do not depend on
a p-value.

That is what the audits already concluded qualitatively. Now there is a number
behind it.

**It also quantifies the weak match at rank #1.** "Dependable account and
self-hosted access" scores **0.000 on both probes** — its matched item (self-serve
account *closure*) covers not one distinctive term of either framing. The
"loosely related" judgement in `docs/RECOMMENDATIONS.md` was generous.

**And it gives `REQ-C-02`'s ask a quantitative justification.** The lead asked
block-b for richer, more contrastive `symptom` / `jtbd` text. This is why it
matters beyond aesthetics: **probe size is statistical power.** Six distinctive
terms buys a p-floor of 0.05; ten terms split 5/5 gives 252 partitions and a floor
of 0.004. Richer need text is the difference between a verdict that can be
defended statistically and one that cannot.

## What this does not establish

- **Not accuracy.** Accuracy needs ground truth; there are zero labels. This tests
  the *measurement*, not the *judgement*. Only a human can say whether the verdict
  is right.
- Coverage is computed against the single cited item; the gate's job side takes
  the best over a candidate pool, so this isolates the term-partition question
  rather than replicating the gate exactly.
- One-sided test, 20,000 draws, seed 13. With 20 distinct partitions the sampling
  error is irrelevant — the combinatorial floor dominates.

## Two other label-free measures worth adding

Neither needs labels, both would genuinely vary per gap — unlike four of the eight
confidence features, which are constant on this corpus (`vol` saturated at 1.000,
`selfc` 0.500, `agree` 0.750, `div` 0.000, the first three carrying weights 1.00,
**1.25** and 1.00).

1. **Bootstrap cluster stability.** Resample signals with replacement, re-cluster,
   measure how often each need re-emerges. Directly answers "is this need real or
   an artifact of this sample?"
2. **Bootstrap CI on support count.** 398 signals is a point estimate; the interval
   is the honest number.

Reproduce: ~70-line probe in block-e's scratchpad (block-e may not commit `.py`).
