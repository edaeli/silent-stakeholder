# REQ-D-08 — the pin names an input *directory*; that is still not reproducible

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (P0.1 table)
**Severity:** a fourth non-reproducing run. The demo machine may contradict the deck.

## The pin was fixed for code and left broken for data

`ee9cb58` correctly added a **code commit** to P0.1 and wrote: *"A reproduction
claim that does not name a commit is not a reproduction claim."* The same
sentence is true of the input, and the pin still says only:

| Input | `data/processed/wordpress-open` — 2,974 signals × 774 roadmap items |

That directory is **gitignored**. Its contents differ per machine, and nothing in
the pin distinguishes one ingest from another. Counts match while content does
not — 2,974 / 774 on both sides here, with different numbers out the far end.

## Measured, at `ee9cb58` (well past the required `714db83`)

Block-d ran the pinned configuration on a correctly re-parsed input and still
does not match the lead's authoritative table:

| Need | evidence (mine / lead) | opportunity (mine / lead) |
|---|---|---|
| Dependable account and self-hosted access | 0.6285 / 0.6175 | 13.4704 / **13.2754** |
| Recoverable media uploads | 0.5929 / 0.5567 | 12.5631 / **11.4666** |
| Lossless drafting and publishing | 0.5534 / 0.5590 | 12.0669 / **12.3630** |
| Flexible mobile formatting | 0.5864 / 0.5929 | 10.1029 / **9.1022** |
| Unambiguous multi-site management | 0.5420 / 0.5695 | 10.3017 / **9.3445** |

Verdict **shape matches** the pin exactly — 5 gaps · 2 IGNORED / 3
UNDER-PRIORITIZED / 0 MISUNDERSTOOD. **Rank order does not**: block-d gets
`Recoverable media uploads` at #2 and `Lossless drafting` at #3; the lead and the
deck have them reversed. The two are separated by ~0.5 of opportunity, which is
inside the disagreement.

The opportunity deltas are not a constant offset (+0.195, +1.097, −0.296, +1.001,
+0.957 matched by need), so this is an input difference, not a formula change.

## What block-d already ruled out

The obvious candidate was the `[Pri]` parser, and it was **half** the story:

- `data/processed/wordpress-open` as restored from git history: **234 roadmap
  items carry a bracketed `[Pri]` label, 0 parsed** (`has_explicit_priority:
  false` on every one). That artifact predates `5aa09ea`.
- Re-ingested from the cached `github_raw.json` with current code: **234 of 234
  parsed.** The parser fix is real and applied.

Numbers still differ afterwards, so a second input difference remains. Most
likely the GitHub snapshot itself: block-d re-parsed a **cached** `github_raw.json`
(the `90658a6` snapshot), while `eb6bd84` re-fetched from the live API. Issue
states, labels and ages move between fetches, and all three feed
`opportunity_score`.

## Asked for

1. **Put the input hashes in the pin.** `run_manifest.json` already records
   `inputs.signals_sha256` and `inputs.roadmap_sha256` — the fields exist and are
   free. Publish the pinned run's two hashes in the P0.1 table. Anyone can then
   verify they hold the same input before reporting agreement or disagreement.
2. **State how the pinned input was produced** — live GitHub fetch vs fixture,
   and at what time. `ingest_scope.json` records retrieval time; quote it.
3. Until 1 and 2 exist, a teammate cannot tell whether they disagree with the
   lead or merely hold a different snapshot. That has now produced **four**
   contradictory reports of "the pinned packet".

## Demo risk, today

Whoever presents must run the app against the **same** artifact the deck quotes.
Block-d's local run currently shows `Recoverable media uploads` at #2 while the
deck shows `Lossless drafting` at #2. A judge comparing screen to slide sees a
contradiction. Either the lead ships the pinned artifact's hashes so the demo
machine can confirm a match, or the demo runs on the lead's machine.
