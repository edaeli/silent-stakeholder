# Human labels

**Current state: no labels exist, and nothing is calibrated. See [STATUS.md](STATUS.md).**

`dev_labels.example.json` documents the schema but is not a calibration dataset. Create real labels
from immutable need/roadmap artifacts, use at least two reviewers, and retain out-of-fold predictions.
Working label files may contain review excerpts and should remain private unless cleared for release.

Two things to know before you start labelling:

- **The 30-pair worklist is a pilot and cannot calibrate anything.** `--min-calibration-labels`
  defaults to 100 (`src/run.py:577`). Adjudicating all 30 leaves the run uncalibrated, by design.
  Use them for verdict-agreement and error analysis, or extend the worklist past 100.
- **`_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` is in this directory.** A filename is not an
  access control. Move it out of the labelling working set before annotation begins, or the labels
  are contaminated and every downstream statistic is silently void.

