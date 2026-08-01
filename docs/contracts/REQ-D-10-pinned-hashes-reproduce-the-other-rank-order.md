# REQ-D-10 — the published hashes reproduce block-e's rank order, not the deck's

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (P0.1 table, `docs/status/BLOCK-C.md`) · concerns block-e (REQ-E-12)
**Severity:** the deck's rank 2/3 is not reproducible from the pin's own bytes.
Reopens REQ-E-12, which was dismissed on grounds the lead has since retracted.

## What the hashes settled

`7f16bc0` published `signals_sha256` / `roadmap_sha256` in the P0.1 table, exactly
as REQ-D-08 asked. That check can now be run, and it inverts the previous
conclusion: **block-d's numbers came from the pinned input, not a stale one.**

Local artifacts against the published pin (`signals 9bbc1301…`, `roadmap 598a2edf…`):

| Artifact | signals | roadmap | |
|---|---|---|---|
| `out/wp-pinned` | `9bbc1301…` ✅ | `598a2edf…` ✅ | **matches the pin** |
| `out/wordpress-open` | `9bbc1301…` ✅ | `853bf577…` ❌ | roadmap differs |
| `out/wordpress-release` | `9bbc1301…` ✅ | `853bf577…` ❌ | roadmap differs |

Signals are byte-identical everywhere; only `roadmap.json` moves — precisely what
`7f16bc0` predicted. REQ-D-08's measurements were taken against
`wordpress-open`, so **REQ-D-08's diagnosis was right for the wrong reason** and
its `[Pri]`-parser paragraph should be treated as superseded.

`out/wordpress-open` is separately unusable as any kind of baseline: its top five
is `Reliable posts` / `Reliable upload` / `Reliable log` / `Reliable site` /
`Reliable upload` — generic labels, a duplicate, all IGNORED, and not ordered by
opportunity. That is the stale snapshot `CLAUDE.md` warns is not the current
quality baseline.

## `out/wp-pinned` satisfies every clause of the pin

| Pin field | Required | `out/wp-pinned` |
|---|---|---|
| `signals_sha256` | `9bbc1301…` | ✅ exact |
| `roadmap_sha256` | `598a2edf…` | ✅ exact |
| Code commit | `714db83` or later | ✅ `ee9cb58`, a descendant |
| Config | freeze commit | ✅ `pipeline_config_sha256 = d4ac9ee6…`, equals current `config/pipeline.json` |
| Backend | `HashingEmbedder` | ✅ |
| LLM | disabled | ✅ |
| `--as-of` | `2026-08-01T00:00:00Z` | ✅ |
| Counts | 2,974 × 774 | ✅ |
| Shape | 5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED · uncalibrated | ✅ |

## The result

Per-need **verdicts match the lead exactly** — all five. Only the opportunity
values differ, and they swap ranks 2 and 3:

| Need | lead / deck | `out/wp-pinned` | Verdict (both) |
|---|---|---|---|
| Dependable account and self-hosted access | **13.2754** (#1) | **13.4704** (#1) | IGNORED |
| Recoverable media uploads | 11.4666 (#3) | **12.5631 (#2)** | UNDER-PRIORITIZED |
| Lossless drafting and publishing | 12.3630 (#2) | **12.0669 (#3)** | IGNORED |
| Flexible mobile formatting | 9.1022 (#4) | 10.1029 (#4) | UNDER-PRIORITIZED |
| Unambiguous multi-site management | 9.3445 (#5) | 10.3017 (#5) | UNDER-PRIORITIZED |

Running the lead's own published bytes at a qualifying commit reproduces
**block-e's** order, not the deck's.

## The P0.1 table now contradicts itself

Its REQ-E-12 dismissal reads:

> the bracketed `[Pri]` labels that REQ-main-6 now reads change #2's and #3's
> opportunity enough to swap them. Re-run at `714db83` and the deck's order is correct.

The lead's own later commit `7f16bc0` reads:

> Re-running the pin over that corrected input produces a byte-identical top five
> — same order, same rank_score, same opportunity to four decimals. … the parser
> fix is correct in itself and **moves nothing in the packet**.

Both cannot be true. REQ-E-12 was dismissed on exactly the grounds `7f16bc0`
retracts, and the dismissal is still standing in the table `docs/SLIDES.md` §4 is
aligned to.

## Asked for

1. **State which artifact produced the authoritative table**, with its two input
   hashes. If they are not `9bbc1301…` / `598a2edf…`, the pin and the table are
   describing different runs and one of them must move.
2. **Reopen REQ-E-12.** Block-e reported this order and was told it was a
   pre-`5aa09ea` artifact. On the published hashes it is what the pin produces.
3. **Do not present rank 2/3 until 1 is answered.** Ranks 1, 4, 5 and all five
   verdicts are stable across both runs and are safe to show.

## What block-d cannot establish

`out/wp-pinned`'s manifest records `github.mode: "fixture"`, retrieved
`2026-08-01T05:25:10Z`, while the pin's provenance line names a snapshot
retrieved `2026-07-31T09:15:22Z`. Different acquisition route, identical roadmap
hash — which is the point of publishing a hash, but worth stating rather than
hiding. Block-d also cannot see which artifact the lead's table was generated
from; only that it is not one whose inputs hash to the published values.

See [[REQ-D-08]], [[REQ-D-09]].
