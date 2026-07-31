# Evaluation status

**Nothing in this repository has been calibrated.** Every shipped run reports
`calibrated: false`, `label_count: 0`, `calibrated_confidence: null` on every gap, and labels itself
`uncalibrated_evidence_score_not_probability`.

Saying that plainly is the point of this file. The number a judge sees is a **ranking score**, and
we would rather be asked why than be caught implying otherwise.

Last verified: 2026-07-31, commit `33b3e1e`.

## Inventory

| Asset | State |
|---|---|
| `labels.schema.json` | contract — requires ≥2 reviewers and per-pair adjudication |
| `dev_labels.example.json` | 4 illustrative rows; **rejected by the calibrator by design** |
| `labeling_worklist.json` | 30 pairs, fields ready for `reviewer1` / `reviewer2` / `adjudicated_verdict` |
| `_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` | 30 sealed entries — see contamination risk |
| `demo_fixture_misunderstood_review.json` | hand-check fixture for the MISUNDERSTOOD gate |
| **`dev_labels.json`** | **does not exist** — the only missing artifact |
| `out/calibration.png` | never produced, because the above does not exist |

## The arithmetic problem — read this before labelling

`src/run.py:577` sets `--min-calibration-labels` to **100** by default.
`config/pipeline.json` sets `min_isotonic_labels` to **1000**.

The worklist holds **30 pairs** — which is exactly the pilot size `eval/CLAUDE.md` prescribes
("start with 30+ pilot labels... then expand to the release thresholds"). The worklist is not
wrong; it is a pilot, and pilots do not calibrate.

**So labelling every pair in the current worklist still produces no calibration.** 30 < 100, the
calibrator will correctly refuse, and the run stays uncalibrated. That is the designed behaviour —
`eval/CLAUDE.md` says smaller sets "are for pilot error analysis, not probability claims." Worth
stating loudly anyway, because nobody should spend an evening adjudicating 30 pairs expecting a
reliability curve at the end of it.

Three honest options:

1. **Extend the worklist to ≥100 matched pairs** with both outcomes represented, then adjudicate.
   This is the only route to a genuine calibrated number, and it is a real cost — two independent
   reviewers over 100+ pairs.
2. **Keep 30 as a verdict-agreement check, not a calibration set.** 30 double-reviewed pairs support
   a defensible inter-rater agreement statistic and a spot-check of the verdict tree. That is a
   worthwhile claim on its own — it is just not calibration, and must never be described as such.
3. **Ship uncalibrated and say so**, which is the current state and is defensible.

Option 2 is the best value for the time available. It converts existing work into a real claim
without overstating it.

## Contamination risk — act on this before labelling starts

`_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` sits in the same directory as the worklist it
answers, and both are committed to the repository.

**A filename is not an access control.** Anyone labelling can open it — by accident, by grep, by
tab-completion, or by an agent reading the directory. If that happens, the labels are contaminated
and every downstream statistic is void, silently and unrecoverably.

The `labeling-protocol` skill is explicit that calibration inputs must not be contaminated. Before
annotation begins, move the key outside the labelling working set: a separate private location, or
at minimum a directory the annotators are not asked to open. Then record who held it and when it was
unsealed.

Also note: the key was committed in the same change as the worklist, so it is in the git history
regardless of what happens to the working tree. Removing the file later does not un-publish it to
anyone who has already cloned.

## What may be claimed today

Defensible:

> The confidence number is feature-derived — computed from evidence volume, diversity, consistency
> and coherence — not produced by a model. The run marks it uncalibrated because we have not
> adjudicated the labels that would justify calling it a probability.

Not defensible, and retracted on 2026-07-31 after `artifact-red-team` flagged it:

> ~~"here is the calibration that proves it"~~

The artifacts, `top_gaps.json` and `app.py` were always honest; only the review prose was not. The
correction is recorded in `docs/COMPETITOR_REVIEW.md` and `review/TECHNIQUES.md`.

## Route to a calibrated number

1. Extend `labeling_worklist.json` to ≥100 matched need/roadmap pairs, stratified across verdicts and
   similarity bands, with both outcomes present.
2. Move the answer key out of the working set.
3. Two independent reviewers per pair; record disagreements rather than resolving them silently.
4. Adjudicate to `dev_labels.json` against `labels.schema.json`.
5. Run with `--labels eval/dev_labels.json`. Cross-fitted Platt is selected at modest sample sizes;
   isotonic stays unavailable below 1,000 labels.
6. Report ECE and Brier alongside the reliability diagram, and keep the "uncalibrated" wording
   anywhere the label count falls short.

See `docs/ANNOTATION_GUIDE.md` and the `labeling-protocol` skill.
