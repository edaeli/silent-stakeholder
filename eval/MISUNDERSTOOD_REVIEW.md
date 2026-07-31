# Hand-check: every MISUNDERSTOOD result

Scope: every row anywhere on disk with `verdict == "MISUNDERSTOOD"`. Today
that is exactly two rows, both in `examples/demo/gaps.json`
(`"mode": "demo_fixture"`, synthetic contract-testing data -- not a real
WordPress run; see `docs/EVALUATION_PROTOCOL.md`). No real `out/gaps.json`
exists yet (ingestion hasn't run). This review applies
`docs/ANNOTATION_GUIDE.md`'s criteria to those two rows and records the
result in `eval/demo_fixture_misunderstood_review.json` (schema-validated
against `eval/labels.schema.json`).

**This is not a substitute for hand-checking the real run.** Treat it as the
dry run of the process, plus one concrete bug found along the way.

## N000001 / R000001 -- disagree with the fixture's verdict

- **Need:** "Trustworthy offline-first drafting" -- preserve every edit
  across connectivity loss.
- **Matched roadmap item (R000001):** "Show a warning when network is
  unavailable" -- adds a banner when connectivity drops.
- **Fixture says:** MISUNDERSTOOD.
- **Hand-check says:** more defensible as **IGNORED**.

A connectivity banner tells the user their connection dropped. It does not
preserve, queue, or recover a draft. MISUNDERSTOOD is supposed to mean "the
roadmap item substantially engages the surface complaint but misses the
underlying job" -- the `symptom_sim - latent_sim > δ` gate in
`gap-verdict-calibration`. Here the item barely engages the symptom at all;
the only thing it shares with "drafts disappear when I lose signal" is the
word "network." That is much closer to **no material public roadmap
coverage found**, i.e. IGNORED, than to "addresses the symptom, misses the
job."

**Bonus finding:** this gap row carries fields (`symptom`, `confidence`,
`confidence_kind`, `supporting_signal_ids`, `confidence_features`) that
don't exist on the real `Gap` model in `src/schema.py` (which uses
`calibrated_confidence`, `features`, `evidence.signal_ids`, and has no
top-level `symptom`). The current pipeline code could not literally have
produced this row. That's independent, concrete evidence for the bug
already flagged for block-d ("regenerate the demo file, it currently claims
a MISUNDERSTOOD result our code can't even produce") -- worth pointing
block-d at this specific row when they regenerate.

## N000003 / R000003 -- plausible, but unverified

- **Need:** "Recoverable background media workflows" -- keep writing during
  a batch photo upload, recover a single failure without restarting.
- **Matched roadmap item (R000003):** "Display media upload progress" --
  per-image progress indicators.
- **Fixture says:** MISUNDERSTOOD.
- **Hand-check says:** plausible, tentatively agree with the *shape* of the
  argument.

A progress indicator does engage the surface symptom (visibility into what's
uploading) but says nothing about "blocks editing" or "restart after
failure" -- the actual job. High symptom similarity, low latent-job
similarity is exactly the MISUNDERSTOOD pattern. This is the more
defensible of the two rows.

Caveat: this is a judgment from reading the text, not from a computed
`symptom_similarity`/`latent_similarity` gap -- those fields exist on the
real `Gap` model but aren't populated in this fixture. This row has the same
schema mismatch as N000001/R000001, so it also could not have come from a
real run as-is. Don't cite it on stage as verified; cite it as "here's what
the pattern should look like once we have real numbers."

## What this means for the live defense

- Don't defend either of these two specific rows as real findings -- they're
  demo fixture data. If a judge asks "walk me through a MISUNDERSTOOD gap,"
  use N000003's *shape* as the illustrative pattern, and say plainly that
  the number backing it is pending a real run.
- Repeat this exact hand-check (`docs/ANNOTATION_GUIDE.md` criteria, written
  to a labels-schema-shaped file) against every MISUNDERSTOOD row in the
  real `out/gaps.json` the moment it exists. That's the version that
  actually counts toward `eval/dev_labels.json`.
- The schema-mismatch finding is worth relaying to block-d directly --
  it's a second, independent confirmation that the demo file needs a real
  regeneration, not a hand edit.
