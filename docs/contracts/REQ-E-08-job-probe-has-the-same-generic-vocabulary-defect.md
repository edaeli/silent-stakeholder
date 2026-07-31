# REQ-E-08 — the job probe has REQ-E-03's defect, and its failure mode is invisible

> ## ✅ IMPLEMENTED by the lead in `3c772bc` — "Apply REQ-E-03's remedy to the job probe as well"
>
> Verified 2026-08-01 by re-running the real corpus against current `main`. The
> job probe for the headline gap went from
> `['preserve', 'transition', 'acros', 'edit']` to
> `['preserve', 'transition', 'edit']` — **`acros`, the preposition, is gone**,
> which was request #2 in this contract ("exclude closed-class function words").
>
> Effect on the headline verdict: coverage moved from symptom 0.536 / job 0.143 to
> **symptom 0.671 / job 0.190**, so the margin widened from 0.393 to **0.481**.
> The verdict is better supported than when this was filed, and all six verdicts
> are unchanged. Kept for the record and for the third request below, which is
> still open.

**Raised by:** Block E · **To:** lead (`src/gaps.py`, `config/pipeline.json`)
**Severity:** medium-high — no known false verdict today, but the failure it causes cannot be reviewed
**Evidence:** `docs/HEADLINE_GAP_REDTEAM.md` §3

## The symmetry that was missed

`REQ-E-03` established that the **symptom** probe clears its majority on
vocabulary generic to complaints (`cannot / find / option / button`, `sign /
connect`), found independently by two reviewers, and the lead fixed it with a
coverage-margin requirement (`367771d`). Verified working — the weak verdict it
was meant to remove is now UNDER-PRIORITIZED.

**The job probe has the same weakness, and nobody looked.** Scoring all 774
roadmap items against the headline gap's job probe
`['preserve', 'transition', 'acros', 'edit']`:

| job coverage | matched term | roadmap item |
|---|---|---|
| 0.312 | `preserve` | #18821 *Reader: VideoPress videos are reset when rotating the device* |
| 0.298 | `transition` | #12166 *bottom sheet **transition** is very slow* |
| 0.298 | `transition` | #15676 *Epilogue Screen to Quick Start animation* |
| 0.246 | `acros` | #13667 *Content doesn't split properly **across** both screens* |
| 0.246 | `acros` | #16074 *Toasts are not centered since Android 11* |

`across` is a preposition. `transition` here is a UI animation. Neither relates to
preserving edits across application state. Same class of coincidence `REQ-E-03`
documents, on the other side of the comparison.

## Why this side is worse

| | symptom probe | job probe |
|---|---|---|
| generic match causes | coverage **inflated** → **false MISUNDERSTOOD** | coverage **inflated** → **suppressed MISUNDERSTOOD** |
| result | a bogus verdict ships | the gap silently becomes IGNORED / UNDER-PRIORITIZED |
| reviewable? | **yes** — it is in `gaps.json` and two reviewers caught it | **no** — nothing is emitted to review |

A false positive is embarrassing and catchable; three were caught before reaching
a slide. A false negative leaves **no artifact**. Nobody can adjudicate a verdict
that was never produced, and the only way to find one is to do what this audit
did — score the whole roadmap by hand and look at what matched.

## The interaction with the REQ-E-03 fix makes it more consequential

The margin fix requires `symptom_coverage − job_coverage ≥ margin`. Inflated job
coverage now **shrinks that margin directly**, so generic job vocabulary has
*gained* power to suppress verdicts. The fix for one side raised the stakes on the
other. Not an argument against the fix — an argument for finishing it.

## Requested

Apply `REQ-E-03`'s remedy symmetrically. Whatever rule keeps generic terms out of
a symptom probe should keep them out of a job probe:

1. **Preferred — one shared genericness filter over both probes.** A
   document-frequency ceiling computed over the **signal** corpus (where complaint
   boilerplate and function words live) rather than the roadmap corpus, applied to
   both probes at construction. `across`, `transition`, `cannot`, `find` all fall
   out on the same rule, which is derived rather than curated.
2. **Minimum: exclude closed-class function words from probes.** `across` should
   never be a distinctive term. `_framing_terms` already stems and filters; a
   stopword pass covering prepositions and conjunctions is cheap.
3. **Diagnostic worth having regardless:** record `job_coverage` computed over the
   whole roadmap, not only the pool, in `metadata.framing`. It is one extra pass
   over an already-built term-set list, it makes the "no item covers the job"
   claim verifiable from the artifact instead of requiring this audit, and it
   would surface a suppression case in the output where a reviewer could see it.

## Do not

Hand-list the specific terms above as exclusions. That is per-corpus curation —
the `_OFFLINE_DOMAINS` defect in `REQ-E-01` and the competitor's `MERGE_GROUPS`.
The rule has to be derived from corpus statistics or from a closed word class.

## Scope of the evidence

One gap's job probe, scored across all 774 open items with `src.gaps`'s own
`term_coverage` and IDF corpus — only the pool size was changed. **No false
negative is demonstrated**; nothing crossed the cutoff, so the headline verdict is
unaffected and no shipped output is currently wrong. What is demonstrated is that
the mechanism admits the same coincidences on the job side, that two hits on one
item would be sufficient, and that if it happened there would be nothing in the
artifacts to notice.


---

## Still open after `3c772bc`: request 3, the whole-roadmap diagnostic

Requests 1 and 2 are addressed. Request 3 — *record `job_coverage` computed over
the whole roadmap, not only the candidate pool, in `metadata.framing`* — is not,
and it is the one that makes the claim auditable without repeating this exercise
by hand. Without it, "no item covers the job" remains a statement about 10 of 774
items in the artifact, and verifying it requires the ad-hoc scan in
`docs/HEADLINE_GAP_REDTEAM.md` §3. Low cost: one extra pass over a term-set list
already built.
