# eval/ — the labels that make confidence real

This directory is small and it carries more defensive weight than any other. It
holds the human judgments that turn a raw score into a calibrated probability and
a guessed threshold into a tuned one.

## `dev_labels.json`

Hand-labeled (need, roadmap) pairs and gap judgments. Two jobs:

1. **Threshold tuning** — set `τ_low`, `τ_high`, `δ` from labeled pairs rather
   than from a default in a blog post.
2. **Calibration** — fit isotonic (≥30 labels) or Platt (fewer) so reported
   confidence tracks observed correctness.

## Labeling rules

- **Label before you look at the model's answer.** Reading the prediction first
  contaminates the label and silently inflates your calibration curve.
- Split labels: tune thresholds on one subset, calibrate on another. Reusing the
  same rows for both overfits and produces a reliability curve that lies.
- Two teammates should label the same 10 rows independently early on. If you
  disagree a lot, your verdict definitions are ambiguous — fix the definitions
  before labeling 30 more.
- Record *why* on hard cases. Those notes become live-defense answers.

## The honesty invariant

Below `confidence.min_isotonic_labels`, output must be marked **uncalibrated** in
the artifact and in the UI. Never claim calibration from fewer labels than the
method requires. 30 honest labels beat 200 careless ones, and a caught overclaim
ends the review.

## Target

Aim for 30+ labels covering all three verdicts and both ends of the confidence
range. A calibration set that only contains easy, high-confidence rows tells you
nothing about the 0.5 bucket — which is exactly where a judge will probe.
