# Bootstrap cluster stability — which needs survive resampling?

**2026-08-01, block-e.** 40 subsamples at 80%, real `infer_needs`, embeddings
memoised across iterations. Read-only over `out/wp-current`.

A label-free measure of whether each shipped need is real structure or an artifact
of this particular sample. It matters because nothing else in the pipeline
discriminates: four of eight confidence features are constant on this corpus, so
the evidence score spans 0.135 and never reorders anything. **This measure spans
0.28 to 1.00.**

Subsampling without replacement rather than bootstrap-with-replacement, because
`infer_needs` requires unique signal IDs and duplicated texts would inflate
cluster density.

## Results

| need | survival | jaccard |
|---|---|---|
| Dependable account and self-hosted access | **100%** | 0.38 |
| **Lossless drafting and publishing** *(headline)* | **100%** | 0.38 |
| Recoverable media uploads | **100%** | 0.39 |
| Unambiguous multi-site management | **100%** | 0.18 |
| Responsive, crash-free mobile work | 95% | 0.23 |
| **Actionable engagement notifications** | **28%** | 0.03 |

**Appeared in subsamples but is *not* shipped:**

| need | frequency |
|---|---|
| **Flexible mobile formatting and customization** | **55%** |
| Reliable account | 5% |
| Reliable notifications | 2% |

Need count per subsample ranged 5–7.

## Three findings

### 1. The headline gap is rock solid — 100% survival

*"Lossless drafting and publishing"* reappears in **every** subsample. Combined
with the four red-team attacks it already survived, this is the most thoroughly
stress-tested claim in the project. Quotable: *"we resampled the corpus forty
times; this need appeared in all forty."*

### 2. ⚠️ One shipped need is mostly an artifact — and an unshipped one beats it

*"Actionable engagement notifications"* survives only **28%** of subsamples, with
a Jaccard of 0.03 — when it does reappear, it is built from almost entirely
different signals. **It should not be presented as a finding.**

Worse for the current lineup: *"Flexible mobile formatting and customization"* —
which this configuration does **not** ship — appears in **55%** of subsamples,
**twice as often as a need we do ship.**

That independently confirms `docs/RECALL_AUDIT.md` from a completely different
direction. There, formatting/layout showed up as 48 uncited reviews and as a need
the *hashing* backend finds. Here it emerges unprompted from resampling. Two
methods, no shared machinery, same conclusion: **the formatting need is real and
we are not reporting it, while reporting something less stable.**

### 3. Membership churns everywhere — so "398 signals" is soft

Read the Jaccard column against its ceiling. At 80% subsampling, a perfectly
stable need would score ≈**0.80**. Observed: **0.18–0.39** — a quarter to half of
what stability would predict.

The mechanism is visible in the artifact: the headline need has
`merged_need_count: 10`, and `max_signals_per_cluster` is 40, so its 398 signals
are ten 40-signal clusters merged. *Which* clusters merge is sample-sensitive, so
the need survives while its evidence set turns over.

**Consequence:** the need is stable, the exact count is not. Say *"roughly 400
reviews"*, not *"398 reviews"*, unless pointing at the artifact. The 398 quotes
are individually verified — that part is exact — but the membership would differ
on a different draw.

## What to do with this

- **Drop "Actionable engagement notifications" from the presented set**, or present
  it with the 28% stated. It is currently rank #6 of 6, so dropping costs nothing.
- **This strengthens the case for reporting formatting/layout**, which now has two
  independent lines of evidence behind it and is more stable than a need we ship.
- **Add survival as a shipped confidence feature.** It is label-free, it varies
  0.28–1.00 across needs — far more than any current feature — and it answers a
  question judges actually ask. That is a `src/confidence.py` change, so lead's
  lane: raised, not made.

## Limits

- 40 subsamples at one fraction (80%). No sensitivity analysis over the fraction.
- Matching across iterations is by **exact title**. Titles come from the
  `_OFFLINE_DOMAINS` table, so this is reliable on the offline path but would need
  centroid or membership matching under `--llm`, where titles are model-written.
- Deterministic path only; no LLM extraction in the loop.
- Jaccard is computed against the shipped need's membership, so the ~0.80 ceiling
  is a property of the subsampling fraction, not of the pipeline.
