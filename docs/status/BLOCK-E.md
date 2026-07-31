# BLOCK E — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other agents and the lead find
out what you did, because nobody sees your branch until a merge train.

## Now
Ran the defense drill (`docs/DEFENSE_DRILL_RESULTS.md`) against current
state — no live data on this machine, so it's rehearsed against
`docs/status/BLOCK-C.md`'s numbers, not a fresh `python -m src.run all`.
Biggest finding: **we have no ranked `top_gaps.json` to answer "why is this
#1"** — that's now the top item on the unanswered-questions list handed to
the lead, ahead of the worklist/runner-up blockers already open.

Still applies from the prior pass: applied the lead's 2026-07-31 correction
(`docs/status/BLOCK-C.md`) that "1 of 34" MISUNDERSTOOD was a design-phase
prototype figure, now superseded (current: 0 fires at pool 10). Waiting on
the runner-up exhibit's full need/roadmap text, and on real
`out/{gaps,roadmap,needs}.json` (file-transfer, not git — verbatim review
text) to grow the worklist past 9 pairs.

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
  — hand-checked both MISUNDERSTOOD rows that exist in a readable file
  (fixture only: `N000001`/`R000001`, `N000003`/`R000003`), each answered
  against the required blind question (job/symptom_only/neither).
  **Disagree with N000001's verdict** (answer: neither — more defensible as
  IGNORED). Tentatively agree with N000003 (answer: symptom_only). Also
  found: both rows carry fields absent from the real `Gap` model in
  `src/schema.py` — independent confirmation of the demo-fixture bug
  block-d is already fixing. Updated after the lead's correction: must-ship
  is now "0 MISUNDERSTOOD ship, adjudicate the runner-up as an exhibit
  instead," not "find the real 1-of-34 gap."
- `docs/SLIDES.md` — judge deck: problem, scope, method, top-gap walkthrough,
  **§5 ablation table**, now split into (a) the design-phase representation
  ablation (0/34, 0/34, 34/34, still true and still the "you tuned a knob"
  rebuttal) and (b) the current retrieval-pool-sensitivity table (0/0/1/2
  fires at pool 5/10/25/50, source `docs/status/BLOCK-C.md`), limitations,
  PPSSPP appendix.

## Blocked / need from others
- **Need `out/top_gaps.json` (or equivalent ranked output) for the current
  6-need corpus.** Without it there is no answer to "why is this #1" or
  "why not gap X" — the single most-asked question in the rubric. Highest
  priority item on this list; see `docs/DEFENSE_DRILL_RESULTS.md`.
- Need the current corpus's full verdict breakdown (IGNORED /
  UNDER-PRIORITIZED counts) — the 21/13/0 split on record is the old 34-need
  corpus and is stale.
- **Need the runner-up gap's full need statement + matched roadmap item text
  + quotes** ("Dependable account...", symptom 0.46 vs. job 0.22, per
  `docs/status/BLOCK-C.md`) to actually answer the blind adjudication
  question for it, not just cite the two similarity numbers.
- **Repo owner**: per the lead's note, block-e needs the real
  `out/{gaps,needs,roadmap}.json` **file-transferred directly, never
  committed** (verbatim review text) — needed to grow the worklist from 9
  pairs to the 30-pair target.
- Flagging for block-d: `docs/MISUNDERSTOOD_REVIEW.md` names the exact
  schema-mismatch fields in `examples/demo/gaps.json` worth checking when
  regenerating the demo file.

## Numbers others depend on
- Worklist: 9 of 30 target pairs — `eval/labeling_worklist.json`.
- MISUNDERSTOOD: 0 fires at the shipping retrieval pool (10) on the current
  corpus — must-ship adjudication is satisfied vacuously. 2 fixture rows
  hand-checked as process exhibits (not real findings). 1 runner-up exhibit
  blocked on getting its full text.
- No calibration is being pursued this sprint (`docs/blocks/BLOCK-E.md`
  decision) — confidence stays uncalibrated by design, not by omission.
