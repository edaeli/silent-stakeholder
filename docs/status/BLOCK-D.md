# BLOCK D — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other three agents and the lead
find out what you did, because nobody sees your branch until a merge train.

## Now

**⚠️ `REQ-D-10` — the pin's own published bytes do not reproduce the deck's rank
2/3.** The lead published the input hashes at `7f16bc0` (REQ-D-08 accepted), so
the check can finally be run. `out/wp-pinned` matches **both** published hashes
(`signals 9bbc1301…`, `roadmap 598a2edf…`) at code `ee9cb58`, config
`d4ac9ee6…`, HashingEmbedder, LLM disabled, `--as-of 2026-08-01T00:00:00Z`,
2,974 × 774 — every clause of P0.1. All five **verdicts match the lead exactly**.
Ranks 2 and 3 do not: it yields `Recoverable media uploads` `12.5631` at #2 and
`Lossless drafting` `12.0669` at #3, which is **block-e's** order, not the deck's.

The P0.1 table also contradicts itself: it dismisses REQ-E-12 on the grounds that
the `[Pri]` parser "change[s] #2's and #3's opportunity enough to swap them",
while the lead's later `7f16bc0` states the parser fix "moves nothing in the
packet" and yields a byte-identical top five. REQ-D-10 asks which artifact
produced the authoritative table, and reopens REQ-E-12.

**`REQ-D-08`'s `[Pri]` paragraph is superseded — retracting it here.** That
measurement was taken against `out/wordpress-open`, whose roadmap hash is
`853bf577…`, not the pin's. Signals are byte-identical across every local
artifact; only `roadmap.json` moves. So block-d's numbers were never stale code —
they were the pinned input all along, and the parser was not "half the cause"; it
is none of it. `out/wordpress-open` is separately unusable as a baseline: its top
five is `Reliable posts` / `upload` / `log` / `site` / `upload`, all IGNORED and
not ordered by opportunity.

**Before presenting:** ranks 1, 4, 5 and all five verdicts are stable across both
runs and are safe to show. Do not present rank 2/3 until the lead states which
artifact the authoritative table came from.

**`REQ-D-09` — the sealed answer key answers a different 30 pairs.**
`eval/labeling_worklist.json` (v2, from `out/wp-current`) and
`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` (from `out/gaps.json`) share
all 30 `pair_id`s and **zero** (need, roadmap) pairs. The worklist rebuild at
`711bfaf` did not regenerate the key, whose last touch `3c36ac1` is an ancestor.
Scoring against it joins cleanly and compares the wrong rows, silently. No row is
labelled yet, so nothing is lost if block-e fixes it now. Note this changes
nothing about calibration either way: 30 pairs is below the 100-label floor, so
the run stays correctly `uncalibrated_evidence_score_not_probability`.

**Release packet independently reproduced (P0.1).** Ran the lead's pinned
configuration — `HashingEmbedder`, LLM disabled, `data/processed/wordpress-open`,
`--as-of 2026-08-01` — against merged `main` at `149ee85`. Result matches the pin
**exactly**: 5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD ·
5 ranked · uncalibrated. Local artifact: `out/wordpress-release` (uncommitted,
per the data boundary). The deck's top-5 table and all five roadmap matches were
checked line by line against it and agree.

`REQ-main-5` is **satisfied** — `examples/demo/**` was re-emitted by the lead in
`4cb8e54`; it reports FRESH against current code and its four gaps validate
against `Gap`. Nothing further needed from block-d there.

`docs/SLIDES.md` corrected to obey P0.1 rule 1. It had quoted the **retracted
6-gap 3/3/0 shape** the pin explicitly forbids, and presented the
sentence-transformers and `--llm` counts as co-equal results. The pinned packet is
now stated once at the top of §4 and every count resolves from it; the other two
runs are demoted to an explicitly-labelled sensitivity note that carries the
`REQ-D-03` method finding without quoting its counts.

**This file previously said "nothing outstanding for Block D." That was wrong**
and an external audit caught it. Three P0 items in this lane remain open, and one
of the earlier "fixes" was a regression. Corrected below.

Both audit P0s in this lane are now **closed**; one smaller item remains.

1. ~~`src.run demo` only copies~~ — **fixed.** `demo` now runs `analyze` over the
   committed synthetic inputs. Two genuine regenerations are byte-identical apart
   from `generated_at`, and the manifest's `pipeline_config_sha256` /
   `inference_contract_sha256` now match the checked-out code (verified).
   `--copy-only` retains the old behaviour, labelled as meaningless for
   reproducibility. `examples/demo/` regenerated at `bfb5613`.
