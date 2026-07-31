# config/ — the single source of truth for tunables

Every threshold, weight, and target lives here rather than in code, so a judge
can read all of them in one place and the team can retune without touching
analysis logic.

## Files

- **`apps.json`** — the products under analysis. Each entry pairs the review-side
  `package_name` with the roadmap-side `github_repo`. That pairing *is* the join
  the whole project rests on; only one entry may be `primary`.
- **`pipeline.json`** — thresholds, clustering parameters, confidence weights,
  verification strictness, ranking rule.

## Rules

1. **No magic numbers in `src/`.** If you find yourself typing a threshold into
   analysis code, it belongs here instead.
2. **Thresholds must be tuned on `eval/dev_labels.json`, not guessed.** When you
   change one, record what set it — a threshold you cannot justify is a threshold
   a judge will attack.
3. **`config.py` is the loader; `gaps.py` owns the runtime behaviour.** Cross the
   boundary with `ThresholdSettings.to_gap_thresholds()` so there is exactly one
   source of truth for the numbers and one for what they do.
4. Changing a value invalidates cached `out/` artifacts. Re-run the affected
   stages; do not mix old and new outputs in one report.
5. Never put a secret here. Credentials come from the environment / `.env`.

## Field notes

- `gap_thresholds.low` / `.high` bracket the ambiguous band where a model
  adjudicates. `symptom_delta` is the MISUNDERSTOOD margin — how much better a
  roadmap item must match the surface complaint than the underlying job.
- `confidence.min_isotonic_labels` is intentionally conservative (1,000):
  smaller sets use Platt when calibration is otherwise valid, and unlabeled
  runs report an evidence score rather than a probability.
- `clustering.min_cluster_size` drives how many needs you get. Tune it against
  cluster-size distribution, not vibes.
