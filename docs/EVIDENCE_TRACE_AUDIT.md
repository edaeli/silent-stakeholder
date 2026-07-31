# Independent audit of the headline gap's evidence trace

**Run 2026-08-01 by block-e.** Read-only. Verified **without using
`src/verify.py`** — the point is not to re-run the verifier, it is to check the
verifier's claim with independent code.

Target: `Ge8ce84f342e3`, *"Lossless drafting and publishing"* — the one
MISUNDERSTOOD verdict on the real corpus, and therefore the gap the whole pitch
now rests on. The pipeline reports `valid: true, valid_quote_count: 398`. That is
the verifier grading its own homework, and "how do I know you didn't make this
up?" is a rubric question.

## Result: the evidence trace is real. 398/398, fully accounted for.

### Stage 1 — ID grounding

| check | result |
|---|---|
| quote IDs absent from the corpus | **0** |
| cited `signal_ids` absent from the corpus | **0** |
| quote IDs not declared in `signal_ids` | **0** |
| duplicate quote IDs | **0** |

### Stage 2 — quote fidelity, exact vs. fuzzy

`config/pipeline.json` sets `verification.fuzzy_quote_threshold: 0.92`, so the
verifier *would* accept an 8% mismatch. The single boolean it emits does not
distinguish "exact" from "passed fuzzily", so I separated them:

| | count |
|---|---|
| **EXACT substring of `Signal.text`** | **398 / 398** |
| passed only via fuzzy match | **0** |
| would fail even fuzzy | **0** |

**The fuzzy tolerance was never exercised.** So the defensible claim is stronger
than the config implies — not "within 8%", but *exact*. Worth saying that way on
stage, and worth knowing that the 0.92 slack exists in case a judge reads the
config.

### Stage 3 — offsets

`start`/`end` locate the span exactly for **398 / 398**. None absent, none wrong.
So the explorer can highlight the cited span in the source and it will land on the
right characters.

### Stage 4 — is `Signal.text` itself faithful to the original corpus?

This is the check nobody had done, and it is the one that matters: stages 1–3 all
verify quotes against `Signal.text`, which is *itself pipeline output*. If ingest
had mutated the text, every quote could verify perfectly against a corrupted
source.

Downloaded the upstream corpus (`sealuzh/user_quality/csv_files/reviews.csv`,
288,065 rows, 3,200 for `org.wordpress.android`) and traced all 398 cited signals
back to it:

| | count | meaning |
|---|---|---|
| byte-identical in the original CSV | **226** | untouched |
| identical after whitespace normalisation | **171** | ingest collapses runs of whitespace |
| differs by 2 characters | **1** | Unicode/encoding artifact, see below |
| **unaccounted for** | **0** | **nothing fabricated, nothing truncated** |

**All 398 trace back to a real review.** The chain *original corpus →
`Signal.text` → quote span → offsets* is intact end to end.

The one outlier, `S9c08c1705d1e`: 2 characters differ out of 190 (normalised
similarity 0.9895), and the differing characters decode as Hangul jamo on the
signal side — an encoding artifact between how `pandas` and the ingest reader
decode one byte sequence. Its quote still verifies exactly against `Signal.text`.
Immaterial to the verdict; recorded because 1-in-398 deserves naming rather than
rounding away.

## Two honest qualifications for the defense

Neither is a defect. Both are things to say before a judge finds them.

**1. `Signal.text` is whitespace-normalised at ingest.** 171 of 398 cited signals
differ from the original by collapsed whitespace. `src/CLAUDE.md` invariant 3 says
*"`Signal.text` is never rewritten **after** ingestion"* — technically satisfied,
since the normalisation happens *at* ingestion. But if asked "are these the user's
exact words?", the honest answer is **"exact, modulo whitespace collapsing"**, not
an unqualified yes. Suggested: the invariant's wording could say so explicitly
(`src/CLAUDE.md` is the lead's file).

**2. This gap cites 398 signals — 13.4% of the whole corpus.** That is a large
cluster, and a sharp judge may ask how one need accounts for an eighth of all
reviews. The answer should be prepared. It is not evidence of a problem — draft
and save failures plausibly are that prevalent in a 2016–17 blogging app — but
"our top need cites 13% of the corpus" invites the question of whether the cluster
is an over-merged umbrella. Nobody has checked cluster cohesion for this need;
that is the obvious follow-up if there is time.

## What can now be claimed, precisely

> "Every one of the 398 cited quotes is an exact substring of the stored review
> text — not fuzzy-matched, though the pipeline would have allowed 8% slack. Every
> ID resolves. Every character offset lands correctly. And we traced all 398 back
> to the original published corpus: 226 byte-identical, 171 identical once
> whitespace is normalised at ingest, one differing by two characters from an
> encoding artifact. Nothing fabricated, nothing truncated. Verified with code
> independent of our own verifier."

## Limits

- One gap audited — the one that matters most, not all six.
- Whitespace normalisation was *inferred* from the diff pattern (171/172 misses
  resolve under it), not read out of `src/ingest.py`. The conclusion is robust;
  the mechanism is attributed, not source-confirmed.
- Reproduce with the ~60-line probe in block-e's scratchpad (block-e may not
  commit `.py`); it needs `data/raw/reviews_upstream.csv`, see
  `docs/DATA_INVENTORY.md`.
