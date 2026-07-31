# Architecture

## Outcome

The system ranks three to five latent user needs that are weakly represented in a public GitHub
roadmap. A result is useful only when a reviewer can walk from the verdict and score back to immutable
signal and roadmap records.

## Data flow

```text
review source ─┐
               ├─ ingest ─> signals.json ─> needs ─> needs.json ─┐
GitHub API ────┘                 │                               ├─ gaps.json
                                 └─ evidence IDs                 │
roadmap.json ────────────────────────────────────────────────────┘
                                                                  │
human labels ─> confidence calibration ─> calibrated_gaps.json ───┤
                                                                  │
source records ─> verify ─> verified_gaps.json ─> rank ─> top_gaps.json
```

Each stage reads and writes versioned JSON. Re-running a downstream stage does not require a network
pull or another LLM call when its upstream artifact is unchanged.

## Contracts and provenance

- Signals receive stable IDs (`S000001`, …) after canonical sorting.
- GitHub milestones and issues receive stable IDs (`R000001`, …); their provider IDs and URLs remain
  attached for audit.
- Raw source text is immutable after ingestion.
- Every artifact records creation time, configuration, source URLs, scope, and content hashes.
- Pull requests from GitHub's issues endpoint are rejected.
- Absence from a public roadmap is described as “no evidence found in the inspected scope,” not proof
  of organizational intent.

## Need extraction

Production mode uses local sentence embeddings, density-based clustering, aspect sentiment, and one
structured LLM extraction per cluster. The prompt receives a bounded table of signal IDs and text;
the response schema injects those IDs as the only allowed citations.

Offline mode uses TF-IDF plus deterministic clustering and extractive labels. It is intentionally less
semantic but exercises every evidence, gap, confidence, and ranking contract without credentials.

The need object separates:

- `symptom`: what users explicitly report;
- `jtbd`: the outcome users are trying to achieve;
- `kano_class`: basic, performance, or attractive;
- `importance` and `satisfaction`: inputs to the ODI-style opportunity score;
- `supporting_signal_ids`: validated references.

## Roadmap comparison

The same embedding representation is used for needs and roadmap items. The deterministic gate uses
the best similarity and roadmap priority metadata:

```text
similarity < low threshold                        => IGNORED
similarity >= high and symptom/need delta is high => MISUNDERSTOOD
similarity >= high and roadmap priority is low    => UNDER_PRIORITIZED
similarity >= high and priority is active         => COVERED
ambiguous band                                    => REVIEW_REQUIRED
```

An optional LLM may adjudicate `REVIEW_REQUIRED`, but cannot replace the cited match or quote.
Thresholds are configuration, and production values must be fitted on labeled pairs.

## Confidence and ranking

The evidence score is computed from inspectable features: independent evidence volume, source
diversity, contradiction consistency, repeated-generation stability, and method agreement. Sentiment
and recency remain priority/current-relevance diagnostics and carry zero evidence-quality weight.

With enough independent human labels, the score is cross-fitted through Platt or isotonic calibration.
The report includes Brier score, ECE, label count, split method, and bootstrap confidence intervals.
Without a defensible label set the UI says **uncalibrated evidence score** and never displays a
percent sign.

The ranking score is:

```text
calibrated defensibility probability × review-derived priority proxy
```

Critique status and evidence verification are hard filters before top-k selection.
The priority proxy is not survey-validated ODI.

## Runtime boundaries

- Network access is isolated to ingestion and optional LLM inference.
- Cached inputs make the judge-facing demo network-independent.
- The Streamlit app reads cached artifacts and does not mutate evidence.
- Secrets come only from environment variables and are never serialized.
