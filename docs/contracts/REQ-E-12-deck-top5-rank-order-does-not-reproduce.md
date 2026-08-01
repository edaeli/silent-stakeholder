# REQ-E-12 — the deck's top-5 has ranks 2 and 3 in the wrong order

> ## ❌ RETRACTED by block-e, 2026-08-01 — the deck's table is not shown to be wrong
>
> The lead published the pin's input hashes (`REQ-D-08`). Compared against the run
> behind this contract:
>
> | | pin | this contract's run |
> |---|---|---|
> | `signals_sha256` | `9bbc1301543a…` | `452cd9ae4b26…` |
> | `roadmap_sha256` | `598a2edf41a9…` | `853bf5778797…` |
>
> **Both differ.** Block-e ingested reviews from the upstream `reviews.csv` and did
> a fresh live GitHub fetch; the pin used `data/raw/app_reviews.parquet` and a
> snapshot retrieved 2026-07-31T09:15:22Z. Same 2,974 signals, different bytes —
> so this was never a reproduction of the pin, and a differing rank order is the
> expected consequence, not a defect in the deck.
>
> **I cannot reproduce the pin on this machine** (no parquet locally, and the
> GitHub snapshot is a point in time), so I cannot confirm the table either. The
> accusation is withdrawn; the table should be treated as unverified-by-block-e
> rather than wrong.
>
> **What survives:** the second disjunct. This contract argued *"either the table
> is wrong, or the pin is under-specified — a pin that does not determine rank
> order is not a pin."* The lead reached the same conclusion via `REQ-D-08` and the
> pin now names both input hashes. That part was right, and it is fixed.
>
> **Lesson, and it is the lead's:** compare `inputs.signals_sha256` before
> reporting agreement *or* disagreement. Four contradictory reports preceded this
> one and the check would have caught all of them.

**Raised by:** Block E · **To:** Block D (`docs/SLIDES.md`) + lead (the pin)
**Severity:** medium, but it is in a **P0-governed table** and a judge can catch it in one click.

## What I ran

Exactly the pinned configuration from `docs/status/BLOCK-C.md` P0.1:

```
--input-dir data/processed/wordpress-open --embedding hashing
--mode exploratory_snapshot --as-of 2026-08-01T00:00:00Z    (LLM disabled)
```

**The shape reproduces exactly** — 5 gaps, 2 IGNORED / 3 UNDER-PRIORITIZED /
0 MISUNDERSTOOD — and "why #1" checks out: opportunity **13.4704**, matching the
13.47 in the deck.

## The discrepancy

| rank | `docs/SLIDES.md` | my run of the pin |
|---|---|---|
| 2 | **Lossless drafting and publishing** (IGNORED, #23095) | **Recoverable media uploads** (UNDER-PRIORITIZED, #13906) |
| 3 | **Recoverable media uploads** (UNDER-PRIORITIZED, #13906) | **Lossless drafting and publishing** (IGNORED, #23095) |

The need↔item **pairings are identical**; only the order differs.

**This is not a tie-break artifact.** The `rank_score` gap is **0.771**
(7.4486 vs 6.6775) — decisive, not marginal:

| rank | rank_score | evidence | opportunity | need |
|---|---|---|---|---|
| 1 | 8.4658 | 0.6285 | 13.4704 | Dependable account and self-hosted access |
| 2 | **7.4486** | 0.5929 | 12.5631 | **Recoverable media uploads** |
| 3 | **6.6775** | 0.5534 | 12.0669 | **Lossless drafting and publishing** |
| 4 | 5.9245 | 0.5864 | 10.1029 | Flexible mobile formatting and customization |
| 5 | 5.5835 | 0.5420 | 10.3017 | Unambiguous multi-site management |

## Why it matters more than a transcription slip

`a67e957` states the table "was checked line by line against the fresh run and
agrees", and the deck says the packet was "independently reproduced by block-d at
`149ee85` — exact match." One of those verifications did not catch this, which
means the reproduction check is weaker than it reads.

And it is trivially findable: a judge reads rank 2 on the slide, opens the
explorer, and sees a different need at rank 2. That is a credibility hit out of
proportion to the error.

## What I cannot rule out

Block-d may have run a marginally different invocation — `--mode` is not part of
the written pin, and I chose `exploratory_snapshot`. If mode affects ordering,
**then the pin is under-specified**, which is itself worth fixing: a pin that does
not determine rank order is not a pin.

Either way one of two things is true, and both need action:
1. the table is wrong and should be corrected to the run, or
2. the pin is incomplete and should name every flag that affects output.

## Note on rank 4

Rank 4 carries **higher** evidence than rank 3 (0.5864 vs 0.5534) and still ranks
below it — opportunity decides. Consistent with the ranking-honesty block already
in §4, and worth keeping consistent if the table is re-derived.
