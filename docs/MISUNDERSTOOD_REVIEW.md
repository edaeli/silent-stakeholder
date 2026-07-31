# Hand-check: every MISUNDERSTOOD result

Per `docs/blocks/BLOCK-E.md`, adjudicating 100% of shipped MISUNDERSTOOD
verdicts is the **must-ship** deliverable (bulk calibration is the
nice-to-have). One blind question per row, asked without seeing the model's
reasoning:

> "Does this issue address what the user is trying to DO, or only what they
> reported happening?" -> `job` / `symptom_only` / `neither`

## Status: must-ship satisfied vacuously, one exhibit still blocked

**Correction (2026-07-31, from `docs/status/BLOCK-C.md`):** the earlier "1 of
34" real MISUNDERSTOOD gap this review was blocked on was a design-phase
prototype number on the old 34-need corpus. On the current corpus (2,974
signals / 774 roadmap items, 6-need output) at the pre-registered shipping
retrieval pool of 10, **MISUNDERSTOOD fires 0 times.** The 100%-adjudication
must-ship is therefore satisfied vacuously -- there is nothing that ships as
MISUNDERSTOOD to adjudicate.

**New exhibit, still blocked on data:** the runner-up gap, nicknamed
"Dependable account..." in the lead's note, sits at symptom similarity 0.46
vs. job similarity 0.22 -- one step short of the majority threshold. This is
the "why it missed" exhibit for the defense (proves the branch discriminates,
not just that it's silent). I don't have its full need statement, matched
roadmap item text, or quotes -- only the truncated name and the two
similarity numbers from `docs/status/BLOCK-C.md`. **Need the full
need/roadmap pair handed to block-e** (file-transfer, not git commit --
`out/gaps.json` contains verbatim WordPress review evidence) to actually
answer the blind question below for it.

**Checked (2 rows, demo fixture only, kept as process exhibits):** every
MISUNDERSTOOD row that exists in a file this review can read is in
`examples/demo/gaps.json` (`"mode": "demo_fixture"`, synthetic
contract-testing data -- not a real WordPress run; see
`docs/EVALUATION_PROTOCOL.md`). Both are checked below and recorded in
`eval/demo_fixture_misunderstood_review.json`. Neither is the real run; keep
using them as illustrative "here's what the pattern looks like," not as
evidence.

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
  through a MISUNDERSTOOD gap," say plainly that at the shipping retrieval
  depth nothing currently crosses the majority, use N000003's *shape* as the
  illustrative pattern, and pivot to the runner-up ("Dependable account...",
  symptom 0.46 vs. job 0.22) as proof the branch discriminates rather than
  being silently broken.
- The must-ship (100% MISUNDERSTOOD adjudication) is **satisfied vacuously**
  today -- there is nothing shipping as MISUNDERSTOOD. Don't claim more than
  that; don't claim less either (the branch is tested, reachable, and one
  clear step from firing).
- Remaining open item: get the runner-up's full need/roadmap text so its
  "why it missed" exhibit can actually answer the blind question, not just
  cite two similarity numbers.
- The schema-mismatch finding (fixture rows use fields absent from the real
  `Gap` model) is worth relaying to block-d directly -- it's a second,
  independent confirmation that the demo file needs a real regeneration, not
  a hand edit.
