# REQ-A-06 — regenerate the v2 worklist from the pinned release run

**Owner:** Block E + integration lead

**Severity:** P0 before human labelling; P1 for calibration claims

**Scope:** `eval/labeling_worklist.json`, its generator/instructions, and the
selected release artifact. Block A only supplies export/return validation.

## Current conflict

At shared main `ee9cb58`, the release pin is the offline `HashingEmbedder`, LLM
disabled, `data/processed/wordpress-open`, `as_of=2026-08-01T00:00:00Z`, code
commit `714db83` or later. The checked-in v2 worklist instead declares
`"run": "out/wp-current"` and contains the six sentence-transformers need IDs.
Block E's own status says that set no longer matches the shipping hashing need
set. Human work performed on it therefore cannot bind to the pinned packet.

There is a second schema conflict:

- the worklist says `schema_version: "2.0"` and each reviewer records only
  `coverage`, `verdict`, and `notes`;
- the first section and embedded reference generator in
  `docs/LABELING_INSTRUCTIONS.md` still describe v1 fields
  `need_supported`, `public_artifact_match`, and
  `public_claim_defensible`, and later call the current file a nine-row demo
  fixture;
- `docs/LABEL_PIPELINE_CONTRACT.md` and `src/run.py` identify
  `public_claim_defensible` as the sole calibration outcome, but v2 does not
  collect that judgement from either reviewer.

The v2 sheet remains useful for verdict/coverage agreement, but by itself it
cannot substantiate a calibration label or the assertion `adjudicated: true` for
`public_claim_defensible`. Thirty rows also remain below the configured minimum
of 100 matched adjudicated labels.

## Required sequence

1. Freeze one exact hashing release run from the current post-audit commit and
   publish its `gaps.json`, `needs.json`, `roadmap.json`, and `run_manifest.json`
   hashes in the release pin.
2. Regenerate near-miss distractors from that exact run, retaining v2's useful
   cosine-rank 2–50 sampling and a blank two-reviewer sheet.
3. Choose and document one schema:
   - for agreement only, keep `coverage` + `verdict` and state explicitly that
     the result must not be passed to the calibrator; or
   - for future calibration, additionally collect each reviewer's independent
     `need_supported`, `public_artifact_match`, and
     `public_claim_defensible`, plus an explicit adjudicated value for every
     field consumed by `dev_labels.json`.
4. Update the human instructions and their embedded generator to that same
   schema/version and remove obsolete nine-row/v1 status prose.
5. Export only after `scripts/reviewer_packet.py` confirms every need/roadmap ID
   and embedded field against the frozen run. Two uncontaminated humans then
   label independently; no script or AI sets `adjudicated: true`.
6. Preserve the raw reviewer decisions and agreement result. If calibration is
   intended, extend to at least 100 matched rows with both defensible outcomes
   before fitting or using probability language.

## Answer-key boundary

The committed file named `_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` is
reported by Block E as both stale and contaminating. Block A did not open or
copy it. The repository owner should remove it from the active tree and keep any
new answer key outside the repository; history remains contaminated for anyone
who already saw the old analysis, so reviewer independence must be assessed by
person, not by file deletion alone.

## Acceptance

- The worklist `run` and PACKET hashes identify the exact pinned artifact.
- All worklist need/roadmap IDs and embedded text validate against that artifact.
- Instructions, generator, JSON schema, reviewer fields, and intended use agree.
- A returned subset, alien ID, wrong gap ID, incomplete reviewer row, or
  non-adjudicated label is refused rather than partially bound.
- Any calibration claim has at least 100 matched adjudicated rows, both target
  outcomes, and the evaluation artifacts required by the release policy.
