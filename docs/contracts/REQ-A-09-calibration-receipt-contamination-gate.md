# REQ-A-09 — strict calibration receipt and answer-key contamination gate

**Owner:** Block E for the worklist, independent human returns, adjudication and
instructions; Block A for `scripts/reviewer_packet.py`; Block D for
`src/run.py`/`tests/test_run.py`; integration lead for `src/confidence.py`,
schema/config/IO, `tests/test_confidence.py`, release policy and active-tree
answer-key removal

**Severity:** P0 before any calibrated-probability or reliability claim

**Depends on:** REQ-A-06 (the worklist schema and exact shipping pin must first
be made consistent)

## Current unsafe admission path

`src/run.py::_calibration_labels` currently excludes a row only when
`adjudicated is False`. A row with the field missing is accepted if it has a
matching ID/pair and `public_claim_defensible`. The consumer does not require a
packet/run receipt, two raw independent human decisions, answer-key
non-exposure, exact expected-row coverage, strict duplicate-key parsing, or
hashes of the returned decisions. The CLI minimum also remains caller-settable
below the documented 100-label policy.

That means a structurally small or fabricated file can cross the boundary from
"evidence score" to `calibrated: true` without proving where the labels came
from. This is a P0 claim-integrity failure even if the calibration math itself
is correct.

The committed file named
`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` is an additional
contamination hazard. This request was prepared without opening it. Removing it
from the active tree prevents new accidental exposure but cannot make a person
who already saw it independent, and it cannot erase prior Git history.

## Required private receipt

One frozen run is selected before packet export. The returned adjudicated label
file must be accompanied by a strict, versioned receipt outside the repository.
At minimum the receipt contains:

- `schema_version` and purpose exactly
  `public_claim_defensible_calibration`;
- packet ID, packet creation timestamp, source commit, dirty flag (false), and
  SHA-256 for the exported worklist, instructions, PACKET record, `gaps.json`,
  `needs.json`, `roadmap.json`, and `run_manifest.json`;
- the exact expected gap/need/roadmap keys and expected row count;
- pseudonymous reviewer A/B IDs, separate return-file hashes and timestamps,
  and explicit attestations `independent: true`, `ai_assisted: false`,
  `answer_key_seen: false`, and `pre_review_seen: false` for each person;
- adjudicator ID, adjudication timestamp, adjudicated-file hash, and an
  attestation that disagreements were resolved from the two preserved raw
  returns rather than copied from an answer key;
- label count, exact binary class counts, calibrator requested, policy minimum,
  and the hashes/versions of the validator and calibration code.

The private receipt and raw reviewer decisions remain outside Git. The public
run manifest records only the receipt/adjudicated-file hashes, aggregate counts,
method, cross-validation facts, and contamination status; it contains no human
identity, notes, private path, or answer text.

An automated exporter may compute hashes and validate structure. It must never
set reviewer attestations, invent a vote, reconcile a disagreement, set
`adjudicated: true`, or infer that a reviewer was uncontaminated. Those are
human assertions.

## Strict consumer behavior

Block A validates the packet return and receipt before handoff. Block D repeats
the binding checks in `src/run.py`; a caller cannot bypass them by passing a raw
label path directly. Use strict schemas with unknown fields forbidden and JSON
parsing that rejects duplicate object keys.

For every accepted row:

- `adjudicated` exists and is exactly JSON boolean `true`;
- `public_claim_defensible` exists and is exactly a JSON boolean;
- gap/need/roadmap identity is complete, internally consistent, unique, and
  binds to the exact frozen artifacts and worklist row;
- both preserved reviewer returns contain independent decisions for that row;
  the adjudicated value and any disagreement resolution are traceable to them;
- no alien, duplicate, conflicting, partial, synthetic, example-only, AI-only,
  or answer-key-derived row is present.

The matched set must equal the expected set; reporting only "at least N
matched" is insufficient. Require at least `max(configured_minimum, 100)`
matched rows and both outcomes, with enough examples of each class for every
stratified fold. Cross-fitted Platt is the default below 1,000 accepted labels;
isotonic is forbidden below 1,000 even when requested. Reported ECE, Brier,
bins, folds and fold methods come only from out-of-fold predictions. The final
all-label calibrator may be used for later unlabeled gaps, but its in-sample
predictions are never evidence of calibration quality.

On rejection, create no calibrated output. A clean manifest says
`calibrated: false`, `calibrated_confidence: null`, and a machine-readable
reason without reviewer answers. Reusing an output directory must not surface a
prior `calibration.png`, prior calibrated gaps, or prior receipt/hash: build in
a clean temporary directory and publish atomically only after success.

## Answer-key and reviewer boundary

Block E and the integration lead remove the named answer-key file from the
active release tree and add a fail-fast protected-path check so no future
answer key or pre-review can enter a blind packet or release commit. Do not
rewrite shared history during the active parallel build. Instead, record the
historical exposure and exclude any reviewer or adjudicator who saw that file,
the AI pre-reviews, or another person's decisions before submitting their own.

If exposure is unknown, the receipt is contaminated. File deletion, renaming,
or a checkbox added by an agent does not repair it. Produce a new frozen packet
and use two demonstrably unexposed humans.

## Acceptance tests

The responsible owners add and pass all of the following offline tests:

1. Missing/null/string/false `adjudicated`, missing/non-boolean outcome,
   duplicate JSON keys, duplicate row identity, conflicting identity fields,
   unknown fields, alien IDs, and partial/extra returned sets are rejected.
2. A changed source commit, dirty source, changed worklist/instruction/artifact
   hash, wrong packet purpose/schema, stale receipt, or mismatched return hash is
   rejected before calibration.
3. Missing/false/unknown independence or contamination attestations, identical
   reviewer identities, an AI reviewer, a reviewer known to have seen the
   answer key/pre-review, or missing preserved raw decisions is rejected.
4. Caller overrides of 0, 1, 4, or 99 labels still fail the hard 100-label floor;
   100 one-class labels fail; a valid 100+ two-class set can use Platt; isotonic
   fails below 1,000 and becomes eligible only at 1,000.
5. A valid receipt binds every expected row exactly once, records class counts,
   receipt/label hashes, cross-fitted ECE/Brier/bins/folds/methods, and produces
   probabilities only for that accepted run.
6. Running uncalibrated into a directory previously used for calibration cannot
   retain or display stale calibrated fields, images, hashes, or probability
   language.
7. The example-label refusal remains covered. A tracked-file gate rejects the
   named answer key, future `*answer_key*` variants, private reviewer returns,
   and AI pre-review material from blind/release packets without reading or
   printing their contents.
8. `release-evidence` and `artifact-red-team` independently verify the receipt
   hash, exact run binding, minimum/class counts, cross-fitted metrics, and
   absence of probability language when any prerequisite fails.

## Fail-closed release rule

Until REQ-A-06 and every acceptance item above pass, the product remains
explicitly uncalibrated. No report, app, deck, README, manifest, or spoken demo
may call an evidence score a confidence probability or cite calibration/ECE/
Brier as release evidence. Uncertain provenance is contaminated provenance;
partial binding is zero binding.