2. ~~Manifest records intent, not outcome~~ — **fixed.** New `llm_observed`
   block reports measured `calls / cache_hits / retries / failures / tokens` plus
   a `status`: `not_requested`, `requested_but_no_calls`, `partial`, or `ok`.
   `requested_but_no_calls` is the silent-fallback case — Gemini configured,
   nothing succeeded, need text actually from offline frames. Manifest also
   records `code_version` (git SHA) and `embedding.requested_backend` alongside
   the actual class.
3. ~~UI shows no decision evidence~~ — **fixed.** Audit item #4 listed six
   requirements; the first pass only did two. Each gap card now carries a
   *"Why this verdict — open the arithmetic"* expander rendering the
   `score_breakdown` (formula, terms, and the not-a-probability caveat),
   `weakest_assumption` with what would change it, `counterevidence`, and
   `verdict_stability`. A borderline verdict raises a warning naming the gate,
   the flip target, and the margin. The pipeline already computed all of this;
   the UI simply never showed it.
4. ~~No stale-artifact detection~~ — **fixed.** `stale_artifact_reasons()`
   recomputes `pipeline_config_sha256` and `inference_contract_sha256` against
   the checkout and blocks with a red banner on mismatch. Tested in both
   directions — a fresh artifact must pass and a drifted hash must be caught.
5. ~~No committed UI test coverage~~ — **fixed.** `tests/test_app_safety.py`
   (4 tests) pins: every shipped `public_planning_state` resolves to a
   non-grey colour, stale detection works both ways, the raw-signal-text
   fallback stays deleted, and every shipped fixture span verifies.
6. ~~Score defense not renderable (backlog P1.4)~~ — **fixed.** The Confidence
   tab now shows `feature_diagnostics`: which features are constant on this run,
   which discriminate, the evidence-score spread, and
   **`weight_on_constant_features` — 65% on the real run.** The pipeline already
   measured this; leaving it unrendered meant a judge would find it before we
   showed it. Reporting it beats renormalizing it away, which the integration
   backlog lists as an explicit non-goal.
7. ~~Challenge mode searched only the top-k~~ — **partly fixed** (backlog P1.3).
   It now searches the **full inventory**, reports term coverage, cited-signal
   count, nearest roadmap item, score, and *why a below-cut need was cut*; a
   no-match is reported as a measured recall miss with the best coverage
   achieved. **Still lexical, not semantic** — filed as `REQ-D-05`, because the
   proper fix needs a shared retrieval helper so the UI never loads model
   weights.
8. ~~Unaudited raw-HTML sites~~ — **closed.** One of the six
   `unsafe_allow_html` sites did interpolate artifact content
   (`public_planning_state`) into markup; it is now `html.escape`d. The other
   five are static literals or the `<style>` block. Dead `.gap-card`/`.quote`/
   `.mono` CSS removed — leftovers from the raw-HTML evidence rendering that
   native components replaced. `tests/test_app_safety.py` walks the AST and
   fails on any unescaped interpolation into an `unsafe_allow_html` call;
   mutation-checked by removing the escape and confirming the test fails.
9. **"Why this rank" tab** — rank score decomposes into `evidence × priority`,
   both recorded per gap, so any ordering opens into arithmetic instead of an
   assertion. Detects and warns when the two factors *disagree*: on the
   sentence-transformers run, #3 carries a higher evidence score than #2 and
   ranks lower purely on the priority proxy. Test pins that `rank_score` really
   equals that product on the shipped fixture.
10. **Issue-draft export (loop closure, backlog P2.1)** — every gap exports as a
    reviewable markdown draft with verification-gated quotes, acceptance
    criteria, weakest assumption, counterevidence and provenance to the commit
    SHA. **Files nothing** — pinned by a test that greps the draft path for
    network and issue-creation calls. Dedupe keys on a hash of the cited-signal
    ID set, not the title, so rewording cannot file a duplicate — the exact
    failure `review/TECHNIQUES.md` records against nshany. Excerpts capped at 8
    signals × 220 chars: the strongest real gap cites 398 signals (72k chars
    unrendered), and a downloadable file of verbatim reviews is a
    redistribution vector the corpus licence does not permit.
9. **Still open, not block-d's:** source diversity `div` is structurally 0.0 on
   a single-source corpus (`REQ-D-05` §2 — lead for weighting, block-a for a
   lawful second source).

## Done

- `app.py` — provenance is now read **only** from `run_manifest.json` `mode`.
  Previously `artifact_dir()` inferred "this is real data" from a `top_gaps.json`
  merely existing in a directory, so fixtures copied into `out/` rendered with no
  DEMO banner. This was `demo-ui` Invariant 1 being violated in code.
