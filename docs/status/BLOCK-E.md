# BLOCK E — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other agents and the lead find
out what you did, because nobody sees your branch until a merge train.

## Now
Waiting on the real MISUNDERSTOOD gap's need/roadmap pair (1 of 34, per
`docs/blocks/BLOCK-C.md`/`BLOCK-E.md`'s ablation) to finish the must-ship
100% adjudication. Also waiting on a real `out/gaps.json` +
`out/roadmap.json` + `out/needs.json` to grow the 30-pair worklist past 9.

## Done
- `eval/labeling_worklist.json` — blind labeling worklist (JSON, per the
  lane: no `.py`), no model verdict/confidence visible, two independent
  reviewer objects + adjudication fields. 9 pairs from
  `examples/demo/gaps.json` (only data on disk); regenerate against real
  data with the reference generator documented in
  `docs/LABELING_INSTRUCTIONS.md` (script isn't committed — lane forbids
  `.py` — but is reproduced there in full for reproducibility).
- `docs/LABELING_INSTRUCTIONS.md` — process for the two reviewers + the
  100%-MISUNDERSTOOD-adjudication rule.
- `docs/MISUNDERSTOOD_REVIEW.md` + `eval/demo_fixture_misunderstood_review.json`
  — hand-checked both MISUNDERSTOOD rows that exist anywhere on disk
  (fixture only: `N000001`/`R000001`, `N000003`/`R000003`), each answered
  against the required blind question (job/symptom_only/neither).
  **Disagree with N000001's verdict** (answer: neither — more defensible as
  IGNORED). Tentatively agree with N000003 (answer: symptom_only). Also
  found: both rows carry fields absent from the real `Gap` model in
  `src/schema.py` — independent confirmation of the demo-fixture bug
  block-d is already fixing.
- `docs/SLIDES.md` — judge deck: problem, scope, method, top-gap walkthrough
  (sourced from `docs/blocks/BLOCK-C.md`'s diagnostic numbers, not
  independently re-run here), **§5 ablation table** with the real 0/34,
  0/34, 34/34, 1/34 MISUNDERSTOOD-fire-rate numbers from
  `docs/blocks/BLOCK-E.md`, limitations, PPSSPP appendix.

## Blocked / need from others
- **Need the real 1-of-34 MISUNDERSTOOD gap's need_id/roadmap_id/quotes**
  handed over (from whoever ran the pipeline / holds `out/gaps.json`) so its
  blind adjudication question can actually be answered. This is the
  must-ship per `docs/blocks/BLOCK-E.md` — everything else in this block is
  the nice-to-have by comparison.
- Need a real `out/gaps.json` + `out/roadmap.json` + `out/needs.json` to
  grow the worklist from 9 pairs to the 30-pair target.
- Flagging for block-d: `docs/MISUNDERSTOOD_REVIEW.md` names the exact
  schema-mismatch fields in `examples/demo/gaps.json` worth checking when
  regenerating the demo file.

## Numbers others depend on
- Worklist: 9 of 30 target pairs — `eval/labeling_worklist.json`.
- MISUNDERSTOOD adjudication: 2 of 3 known instances checked (both fixture,
  both answered against the blind job/symptom_only/neither question); the
  1 real instance is blocked on data access.
- No calibration is being pursued this sprint (`docs/blocks/BLOCK-E.md`
  decision) — confidence stays uncalibrated by design, not by omission.
