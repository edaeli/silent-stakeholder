# REQ-D-11 — rank 4 does not survive resampling, and an unshipped need beats it

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (P0.1 table) · block-e (`docs/SLIDES.md`)
**Severity:** presentational, with a deadline. The deck ships a finding that
reproduces 35% of the time, and a candidate we did not ship reproduces more often.

## Measured

`analyze --stability 200` over the pinned input (`out/wp-pinned`, hashes
`signals 9bbc1301…` / `roadmap 598a2edf…`), 80% subsamples, seed 42, written to
`out/wp-stability/stability.json`.

| Rank | Need | Survival | Mean Jaccard | Signals |
|---|---|---|---|---|
| 1 | Dependable account and self-hosted access | 0.995 | 0.191 | 80 |
| 2 | Recoverable media uploads | **1.000** | 0.180 | 137 |
| 3 | Lossless drafting and publishing | **1.000** | 0.322 | 444 |
| 4 | Flexible mobile formatting and customization | **0.350** | 0.101 | 40 |
| 5 | Unambiguous multi-site management | 0.970 | 0.150 | 142 |

Needs that appeared in subsamples but were **not** shipped:

| Need | Survival |
|---|---|
| Responsive, crash-free mobile work | **0.370** |
| Actionable engagement notifications | 0.175 |
| Reliable account | 0.015 |

## The problem, in one line

**`Responsive, crash-free mobile work` (0.370, unshipped) is more reproducible
than `Flexible mobile formatting` (0.350, rank 4 on the deck).**

Rank 4 rests on 40 signals, the thinnest base in the set, and retains only 10% of
its supporting evidence between draws. It is the one finding in the packet that a
resampling question breaks.

## Why this matters more than the number suggests

For a mobile app, *"what about crashes?"* is the single most likely
"here's a gap you missed" challenge a judge will pose. Our own stability run has
already surfaced crash-free operation as a near-miss candidate with a number
attached. That is either the best prepared answer in the packet or the worst
surprise in it, depending entirely on whether we say it first.

## Asked for — a decision, not a code change

Pick one and record it in P0.1 before the deck freezes:

1. **Present rank 4 as a lead, not a result.** Cheapest, and already implemented
   in `examples/product-page/index.html`, which states the 35% and names the
   unshipped candidate that beats it.
2. **Ship a top-4.** Defensible — a principled cut beats a padded list — but it
   contradicts the pinned "5 ranked" result shape, so the pin must move with it.
3. **Defend it explicitly.** Argue that 40 signals is thin but real and that
   survival is not the ranking criterion. Workable only if said before a judge
   raises it.

Whatever is chosen, **prepare `Responsive, crash-free mobile work` as a named
answer.** It should not be the first time we say it out loud.

## What block-d does not claim

Survival is not a probability that a finding is correct. It measures whether a
need reappears when its evidence is disturbed, which is a different question, and
it is computed with no human labels at all. It is reported here because the
evidence score spans only 0.542–0.629 across all five findings and never reorders
anything, so it cannot carry the brief's requirement that confidence
discriminate. Stability can, and does.

Stability is regenerable but not committed: `out/` is gitignored under the data
boundary. Re-run with
`analyze --input-dir out/wp-pinned --out-dir out/wp-stability --stability 200
--as-of 2026-08-01T00:00:00Z`, roughly 9 minutes.

See [[REQ-D-10]], [[REQ-main-8]].
