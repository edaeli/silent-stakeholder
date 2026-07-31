# Red-team of the headline gap — all three attacks, and what survived

**2026-08-01, block-e.** Read this before the demo.

> **Re-verified against current `main` (2026-08-01, run `out/wp-current`).** Four
> upstream commits touched `gaps.py` after these audits, which tripped the
> staleness banner. Re-ran: **all six verdicts identical**, headline gap still
> `Ge8ce84f342e3`, still 398 verified quotes. So every conclusion below holds.
>
> Two numbers moved, both favourably, because the lead implemented `REQ-E-08` in
> `3c772bc`: the job probe lost the preposition `acros`, and the headline gap's
> coverage margin **widened from 0.393 to 0.481** (symptom 0.536→0.671, job
> 0.143→0.190). Where §3 below quotes the old probe and the `acros` coincidences,
> that is the pre-fix state and is retained because it is the evidence that
> motivated the fix. The project now ships **one**
MISUNDERSTOOD verdict on the real corpus, so it is a single point of failure. It
was attacked three ways. **It survived all three, and two of them made it
stronger.** One new defect was found in the process.

The gap: **`Ge8ce84f342e3`** — need *"Lossless drafting and publishing"* (job:
*preserve edits across drafting, syncing and publishing transitions*), matched to
open issue **#10292**, *"Perceived content loss when users mistakenly overwrite
published posts with drafts."*

| attack | if it landed | result |
|---|---|---|
| 1. A closed issue already fixed this → COVERED | verdict wrong | **survived**, and gained a documented timeline |
| 2. The evidence is fabricated or fuzzy-matched | trace worthless | **survived**, 398/398 exact |
| 3. Another roadmap item covers the job → COVERED | verdict wrong | **survived**, 0 of 774 |

## 1 — Closed history · `docs/CLOSED_ISSUE_AUDIT.md`

All runs used `--github-state open` (`roadmap.json` is `{'open': 774}`), so closed
issues were a total blind spot. Searched them. Nothing addresses the job. The three
closest were all closed **unfixed** while carrying `state_reason: completed`:
#10187 "❌ Failed to reproduce", #5561 `[Status] Stale`, #20166 task unticked with
a policy of *"discard the local changes."*

And the finding got sharper: **#10187 was closed as unreproducible on 2019-07-26,
and #10292 — the item our verdict matches — was filed the same day**, same
reproduction steps, re-titled *"**Perceived** content loss when users
**mistakenly** overwrite."* The misframing has a date.

## 2 — Evidence fidelity · `docs/EVIDENCE_TRACE_AUDIT.md`

Verified without using `src/verify.py`. **398/398** IDs resolve; **398/398** quotes
are **exact** substrings (the 0.92 fuzzy tolerance was never needed); **398/398**
offsets land correctly; and all 398 trace back to the original published corpus
(226 byte-identical, 171 whitespace-normalised at ingest, 1 two-character encoding
artifact). **Zero unaccounted for.**

## 3 — Is it actually COVERED? (new, this pass)

The gate reports *"no candidate covers a majority of the job's distinctive terms
(best 14%)."* But `candidate_pool: 10` — **that was a claim about 10 items chosen
by embedding similarity, not about the 774-item roadmap.** An item at cosine rank
250 addressing lossless drafting would never have been looked at.

Scored **all 774** with the gate's own `term_coverage` and IDF corpus, changing
only the pool size:

- **Items over the 50% job-coverage cutoff: 0 of 774.**
- Best job coverage anywhere: **0.312** (gate's best-in-pool: 0.143).

**The pool limit hid nothing.** The claim is now verified over the whole roadmap
rather than assumed from the top 10 — which is a real upgrade, because the deck
can now say *"no item in the roadmap covers the job"* instead of *"none of the ten
we looked at."*

### But the matched terms expose a new defect

Look at *why* the near-misses scored at all:

| job coverage | matched | roadmap item |
|---|---|---|
| 0.312 | `preserve` | #18821 *Reader: VideoPress videos are reset when rotating the device* |
| 0.298 | `transition` | #12166 *Prepublishing nudges: bottom sheet **transition** is very slow* |
| 0.298 | `transition` | #15676 *Epilogue Screen to Quick Start animation* |
| 0.246 | `acros` | #13667 *Content doesn't split properly **across** both screens* |
| 0.246 | `acros` | #16074 *Toasts are not centered since Android 11* |

The job probe is `['preserve', 'transition', 'acros', 'edit']`. **`across` is a
preposition and `transition` here means a UI animation** — neither has anything to
do with preserving edits across application state. These are coincidental matches
on generic vocabulary.

This is **`REQ-E-03`'s defect, mirrored onto the job side** — and its failure mode
is worse. On the symptom side, generic terms create a **false positive**: a bogus
MISUNDERSTOOD that a reviewer can catch (and did, twice). On the job side they
create a **false negative**: an inflated job coverage suppresses a legitimate
MISUNDERSTOOD, the gap silently becomes IGNORED or UNDER-PRIORITIZED, and **there
is no trace in the output to review.** Nobody can catch what was never emitted.

It did not flip anything here — even with the coincidences, nothing reached 50%.
But two coincidental term hits on one item would have, and the lead's `REQ-E-03`
margin fix makes this *more* consequential, not less: inflated job coverage now
shrinks the symptom−job margin, so generic job vocabulary has gained power to
suppress. Filed as **`REQ-E-08`**.

## Where this leaves the defense

The headline gap is as solid as anything in this project. Say so, and say how it
was tested — "we attacked our own top finding three ways" is a stronger opening
than presenting it as self-evident.

Two things to disclose rather than wait to be caught (both from audit 2):
`Signal.text` is whitespace-normalised at ingest, so quotes are *"exact modulo
whitespace"*; and this gap cites 398 signals = **13.4% of the corpus**.

**Cluster cohesion is now checked too** — `docs/CLUSTER_COHESION_AUDIT.md`. The
merge (10 clusters into one need) is defensible: cohesion 0.806 sits mid-range in a
0.772–0.856 band across the six needs, and the cluster does not split (best
silhouette 0.101, below the 0.15 over-merge bar). The audit also defused a false
alarm worth knowing about — five need pairs exceed the `cluster-quality` skill's
"0.9 centroid cosine = duplicate needs" threshold, but random *disjoint* subsets of
the same sizes reach **0.993**, so every real pair is more separated than chance
(`REQ-E-09`). Anyone running that check on us will see 0.957 and need this answer.

One caveat to state proactively: the cluster's draft/publish vocabulary
concentrates in about **237** of the 398 signals; the other ~161 read as general
feedback. So say *"398 signals, with the core failure vocabulary in about 237 of
them, and here is that split"* rather than defending all 398 as equally probative.
