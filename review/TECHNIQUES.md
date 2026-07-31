# Technique catalogue

Cross-cutting techniques observed across the three competitor repos — what is
worth adopting, what to avoid, and where we already win. Attribution in brackets.

## Take these

| Technique | Source | Why |
|---|---|---|
| UMAP(384→10) → HDBSCAN, cosine, seeded | arsengspeyan | Density estimation collapses in 384 dims; UMAP preserves local structure where density is meaningful. Noise stays `-1`. |
| Print the confidence arithmetic into the artifact | arsengspeyan | `(0.35 × 1.0) + (0.2 × 0.519) + (0.45 × 0.8) = 0.8138` — auditable at a glance. |
| Re-fetch evidence text from the source record | lilit | Never render a model-supplied quote; look up the stored text for the cited ID. Fabrication becomes impossible by construction. |
| Priority-budgeted digest | nshany | Rank files (config → md → source → other), fill a char budget, cap per file. Fits big artifacts into a context window without losing the important parts. |
| Mock replay mode | nshany | Canned response file makes the demo immune to venue wifi. We have cached fixtures — steal the *framing*. |
| Per-stage `.catch()` | lilit | One failed stage degrades the run instead of killing it. |
| Per-gap `defenseExplanation` field | lilit | Text written specifically for live judge Q&A, generated with the gap. |
| Close the loop — file real tickets | nshany | Turns "here is a gap" into "here is the ticket". The only entry that does this. |

## Avoid these

| Anti-pattern | Source | Failure |
|---|---|---|
| **LLM writes the confidence number** | lilit | `"confidence MUST be an integer from 0-100"`, then clamped. A verbalized percentage has no relationship to an empirical hit rate. Our invariant 5. |
| **LLM assigns severity and ranks** | nshany | `gaps: List[Gap]  # ranked, most important first` — priority is model opinion, not reproducible. |
| **Hardcoded merge groups** | arsengspeyan | `MERGE_GROUPS = [{"clusters": ["c_09","c_20","c_22"]}]` — editorial curation that dies on a re-cluster or a new app. |
| **Calling a formula "calibrated"** | arsengspeyan | Weighted sum ≠ calibration. No labels, no reliability curve, no ECE/Brier. |
| **Confidence derived from the verdict** | arsengspeyan | `gap_clarity` (weight 0.45) is a lookup on the verdict. Confidence partly restates the verdict rather than testing it. |
| **Cache key over a prompt prefix** | lilit | `hash(model + prompt.slice(0,200))` with a 32-bit djb2. Shared instruction preambles collide → wrong cached answer, silently. |
| **Cache key = cluster ID** | arsengspeyan | Their own spec says hash the input. Keying on ID serves stale labels when membership changes. |
| **Lexical clustering for latent needs** | lilit | Jaccard over keywords cannot connect "lost my progress" to "saves disappeared" — the exact inference the brief asks for. |
| **Order-dependent greedy clustering** | lilit | First review claims neighbours, no reassignment. Shuffle the input, get different clusters. |
| **Exact-title dedupe on written artifacts** | nshany | Any rewording creates a duplicate issue in someone's real repo. |
| **Committing the licensed corpus** | lilit | `data/raw/reviews.json` in git with an unresolved redistribution licence. |

## Where we already win

1. **Confidence is feature-derived, and honestly labelled as uncalibrated.** The
   number comes from features, not from a model's opinion, and the shipped run
   marks itself `uncalibrated_evidence_score_not_probability` because
   `eval/dev_labels.json` does not exist yet (`calibrated: false`,
   `label_count: 0`). The Platt/isotonic and ECE/Brier machinery is implemented
   in `src/confidence.py` but **has never run on real labels**, so we must not
   claim calibration — only the honesty of refusing to claim it. Two rivals let
   a model write the number and the third calls a weighted formula "calibrated";
   we are the only entry whose artifact admits what its number is not. **That
   admission is the differentiator — not calibration we have not performed.**
2. **Four stacked evidence defenses.** Enum-constrained decoding, code-side
   revalidation, quote verification against immutable source text, adversarial
   critique. lilit has one and a half; the others have none.
3. **Algorithmic need merging.** Cosine + union-find, order-independent,
   evidence union computed in code. arsengspeyan's is a hand-written constant.
4. **82 passing offline tests**, including a fabrication test. Two rivals have
   zero.
5. **Licence discipline.** We ship a synthetic fixture and an ingest recipe, not
   the corpus.
6. **Tested verdict-tree boundaries**, versus asserted thresholds
   (`SIMILARITY_THRESHOLD = 0.35`, `STALE_DAYS = 730`) with nothing pinning them.

## Where we are behind

1. **Embedding quality on the demo path.** arsengspeyan's ST+UMAP+HDBSCAN beats
   `HashingEmbedder`. We have the real embedder — demo it, never the fallback.
2. **Label distinctness.** `_offline_need_frame` emits ~9 distinct titles from a
   fixed menu of 8 domains, so distinct clusters collapse into identical names.
   This is the same defect we criticise arsengspeyan for. Tracked in
   `docs/contracts/REQ-main-2-friction-and-merge-thresholds.md`; owner block-b.
   **Highest-value remaining fix.**
3. **Legibility of our confidence.** Ours is more defensible but less immediately
   readable than arsengspeyan's printed formula.
4. **No loop closure.** We emit a report; nshany files tickets.
5. **Velocity.** Both live competitors committed at ~17:25; our last was 16:14.

## The two sentences for the defense

> Our confidence number is not a model's opinion — it is feature-derived, and
> the run labels it **uncalibrated** rather than dressing it up as a
> probability, because we have not adjudicated the labels that would justify one.

> We do not redistribute the review corpus, because its licence is unresolved —
> here is the synthetic fixture and the ingest recipe instead.

No other entry can say either one.

> **Corrected 2026-07-31.** The first version of this file scripted "here is the
> calibration that proves it". `artifact-red-team` flagged it: the run reports
> `calibrated: false, label_count: 0`, so that sentence claimed something we
> cannot show — the same defect this file attacks arsengspeyan for two sections
> above. The artifacts and `app.py` were always honest; only the script was not.
> If calibration is wanted for real, it needs `eval/dev_labels.json` first, per
> the `labeling-protocol` skill.
