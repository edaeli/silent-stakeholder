---
name: labeling-protocol
description: How to produce hand labels that make confidence calibration and threshold tuning defensible, without contaminating them. Load before creating eval/dev_labels.json, designing a labelling worklist, tuning thresholds on labels, or fitting a calibrator. Triggers: "label", "dev_labels", "annotation", "calibration set", "ground truth", "inter-rater", "stratified", "tune thresholds".
---

# Labelling protocol

Labels are the only thing standing between "our confidence is 0.71" and "our
confidence is decorative". They are also the easiest artifact in the project to
quietly ruin.

## The contamination rule — the one that matters most

**Label before you see the model's prediction.** Reading the verdict first
anchors you, you agree with it more often than you should, and your reliability
curve comes out looking excellent while meaning nothing. Build the worklist so
the prediction is *not visible* on the row being labelled. If you have already
seen a prediction for a pair, that pair is burned — label a different one.

## Split the sets, never reuse

- **Tuning subset** — sets `low` / `high` / `symptom_delta`.
- **Calibration subset** — fits the probability mapping.

They must be **disjoint**. Using the same rows for both fits the thresholds to
the same data that then certifies them, and the resulting curve overstates how
well you are calibrated. Split before you start, not after.

## Stratify deliberately

A label set drawn only from confident, obvious rows teaches you nothing about the
0.5 bucket — which is exactly where a judge will probe. Cover:

- all three verdicts (IGNORED / UNDER-PRIORITIZED / MISUNDERSTOOD)
- the whole score range, especially the ambiguous middle
- both outcomes — you need defensible *and* indefensible examples. A set where
  every row is "yes" cannot fit a calibrator at all.

## Agree on definitions before scaling up

Have two people label the **same 10 pairs** independently, then compare. High
disagreement does not mean the labellers are careless — it means the verdict
definitions are ambiguous. Fix the definitions, then label the rest. Doing this
after 100 labels means relabelling 100 labels.

Write down *why* on the hard cases. Those notes become live-defense answers when
a judge asks about a borderline gap.

## How many labels buy what

| Labels | What you may claim |
|---|---|
| < 30 | Nothing. Report **UNCALIBRATED** |
| 30–99 | Pilot error analysis only. Still **UNCALIBRATED** |
| 100–999 | Cross-fitted Platt scaling, with a small-sample warning |
| ≥ 1000 | Compare Platt vs isotonic on out-of-fold Brier/ECE |

**Target 100+.** Below it there is no reliability diagram, and the diagram is the
single highest-ROI artifact for the live defense. 100 labels across four people
is ~25 each — roughly an hour apiece.

## Never claim calibration you did not earn

If you are below the threshold, the artifact and the UI must both say
**uncalibrated**, and you say it on stage before anyone asks. Honesty about a
limitation costs a sentence. A caught overclaim ends the review.

## Make the worklist humans can actually use

The people labelling should not have to read code. Emit a flat CSV/JSON with the
need statement, the candidate roadmap item, and an empty judgment column — plus a
one-paragraph instruction at the top. Track who labelled what so two people do
not silently duplicate each other's rows.
