# Hand-check: every MISUNDERSTOOD result

Per `docs/blocks/BLOCK-E.md`, adjudicating 100% of shipped MISUNDERSTOOD
verdicts is the **must-ship** deliverable (bulk calibration is the
nice-to-have). One blind question per row, asked without seeing the model's
reasoning:

> "Does this issue address what the user is trying to DO, or only what they
> reported happening?" -> `job` / `symptom_only` / `neither`

## Status: two rows checked, one still blocked

**Checked (2 rows, demo fixture only):** every MISUNDERSTOOD row that exists
anywhere on disk today is in `examples/demo/gaps.json`
(`"mode": "demo_fixture"`, synthetic contract-testing data -- not a real
WordPress run; see `docs/EVALUATION_PROTOCOL.md`). Both are checked below and
recorded in `eval/demo_fixture_misunderstood_review.json`.

**Blocked (the real one):** `docs/blocks/BLOCK-C.md` / `docs/blocks/BLOCK-E.md`
record that a real WordPress run produced **1 of 34** gaps as MISUNDERSTOOD,
"hand-confirmed," under the shipped framing-word-coverage fix. That is the row
that actually counts for the must-ship, and I cannot adjudicate it here: its
`need_id`/`roadmap_id`/quotes live in `out/gaps.json`, which is real-run
output containing WordPress evidence and is deliberately not committed
(`CLAUDE.md` data-distribution boundary). **Whoever holds that file needs to
hand this specific gap's need/roadmap pair to block-e for the blind question
above** -- it is the single highest-priority open item in this review.

**This is not a substitute for hand-checking the real run.** Treat the two
fixture rows below as the dry run of the process, plus one concrete bug found
along the way.

## N000001 / R000001 -- disagree with the fixture's verdict

- **Need:** "Trustworthy offline-first drafting" -- preserve every edit
  across connectivity loss.
- **Matched roadmap item (R000001):** "Show a warning when network is
  unavailable" -- adds a banner when connectivity drops.
- **Fixture says:** MISUNDERSTOOD.
- **Blind question answer:** **neither** -- the item doesn't meaningfully
  address the reported symptom (drafts disappearing) or the job (preserve
  every edit); it only shares the word "network."
- **Hand-check says:** more defensible as **IGNORED**.

A connectivity banner tells the user their connection dropped. It does not
preserve, queue, or recover a draft. MISUNDERSTOOD is supposed to mean "the
roadmap item substantially engages the surface complaint but misses the
underlying job" -- the `symptom_sim - latent_sim > δ` gate in
`gap-verdict-calibration`. Here the item barely engages the symptom at all.
That is much closer to **no material public roadmap coverage found**, i.e.
IGNORED, than to "addresses the symptom, misses the job."

**Bonus finding:** this gap row carries fields (`symptom`, `confidence`,
`confidence_kind`, `supporting_signal_ids`, `confidence_features`) that
don't exist on the real `Gap` model in `src/schema.py` (which uses
`calibrated_confidence`, `features`, `evidence.signal_ids`, and has no
top-level `symptom`). The current pipeline code could not literally have
produced this row -- independent, concrete evidence for the demo-fixture bug
already flagged for block-d ("regenerate the demo file, it currently claims a
MISUNDERSTOOD result our code can't even produce"). Worth pointing block-d at
this specific row when they regenerate.

## N000003 / R000003 -- plausible, but unverified

- **Need:** "Recoverable background media workflows" -- keep writing during
  a batch photo upload, recover a single failure without restarting.
- **Matched roadmap item (R000003):** "Display media upload progress" --
  per-image progress indicators.
- **Fixture says:** MISUNDERSTOOD.
- **Blind question answer:** **symptom_only** -- the item gives visibility
  into the upload (what was reported) but not recovery from one failure
  without restarting the batch (what the user is trying to do).
- **Hand-check says:** plausible, tentatively agree with the fixture's
  verdict on the shape of the argument.

A progress indicator does engage the surface symptom but says nothing about
"blocks editing" or "restart after failure" -- the actual job. High symptom
similarity, low latent-job similarity is exactly the MISUNDERSTOOD pattern.
This is the more defensible of the two rows.

Caveat: this is a judgment from reading the text, not from a computed
`symptom_similarity`/`latent_similarity` gap -- those fields exist on the
real `Gap` model but aren't populated in this fixture. This row has the same
schema mismatch as N000001/R000001, so it also could not have come from a
real run as-is. Don't cite it on stage as verified; cite it as "here's what
the pattern should look like once we have real numbers."

## What this means for the live defense

- Don't defend either fixture row as a real finding. If a judge asks "walk me
  through a MISUNDERSTOOD gap," use N000003's *shape* as the illustrative
  pattern and the real 1-of-34 result's existence as proof the branch fires at
  all -- but say plainly that this specific fixture row isn't the real one and
  its blind-question adjudication is still pending the actual gap data.
- The must-ship is the **real** MISUNDERSTOOD row's adjudication, not these
  two. Escalate the blocker above (need the real need/roadmap pair) before
  claiming "100% of MISUNDERSTOOD verdicts adjudicated" anywhere.
- The schema-mismatch finding is worth relaying to block-d directly -- it's a
  second, independent confirmation that the demo file needs a real
  regeneration, not a hand edit.
