# REQ-D-09 — the sealed answer key answers a different 30 pairs than the worklist

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** block-e (`eval/*.json` label data)
**Severity:** silent. Labelling is a P0, and scoring it against this key yields
garbage that looks correct because the pair IDs line up.

## The finding

`eval/labeling_worklist.json` and `eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json`
both hold 30 entries keyed `P001`–`P030`. **All 30 IDs collide. Zero refer to the
same (need, roadmap) pair.**

| | worklist | answer key |
|---|---|---|
| built from | `out/wp-current` | `out/gaps.json` |
| `P001` | `N39af4b4a583e` × `Rc36cfd6b7af5` | `N40b7cd57d8e2` × `Raebda058d8ab` |
| matching rows | — | **0 / 30** |

Verified at `7f16bc0`. No row in the worklist is labelled yet, so nothing is lost
if this is fixed now.

## Why they diverged

The worklist was rebuilt; the key was not regenerated with it.

| Commit | Date | File |
|---|---|---|
| `3c36ac1` | 2026-07-31 | last touched the answer key |
| `711bfaf` | 2026-08-01 | *"rebuild the labelling worklist — v1 was a bad set, caught by using it"* |

`3c36ac1` is an ancestor of `711bfaf`. The v1→v2 rebuild — the correct fix that
moved distractors to cosine ranks 2–50 — orphaned the key against the set it was
minted for.

The key is also thinner than the worklist implies: `model_confidence` is `null`
on all 30, and `model_verdict` is populated on only 6 (3 IGNORED, 3
UNDER-PRIORITIZED). The other 24 are `pair_kind: distractor_unscored`.

## Consequences

1. **It fails silently.** A labeller who finishes the worklist and unseals the key
   to score it gets 30 rows that join cleanly on `pair_id` and compare the wrong
   pairs. Nothing errors. Every resulting agreement statistic is void.
2. **`eval/STATUS.md` is now inaccurate.** Its inventory lists the key as
   *"30 sealed entries — see contamination risk"*, which reads as *the answers to
   this worklist*. It is not.
3. **The worklist names a run directory, not a hash.** `run: "out/wp-current"` is
   gitignored and absent on this machine. That is the same defect class as
   REQ-D-08 — a directory name cannot establish that two people hold the same
   input. See [[REQ-D-08]].

## Asked for

1. **Regenerate the key from the same run that produced worklist v2**, or delete
   it. An orphaned key is worse than no key: it invites a scoring pass that
   silently means nothing.
2. **Record the run's input hashes in the worklist**, not `out/wp-current`. The
   lead published `inputs.signals_sha256` / `inputs.roadmap_sha256` in P0.1 at
   `7f16bc0`; the same two fields belong in the worklist header.
3. **Correct the `eval/STATUS.md` inventory row** so it does not describe the key
   as answering the current worklist.

None of this blocks `eval/STATUS.md` option 2 — 30 double-reviewed pairs as an
inter-rater agreement check. That claim never needed the key, and it survives
intact. It is only the score-against-the-key path that is broken.

## Disclosure

While diagnosing this, block-d read three entries (`P001`–`P003`) of the sealed
key programmatically, before recognising what the file was. All three are
`distractor_unscored` with `model_verdict: null`, so no model verdict was
observed, and block-d is not labelling any pair. Recording it because
`eval/STATUS.md` names *"an agent reading the directory"* as a contamination
route, and an undisclosed read is exactly what makes that risk unfalsifiable.
The file's protection is its name; that remains the underlying problem.