- `app.py` — `verdict_color()` was keyed `"UNDER_PRIORITIZED"` (underscore) while
  `src/schema.py:104` emits `"UNDER-PRIORITIZED"` (hyphen), so amber fell through
  to grey. Fixed.
  **Regression, now repaired:** the same change also deleted `NO_PUBLIC_MATCH`,
  `ACKNOWLEDGED_UNSCHEDULED`, `PARTIAL_COVERAGE_HYPOTHESIS` and `PUBLIC_MATCH`,
  on the reasoning that they appear in no schema. They are not verdicts — they
  are `public_planning_state` values, and the overview card colours by
  **`public_state`, not `verdict`**. Because every real gap carries that
  metadata, deleting them made **100% of rows grey on both the fixture and the
  real corpus**. Both key families are now in `VERDICT_COLORS` with a comment
  saying why neither may be removed. Verified: 0 grey fallbacks on
  `examples/demo` and on `out/wordpress-llm`.
- `app.py` — **verification gate.** The app never loaded `verification.json`,
  and when a quote was missing it fell back to rendering the entire raw signal
  text — on screen, indistinguishable from a verified quote. It now shows a span
  only when `verify.py` marked it `valid`, hides the quote and states the failure
  otherwise, and blocks the whole gap when no verification record exists. Quotes
  render through native Streamlit components instead of interpolated HTML
  (`unsafe_allow_html` 8 → 6). This closes `demo-ui` Invariant 2.
- `examples/demo/` — **regenerated by real pipeline code.** New
  `examples/regenerate_demo.py` holds only the synthetic ExamplePress *inputs*
  (26 signals, 5 roadmap records); every need, verdict, coverage number,
  confidence and rank is produced by `src.run.analyze` — the same function a
  real run uses. Run it with `python -m examples.regenerate_demo`.
  Result: 4 needs, 4 ranked gaps, verdicts
  `UNDER-PRIORITIZED / MISUNDERSTOOD / IGNORED / IGNORED`.
- The MISUNDERSTOOD is *earned*, not asserted. The media need's symptom probe
  scores **1.0 coverage** (`block, fail, stall, workflow, publish` all present
  in R000001) while its job probe scores **0.0** (`background, failur,
  individual, recov, restart` absent from every roadmap record). The corpus is
  authored so that asymmetry exists; the gate finds it.
- Added two regression tests in `tests/test_run.py`: the shipped fixture must
  validate against `Gap` with an in-enum verdict, and every cited signal ID must
  resolve in the fixture's own `signals.json`. These are the tests whose absence
  let the previous fixture drift.
- Regeneration is deterministic: two consecutive runs are byte-identical except
  `run_manifest.json:generated_at` (wall clock, by design).
- All 26 quotes verify as exact substrings of their cited signals; every gap is
  `critique: DEFENSIBLE`. Calibration honestly reports
  `uncalibrated_evidence_score_not_probability`.

Verified: 88 tests pass offline and `ruff check .` is clean, at
`origin/block-d` tip `1b97a65`.

## Blocked / need from others

**Nothing blocked.** The previous blocker — the fixture roadmap carrying
`priority` as a bare string, which crashed `priority_is_low` — was resolved by
the lead in `4c27fba`: `PriorityMetadata` mapping is the canonical shape, and
`gaps.py` stays strict so the drift fails loudly instead of being coerced.
`examples/regenerate_demo.py` emits that shape, so regeneration now runs end to
end.

For the record, the original audit found the old fixture was invalid four
independent ways, not one: `src.run demo` only *copies* (`src/run.py:159`), the
roadmap `priority` was a string, the needs used `jtbd` where `gaps.py` reads
`jtbd_statement`, and `Gap.model_validate` rejected every row with 7 errors
(missing `id`, out-of-enum verdict, five `extra_forbidden` fields). All four are
gone — the fixture is now pipeline output, so it cannot disagree with the code
by construction.

## Numbers others depend on

- Verdict strings that the UI colours, exactly as `src/schema.py` spells them:
  `IGNORED`, `UNDER-PRIORITIZED`, `MISUNDERSTOOD`, `COVERED`. Any producer
  emitting underscores renders grey and reads as "no verdict".
- Demo fixture size: **26 signals, 5 roadmap records, 4 needs, 4 ranked gaps.**
  `needs.json` now exists, so the demo exercises every stage rather than
  skipping stage 1.
- The demo's MISUNDERSTOOD row is `R000001` vs the media need, at symptom
  coverage `1.0` and job coverage `0.0` against the `0.5` cutoff in
  `config/pipeline.json`. Anyone quoting MISUNDERSTOOD numbers on a slide should
  use these, not the old fixture's invented `0.82` confidence.
- Every artifact in `examples/demo/` is wrapped as
  `{"schema_version", "mode": "demo_fixture", "<key>": [...]}`. `analyze` itself
  writes bare lists; the wrapper is added so `mode` travels with the data and
  `app.py` can prove provenance from the file it loaded.
