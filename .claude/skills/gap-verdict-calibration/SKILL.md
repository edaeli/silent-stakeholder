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

**Tune τ_low, τ_high, δ on a hand-labeled dev set** (`eval/dev_labels.json`,
10–30 pairs). Never hardcode a number from a blog post. Being able to say
"we tuned these on held-out labels" is far stronger than quoting a default.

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
| `sentiment_intensity` | mean ABSA intensity across supporting signals |
| `recency` | recency-weighted evidence mass |
| `consistency` | 1 − (contradicting / supporting) |
| `self_consistency` | agreement across N independent LLM samples |
| `method_agreement` | do clustering, ABSA, and the LLM all support it? |

`raw = sigmoid(Σ wᵢ·featureᵢ)` with weights from `config/pipeline.json`.

### Calibration

Map `raw` to a real probability against `eval/dev_labels.json`:

- **≥ `min_isotonic_labels` (30) labels** → isotonic regression (better ECE/Brier).
- **fewer** → Platt scaling (better with small data).
- **too few for either** → report as **uncalibrated** and say so in the UI and on
  the slide. Never claim calibration you did not earn. This is a
  CLAUDE.md invariant, and a judge who catches an unearned claim ends the review.

### The artifact that wins the defense

Produce a **reliability diagram + ECE + Brier** on held-out labels. "Defend this
confidence" is nearly unanswerable with a formula alone and trivially answerable
with a plot:

> "Our 0.7-bucket gaps were correct 68% of the time on held-out labels.
> ECE is 0.04. Here is the curve sitting on the diagonal."

That single plot is the highest-ROI artifact in the whole build. Ship it.

## Part 3 — ranking

```
score = calibrated_confidence × (opportunity_score / 20)
```

Rank by evidence strength, strongest first. Confidence alone would let a
high-certainty triviality outrank a critical near-certainty; opportunity alone
would promote speculation. State the tie-break out loud when asked "why #1".

Always keep the ranked list *below* the cut. When a judge names a gap you
"missed", the winning answer is a live re-run showing it at rank #6 with its
s*, confidence, and which lens failed to fire — a principled cut beats a claim
of omniscience.
