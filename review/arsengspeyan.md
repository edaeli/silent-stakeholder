# arsengspeyan/Silent-Stakeholder

**Threat: HIGH** — same brief, same dataset, strongest method of the three, fastest velocity.

- Target: PPSSPP (`org.ppsspp.ppsspp`, `hrydgard/ppsspp`), 9,771 reviews, 70 milestones
- Stack: Python, `sentence-transformers`, UMAP, HDBSCAN, Anthropic `claude-sonnet-4-6`
- 10 commits, 2 contributors, 1,596 LOC, **zero tests**
- Last commit 17:28 — actively shipping

## Approach

Six deterministic stages, LLM confined to narrow jobs: ingest → cluster → label →
match → score → emit `gaps.json`. Their `CLAUDE.md` reads almost like ours: same
three verdicts, same "confidence from a FORMULA, never the LLM's opinion", same
evidence-trace requirement. Same brief, near-certainly.

**Velocity is the story.** At 15:10 four of six stages were `TODO` stubs. By 17:28
they had stages 3–5, cluster merging, a viewer, a Makefile, and a real `gaps.json`.
576 → 1,596 LOC in ~2.5 hours.

## Techniques

### Clustering — genuinely strong, better than our fallback

`sentence-transformers` (384-dim) → UMAP to 10 dims → HDBSCAN with cosine distance.

```
UMAP_N_COMPONENTS = 10
UMAP_N_NEIGHBORS  = 15
UMAP_MIN_DIST     = 0.0   # tightest possible clusters, good HDBSCAN input
random_state      = 42
```

The reasoning is written into the code: HDBSCAN's density estimation collapses in
384 dimensions (curse of dimensionality), so UMAP preserves local neighbourhood
structure at a dimensionality where density is meaningful. Noise is kept as `-1`
rather than force-assigned.

**Take this.** It is exactly what our own `cluster-quality` skill prescribes, and
it is what `HashingEmbedder` cannot do — feature hashing matches surface tokens,
so "can't upload" and "media fails to attach" land far apart.

### Verdict assignment — rule-based, LLM only at the ambiguous branch

```
SIMILARITY_THRESHOLD = 0.35     # below this → IGNORED
STALE_DAYS           = 730      # ~2 years without update → stale
```

- Rule 1: no match above threshold → `IGNORED`
- Rule 2: matches exist but none active → `UNDER-PRIORITIZED`
- Rule 3: active issues exist → ambiguous, LLM decides `MISUNDERSTOOD` vs `addressed`
- LLM call fails → defaults to `UNDER-PRIORITIZED` with an explicit rationale string

Confining the model to the one genuinely ambiguous branch is the right instinct
and mirrors our design.

### Confidence — legible arithmetic

Three signals, tunable weights, and the formula is printed into the output:

```
(0.35 × volume) + (0.2 × tightness) + (0.45 × gap_clarity) = 0.8138
```

**Take this presentation.** A judge audits that in one glance. Our confidence is
more defensible but less immediately legible; we should print the arithmetic too.

### Caching

Per-cluster label cache at `data/label_cache/<cluster_id>.json`, skipped on
re-run, with a `--refresh` flag.

## What is good

- **Complete, running pipeline** producing 5 headline gaps and 19 total, with a
  verdict spread that includes a hard `MISUNDERSTOOD`.
- **Evidence carries both sides** — `review_ids` plus `matched_issue_numbers`
  (513 reviews / 13 issues on the top gap). *(I initially misread this as empty
  because I checked the key `issue_ids`; it is populated.)*
- **Deterministic seeding** (`random_state=42`) and a deliberate sort before ID
  assignment, so IDs are stable across dataset iteration order.
- **PRs correctly dropped** from the issues endpoint — same invariant as ours.
- Clear, well-commented code that explains *why*, not what. Strong engineer.

## What is bad

### 1. `MERGE_GROUPS` is hardcoded — the biggest weakness

`src/score.py:57` is a literal Python constant:

```python
MERGE_GROUPS = [
    {"theme": "Game acquisition guidance",  "clusters": ["c_18", "c_06"], "reason": "..."},
    {"theme": "Games run poorly ...",       "clusters": ["c_09","c_20","c_22"], "reason": "..."},
]
```

Their dedup is **editorial curation for one specific run**. Change the seed,
re-cluster, or point it at another app and those cluster IDs mean nothing. They
frame it as auditable — *"every merge is documented with a reason so the editorial
decision is auditable, not hidden"* — which is honest, but it is not a method.

**The question that breaks it:** "Re-run this on WordPress." Ours is algorithmic
(cosine similarity + union-find, order-independent).

### 2. They say "calibrated" and are not

`src/score.py:4` — *"Assigns each gap a **calibrated** confidence score from an
explicit formula."* A weighted formula is not calibration. There are no held-out
labels, no reliability curve, no ECE or Brier. This is the exact claim our own
contract forbids without labels behind it.

### 3. `gap_clarity` is circular

Derived directly from the verdict — `IGNORED 1.00 / UNDER-PRIORITIZED 0.80 /
MISUNDERSTOOD 0.60` — at weight **0.45**. So nearly half the "confidence this gap
is real" is a restatement of which verdict was assigned. Confidence and verdict
are not independent.

### 4. Cache key is the cluster ID, not the input hash

Their own `CLAUDE.md` says *"Cache every LLM call to disk (hash input → JSON)."*
The implementation keys on `<cluster_id>.json` instead. If cluster membership
changes while the ID is reused, they serve a **stale label for new content** and
`--refresh` is the only escape. A content hash would make this impossible.

### 5. Thresholds are unjustified

`SIMILARITY_THRESHOLD = 0.35` and `STALE_DAYS = 730` are asserted, not tuned.
0.35 cosine is a low bar for "the roadmap covers this need". No sensitivity
analysis, no boundary tests — and no tests at all to pin them.

### 6. Zero tests, no quote verification

Nothing verifies that the cited reviews actually support the stated need. Their
evidence proves a review *exists*, not that it *says what the need claims*.

## Attack lines

1. "Your merge groups are hardcoded cluster IDs. Re-run on a different app —
   what happens?"
2. "You call the score calibrated. Against what labels? Show the reliability curve."
3. "`gap_clarity` is 45% of your confidence and is derived from the verdict. Isn't
   your confidence mostly restating your verdict?"
4. "What test proves any of this still works after a change?"

## What to take

- **UMAP → HDBSCAN pipeline** with the dimensionality reasoning.
- **Printing the confidence arithmetic** into the artifact.
- **Rule-based verdict tree with the LLM only at the ambiguous branch** (we
  already do this — make sure we *say* it).
