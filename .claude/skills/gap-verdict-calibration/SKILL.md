---
name: gap-verdict-calibration
description: The roadmap-gap verdict tree (IGNORED / UNDER-PRIORITIZED / MISUNDERSTOOD) and the confidence-calibration protocol that makes the reported number defensible. Load BEFORE editing gap detection, similarity thresholds, priority rules, confidence features, or calibration. Triggers: "gap", "verdict", "IGNORED", "UNDER-PRIORITIZED", "MISUNDERSTOOD", "threshold", "confidence", "calibration", "isotonic", "ECE", "reliability".
---

# Gap verdicts and confidence calibration

## Part 1 — the verdict tree

Deterministic gates first; a model adjudicates **only** the ambiguous band. This
ordering matters for defense: most verdicts are explainable without invoking a
model at all.

```
s*  = max cosine(need, roadmap_item)      r* = argmax item

if s* < τ_low                          -> IGNORED
elif s* >= τ_high:
    symptom_sim = cos(need.symptom, r*)      # matches the surface complaint
    latent_sim  = cos(need.jtbd,    r*)      # matches the underlying job
    if symptom_sim - latent_sim > δ    -> MISUNDERSTOOD
    elif priority_is_low(r*)           -> UNDER-PRIORITIZED
    else                               -> COVERED        (dropped, never shipped)
else                                   -> LLM adjudicator, must cite r* + quote
```

Thresholds live in `config/pipeline.json`, never as literals in code.

**MISUNDERSTOOD is the cleverest verdict and the one judges love.** It means the
roadmap item is near the *words users used* but far from the *job they are doing*.
Example: users say "add dark mode"; the real job is "reduce eye strain at night".
A dark-mode issue scores high on symptom similarity — but if the job is broader
visual fatigue (font scaling, contrast, reduced motion), the roadmap has
misunderstood the scope. The `symptom_sim - latent_sim` delta operationalizes
that deterministically.

`priority_is_low(r*)` is a rule over metadata already parsed at ingestion:
milestone null/backlog, due date far out, open and old, no priority label. Keep
its `reasons` list populated — that list *is* the UNDER-PRIORITIZED argument.

Use a small, double-reviewed pilot to expose ambiguous definitions before
expanding `eval/dev_labels.json`. Tune thresholds and evaluate them on disjoint
folds; 10–30 pairs are useful for error analysis but are not enough to claim
stable held-out performance.

## Part 2 — confidence

### Rule zero

A model's verbalized confidence is **never** the reported confidence. Not as a
default, not as a fallback. Confidence is feature-derived and, where labels
permit, calibrated.

### Feature vector (all in [0,1], all inspectable)

| Feature | Meaning |
|---|---|
| `volume` | log-scaled count of distinct supporting signals |
| `source_diversity` | distinct sources / total — guards against one loud channel |
| `sentiment_intensity` | priority diagnostic; zero evidence weight by default |
| `recency` | relevance diagnostic; zero evidence weight by default |
| `consistency` | 1 − (contradicting / supporting) |
| `self_consistency` | agreement across N independent LLM samples |
| `method_agreement` | do clustering, ABSA, and the LLM all support it? |

`raw = sigmoid(Σ wᵢ·featureᵢ)` with weights from `config/pipeline.json`.

### Calibration

Map `raw` to a probability only with adjudicated labels and out-of-fold
evaluation:

- **30–99 labels** → pilot error analysis only; report an uncalibrated evidence
  score.
- **100–999 labels** → cross-fitted Platt scaling with a prominent small-sample
  warning.
- **≥ `min_isotonic_labels` (1,000) labels** → compare Platt and isotonic by
  out-of-fold Brier/ECE; select the better-supported method.
- **below the selected release threshold** → report **uncalibrated** in both
  artifact and UI. Never claim calibration you did not earn.

### The artifact that wins the defense

Produce a **reliability diagram + ECE + Brier** on held-out labels. "Defend this
confidence" is nearly unanswerable with a formula alone and trivially answerable
with a plot:

> "Our 0.7-bucket gaps were correct 68% of the time on held-out labels.
> ECE is 0.04. Here is the curve sitting on the diagonal."

That single plot is the highest-ROI artifact in the whole build. Ship it.

## Part 3 — ranking

```
score = calibrated_confidence × review_priority_proxy
```

Rank calibrated production output by support probability and a clearly labeled
review-derived priority proxy. ODI-shaped values are heuristics, not validated
ODI scores without an importance/satisfaction survey. For unlabeled runs, use
`evidence_score × review_priority_proxy` and state that neither factor is a
probability.

Always keep the ranked list *below* the cut. When a judge names a gap you
"missed", the winning answer is a live re-run showing it at rank #6 with its
s*, confidence, and which lens failed to fire — a principled cut beats a claim
of omniscience.
