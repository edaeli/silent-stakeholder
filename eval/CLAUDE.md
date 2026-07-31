# eval/ — the labels that make confidence real

This directory is small and it carries more defensive weight than any other. It
holds the human judgments that turn a raw score into a calibrated probability and
a guessed threshold into a tuned one.

## `dev_labels.json`

Hand-labeled (need, roadmap) pairs and gap judgments. Two jobs:

1. **Threshold tuning** — set `τ_low`, `τ_high`, `δ` from labeled pairs rather
   than from a default in a blog post.
2. **Calibration** — use cross-fitted Platt scaling with 100–999 labels, then
   compare it with isotonic regression at 1,000+ labels. Smaller sets are for
   pilot error analysis, not probability claims.

## Labeling rules

- **Label before you look at the model's answer.** Reading the prediction first
  contaminates the label and silently inflates your calibration curve.
- Split labels: tune thresholds on one subset, calibrate on another. Reusing the
  same rows for both overfits and produces a reliability curve that lies.
- Two teammates should label the same 10 rows independently early on. If you
  disagree a lot, your verdict definitions are ambiguous — fix the definitions
  before expanding the pilot.
- Record *why* on hard cases. Those notes become live-defense answers.

## The honesty invariant

Below `confidence.min_isotonic_labels`, output must be marked **uncalibrated** in
the artifact and in the UI. Never claim calibration from fewer labels than the
method requires. A small honest pilot is valuable for error analysis, but it
does not make the score a probability.

## Target

Start with 30+ pilot labels covering all verdicts and both ends of the score
range, then expand to the release thresholds above. A set containing only easy,
high-score rows says nothing about the ambiguous bucket a judge will probe.
