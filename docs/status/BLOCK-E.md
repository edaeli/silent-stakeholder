# BLOCK E — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other agents and the lead find
out what you did, because nobody sees your branch until a merge train.

## Now
Block-d regenerated `examples/demo/**` from the real pipeline (commit
`3830175`, unblocked by the lead's `4c27fba`) and it shipped a real,
code-produced MISUNDERSTOOD verdict. Hand-checked it and agree with the
verdict — `docs/MISUNDERSTOOD_REVIEW.md` now has a genuine, verified
MISUNDERSTOOD illustration to use on stage, not just a description of a
bug. Note: I did **not** touch `src/verify.py`/`rank.py`/`run.py`/`app.py`/
`examples/demo/**` myself — that's block-d's active lane (real teammate,
committing live) and duplicating it there would collide, not help.

Still open: no ranked `out/top_gaps.json` for the real WordPress corpus
(top item on the defense-drill blockers list), and the real WordPress
MISUNDERSTOOD runner-up still only has a truncated name + two numbers, not
full text.

## Done
- `eval/labeling_worklist.json` — blind labeling worklist (JSON, per the
  lane: no `.py`), no model verdict/confidence visible, two independent
  reviewer objects + adjudication fields. 9 pairs from the (now superseded)
  demo fixture; regenerate against real data with the reference generator
  documented in `docs/LABELING_INSTRUCTIONS.md`.
- `docs/LABELING_INSTRUCTIONS.md` — process for the two reviewers + the
  100%-MISUNDERSTOOD-adjudication rule.
- `docs/DEFENSE_DRILL_RESULTS.md` — drill against current state; biggest
  finding is the missing ranked output.
- `docs/MISUNDERSTOOD_REVIEW.md` + `eval/demo_fixture_misunderstood_review.json`
  — **updated for block-d's regenerated fixture.** New primary entry: gap
  `Ga2525612f63f` ("Recoverable media uploads" vs. R000001), agree with the
  shipped MISUNDERSTOOD verdict (symptom coverage 100%, job coverage 0%, 6
  verified quotes). The two old hand-checks (`N000001`/`N000003` on the
  hand-typed fixture) are kept but marked historical/superseded — that
  fixture no longer exists in that form.
- `docs/SLIDES.md` — §4 and §6 updated to lead with the real ExamplePress
  MISUNDERSTOOD example instead of gesturing at an inaccessible WordPress
  runner-up; demo-fixture-bug limitation marked fixed, not in-progress.

## Blocked / need from others
- **Need `out/top_gaps.json` (or equivalent ranked output) for the real
  WordPress corpus.** Without it there is no answer to "why is this #1" or
  "why not gap X" — the single most-asked question in the rubric. Highest
  priority item on this list; see `docs/DEFENSE_DRILL_RESULTS.md`.
- Need the real WordPress corpus's full verdict breakdown (IGNORED /
  UNDER-PRIORITIZED counts) — the 21/13/0 split on record is the old 34-need
  corpus and is stale.
- **Need the WordPress runner-up gap's full need statement + matched
  roadmap item text + quotes** ("Dependable account...", symptom 0.46 vs.
  job 0.22, per `docs/status/BLOCK-C.md`) — now secondary, since we have a
  real verified MISUNDERSTOOD illustration from the demo corpus, but still
  needed to say anything about WordPress specifically.
- **Repo owner**: per the lead's note, block-e needs the real
  `out/{gaps,needs,roadmap}.json` **file-transferred directly, never
  committed** (verbatim review text) — needed to grow the worklist from 9
  pairs to the 30-pair target and to adjudicate the WordPress runner-up.

## Numbers others depend on
- Worklist: 9 of 30 target pairs — `eval/labeling_worklist.json`.
- MISUNDERSTOOD: 1 real, verified, hand-checked example exists (demo
  corpus, `Ga2525612f63f`, agree with verdict). On the real WordPress
  corpus: 0 fires at the shipping retrieval pool (10); runner-up still
  blocked on full text.
- No calibration is being pursued this sprint (`docs/blocks/BLOCK-E.md`
  decision) — confidence stays uncalibrated by design, not by omission.
