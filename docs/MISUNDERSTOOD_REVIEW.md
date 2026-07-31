# Hand-check: every MISUNDERSTOOD result

Per `docs/blocks/BLOCK-E.md`, adjudicating 100% of shipped MISUNDERSTOOD
verdicts is the **must-ship** deliverable (bulk calibration is the
nice-to-have). One blind question per row, asked without seeing the model's
reasoning:

> "Does this issue address what the user is trying to DO, or only what they
> reported happening?" -> `job` / `symptom_only` / `neither`

## Status (2026-07-31, updated): one real, earned MISUNDERSTOOD, hand-checked

Block-d regenerated `examples/demo/{signals,roadmap,needs,gaps,top_gaps}.json`
by running the actual pipeline (`examples/regenerate_demo.py` -> `src.run
analyze`) over synthetic ExamplePress inputs -- this is no longer hand-typed
JSON, every field is code-produced and schema-valid (commit
`3830175`). That run shipped **one real MISUNDERSTOOD verdict**, hand-checked
below. This is the first MISUNDERSTOOD result that both (a) exists in a file
this review can actually read and (b) was verifiably produced by the pipeline
rather than typed in. The must-ship is satisfied for real, not vacuously, for
this corpus.

Separately, the **real WordPress corpus's own MISUNDERSTOOD status** (0 fires
at the shipping retrieval pool of 10 signals/774 roadmap items;
`docs/status/BLOCK-C.md`) is a different, still-open item -- see "WordPress
corpus" below. Don't conflate the two: one is the synthetic demo fixture
(shareable, already committed), the other is the real product corpus (not
committed, license-restricted).

## Gap `Ga2525612f63f`: "Recoverable media uploads" -- agree with MISUNDERSTOOD

- **Need (`N7f915d83a416`):** "Recoverable media uploads" -- upload media in
  the background and recover individual failures without restarting.
- **Symptom:** users reporting stalled/frozen uploads and losing an entire
  batch when one image fails.
- **Matched roadmap item (`R000001`):** "Warn the author when a media upload
  fails or stalls" -- quoted text: *"Show an error banner when uploads fail
  or stall and block the publishing workflow."* Priority: not low (assigned
  to a dated release milestone, score 0.55) -- this item is actively planned,
  not backlog.
- **Shipped verdict:** MISUNDERSTOOD.
- **Blind question answer:** **symptom_only.** The roadmap item tells the
  user an upload failed and blocks the workflow until they deal with it. It
  does not upload in the background, and it does not let a single failed
  image be retried without restarting the whole batch -- the two things the
  job statement actually asks for. If anything, "block the publishing
  workflow" cuts against the job (continue writing while it uploads).
- **Hand-check: agree.** This is a clean, well-evidenced MISUNDERSTOOD, not a
  borderline call.

Why it's defensible, from the gap's own `metadata.framing` block (deterministic,
inspectable, not a model's assertion):

- **Symptom coverage: 100%** (5 of 5 IDF-distinctive symptom terms --
  `block`, `fail`, `stall`, `workflow`, `publish` -- are covered by R000001's
  text).
- **Job coverage: 0%** (0 of 5 distinctive job terms -- `background`,
  `failure`, `individual`, `recover`, `restart` -- appear in any candidate).
- Same measure, same 50% cutoff, applied symmetrically to both sides -- this
  is exactly the "why it's not just semantic search" argument from the
  defense-drill trap table.

Evidence check: 6 quotes cited (`S000001`, `S000003`-`S000007`), all
independently verified (`metadata.verification.valid: true`,
`valid_quote_count: 6`). Sample quotes: *"Every photo upload stalls halfway
and I must start the whole gallery upload again"*; *"If one picture in a
gallery upload fails, the entire batch of images is lost."* Both plainly
support the job statement (recover one failure without restarting) and are
distinct from what R000001 actually promises (a warning, not a recovery).

This gap is recorded in `eval/demo_fixture_misunderstood_review.json` in the
labels-schema shape.

## WordPress corpus (real product data): resolved -- 0 MISUNDERSTOOD, confirmed

Ran the real pipeline locally (own venv, `src.ingest` + `src.run analyze
--embedding hashing --mode exploratory_snapshot`, no Gemini credentials
needed) against the actual WordPress corpus. Ingestion independently
matches `docs/status/BLOCK-C.md` exactly (2,974 signals / 774 roadmap
items), and the verdict result matches too: **0 of 6 real gaps are
MISUNDERSTOOD.** Nothing from this run is committed (`data/CLAUDE.md`
boundary) -- what follows is aggregate facts and public roadmap text only.

The near-miss ("Dependable account and self-hosted access") now has its
full picture:

- **Symptom coverage 46%** (2 of 4 IDF-distinctive terms), **job coverage
  22%** (1 of 4) -- matches the lead's `0.46`/`0.22` numbers exactly.
- **But its actual verdict is IGNORED, not a MISUNDERSTOOD near-miss.**
  Its overall similarity to the closest roadmap match ("Site Picker screen
  duplicated instance in back stack") is 0.345, below `τ_low` (0.38) --
  the gate routes it to IGNORED before the framing-coverage comparison is
  even the deciding factor. The 46%/22% split is real and diagnostic (it's
  computed either way), but it doesn't make this gap "one step from firing"
  in the strict verdict-tree sense; it's a genuinely weak match on the
  merits, not primarily a threshold near-miss.
- Since there is no MISUNDERSTOOD verdict on WordPress to adjudicate
  (0 of 6), the 100%-adjudication must-ship is satisfied vacuously for this
  corpus, same conclusion as before -- but now confirmed by a real run
  rather than reported second-hand. Keep using the ExamplePress gap above
  as the real, verified MISUNDERSTOOD illustration on stage, and be precise
  that it's the demo corpus, not WordPress, since WordPress itself has none
  to show.

## Historical: the old hand-typed fixture (superseded, kept for the record)

Before block-d's regeneration, `examples/demo/gaps.json` was hand-authored
JSON containing two MISUNDERSTOOD claims that used fields absent from the
real `Gap` model (`symptom`, `confidence`, `confidence_kind`,
`supporting_signal_ids`, `confidence_features`) -- the pipeline could not
have produced them. That finding (independently confirmed by block-d with
three additional crash-level bugs: bad `priority` shape, `jtbd` vs.
`jtbd_statement` field drift, and 7 schema-validation errors per gap) is what
drove the regeneration. The file no longer exists in that form; this section
is kept only so the earlier finding stays traceable, not as an active
exhibit.

## What this means for the live defense

- **Lead with the ExamplePress gap above** for "walk me through a
  MISUNDERSTOOD verdict" -- it's real, verified, code-produced, and the
  100%/0% coverage split is a clean, inspectable number.
- For the real WordPress corpus specifically, be precise: MISUNDERSTOOD
  hasn't fired yet at the shipping depth; the branch is tested and reachable
  (this gap proves it fires and discriminates on real pipeline code), and the
  WordPress runner-up is one step short -- still pending its full text for a
  proper adjudication.
- The schema-mismatch finding on the old fixture is now historical -- don't
  bring it up as a current bug, block-d already fixed it and added regression
  tests (`tests/test_run.py`) so it can't silently drift back.
