# REQ-A-04 — Block B final non-UI patch handoff

**From:** Block A

**To:** Block B and integration lead

**Priority:** P0 correctness, then P1 hardening

**Status:** handoff only; no implementation is included here

Block A cannot edit `src/needs.py` or the `tests/test_needs*.py` ownership lane.
This document therefore records the implementation-ready patch and verification
contract for Block B and the integration lead. It does not authorize UI, schema,
configuration, review-artifact, data, or status-file changes.

## Baseline: fixed versus still open

Already fixed on the shared base:

- `is_unnameable_cluster` and `drop_unnameable_clusters=True` prevent the
  deterministic namer from emitting obvious residue such as `Reliable kadang`.
- The main `--llm` construction path passes
  `llm_cfg.max_output_tokens` explicitly to `GeminiNeedExtractor` in
  `src/run.py:496-498`.
- The embedding arithmetic and backend-selection contract is covered by
  `tests/test_embedding_contract.py`; this patch requires no
  `src/embedding.py` change.

Still open in `src/needs.py`:

1. `infer_needs` slices `eligible` by `max_needs` at lines 1180-1181 and only
   then applies the WordPress-specific offline-domain gate at lines 1188-1196.
   The same gate also runs before the optional extractor, so an off-domain
   cluster never reaches Gemini.
2. `analyze_sentiment` and `_cluster_aspects` exclude stopwords and polarity
   words but not `_INTENSIFIERS`; intensifiers can become signal and cluster
   aspects.
3. `GeminiNeedExtractor` and `GeminiNeedMerger` still default silently to 1,200
   output tokens even though the main extractor call is now configured safely.

## Required behavioral contract

The patch is complete only when all of these invariants hold:

1. A valid Gemini result is evaluated before the WordPress-specific offline
   naming gate and is never rejected merely because its evidence is off-domain.
2. The offline-domain gate applies only when deterministic fallback would be
   used: no extractor, or every extractor sample failed validation or execution.
3. An off-domain cluster with no valid Gemini result is dropped rather than
   receiving a WordPress-derived title, JTBD, or symptom.
4. `max_needs` caps accepted pre-merge needs. A rejected cluster does not consume
   a slot, and the loop stops before starting another extraction once the cap is
   full.
5. Every surviving need carries the final existing
   `metadata.unnameable_clusters_dropped` value for the clusters examined while
   filling the cap; earlier needs must not retain a stale intermediate count.
6. `drop_unnameable_clusters=False` continues to permit deterministic generic
   fallback.
7. Intensifiers continue to affect intensity but can never be selected as a
   signal aspect or cluster aspect.
8. Both Gemini need adapters require an explicit `max_output_tokens` keyword and
   forward that exact value to `generate_content`.
9. Existing IDs, ordering, evidence validation, scoring, merge behavior,
   metadata keys, and artifact schema remain unchanged except for the intentional
   cross-domain and cap behavior above.

## Exact minimal implementation plan

### P0 — Reorder extraction, rejection, and the cap

Owner: **Block B**, with lead review.

In `infer_needs` at `src/needs.py:1173-1300`:

1. Keep the eligibility filter and deterministic sort at lines 1173-1179.
2. Delete the `eligible[:settings.max_needs]` slice at lines 1180-1181.
3. Delete the pre-loop nameability filter at lines 1184-1196. Initialize only
   `needs` and `unnameable_clusters` before the loop.
4. At the top of the cluster loop, break when `settings.max_needs is not None`
   and `len(needs) >= settings.max_needs`. Because only appended needs increment
   the length, a rejected cluster cannot consume a slot.
5. After trimming the cluster, compute `analyses`, `aspects`, and `allowed_ids`
   once. Initialize `chosen` to `None`, `candidates` to an empty list, and a
   `model_derived` Boolean to `False`.
6. Run the existing extractor sampling and validation unchanged. If candidates
   exist, select consensus, set `model_derived=True`, and retain the existing
   self-consistency calculation. If none exist, retain `self_consistency=0.0`.
7. Only while `chosen is None`, apply
   `is_unnameable_cluster(cluster, aspects)` when the gate is enabled. Increment
   `unnameable_clusters` and continue when it rejects the cluster; otherwise call
   `_offline_extract` and use that deterministic fallback.
8. Validate `chosen` and build the need exactly as today. Set
   `metadata.inference` from `model_derived`, not from the presence of an
   extractor alone.
9. Immediately before `merge_redundant_needs`, overwrite the existing
   `metadata.unnameable_clusters_dropped` value on every accumulated need with
   the final counter. This preserves the guarantee pinned by
   `test_dropped_count_is_reported_on_every_need`.
10. Update the `infer_needs` docstring at lines 1141-1142: LLM failure falls back
    only when the deterministic namer can ground a frame; otherwise that cluster
    is dropped without failing the pipeline.

Do not add PPSSPP keywords to `_OFFLINE_DOMAINS`, add a new domain field, or add
new dropped-cluster schema. Those are separate policy and ownership decisions.

### P1 — Make token budgets explicit

Owner: **Block B** for `src/needs.py`; **lead** for integration review.

At `src/needs.py:231` and `src/needs.py:318`, remove `= 1200` so both signatures
require the existing keyword:

```python
*, max_output_tokens: int
```

Do not import `LLMConfig` into `needs.py` and do not duplicate its default. The
repository's main extractor call already supplies the configured value, so no
internal call-site behavior changes. The lead should reword the stale explanatory
comment at `src/run.py:493-495` when that owning lane is available; no functional
`run.py` change is required.

### P1 — Keep intensifiers out of aspects

Owner: **Block B**.

Add the same predicate to both token candidate filters at
`src/needs.py:455-462` and `src/needs.py:535-542`:

```python
and token not in _INTENSIFIERS
```

Do not change the intensity calculation at lines 428 and 448-453. A shared token
predicate may be extracted later, but is not required for this minimal patch.

## Ten required offline regression tests

Owner: **Block B**; lead verifies red/green behavior and the full suite.

Add exactly these coverage cases without network, credentials, or corpus files:

1. `test_off_domain_cluster_reaches_successful_extractor` — use a savestate/game
   cluster and a valid fake extractor; assert one extractor call, accepted fake
   text, and `metadata.inference == "gemini"`.
2. `test_failed_extractor_does_not_fabricate_off_domain_fallback` — make the fake
   extractor fail for an off-domain cluster; assert that cluster is absent while
   an independently nameable survivor remains and reports one dropped cluster.
3. `test_unnameable_cluster_does_not_consume_max_needs` — monkeypatch
   `cluster_signals` to return a larger junk cluster before a media cluster, use
   `max_needs=1`, and assert the media need fills the slot with drop count one.
4. `test_the_aspect_is_never_an_intensifier` — analyze
   `absolutely terrible really broken`; expect `product use`. Use current known
   polarity words rather than extending the sentiment lexicon.
5. `test_cluster_aspects_exclude_intensifiers` — use two signals containing only
   current polarity words and intensifiers; expect `['product use']` with the
   current API.
6. `test_intensifier_still_increases_intensity` — compare `broken editor` with
   `absolutely broken editor`; both aspects are `editor`, while the latter has
   greater intensity.
7. `test_extractor_requires_explicit_output_budget` — omitting the keyword raises
   `TypeError` naming `max_output_tokens`.
8. `test_merger_requires_explicit_output_budget` — the same fail-fast assertion
   for `GeminiNeedMerger`.
9. `test_extractor_forwards_explicit_output_budget` — a recording fake client's
   request config contains the exact supplied budget.
10. `test_merger_forwards_explicit_output_budget` — the equivalent recording
    assertion for `propose_groups`.

Place tests 1-3 and 5 in `tests/test_needs_naming.py`, tests 4 and 6 in
`tests/test_needs_sentiment.py`, and tests 7-10 in `tests/test_needs.py`. Retain
all existing tests, especially the final dropped-count and disabled-gate cases.

## Compatibility and expected changes

- No UI, schema, config key, metadata key, embedding, data, review, or artifact
  format changes.
- WordPress offline need wording and evidence remain stable. With `max_needs`
  set, later valid clusters may now fill slots previously consumed by rejected
  clusters, and the reported drop count may therefore increase.
- Successful cross-domain Gemini extraction is newly reachable by design.
- Failed cross-domain Gemini extraction no longer fabricates an offline
  WordPress frame. Nameable clusters retain the existing offline fallback.
- Requiring `max_output_tokens` is intentionally source-incompatible only for
  callers that omitted a safety-critical argument. The repository's active main
  extractor call is already compatible; direct and future merger callers must
  pass the keyword explicitly.

## Verification commands

Run the focused tests red before the implementation, then green after it. Finish
with the complete offline suite and diff hygiene:

```powershell
python -m pytest -q tests/test_needs.py tests/test_needs_naming.py tests/test_needs_sentiment.py tests/test_needs_clustering.py tests/test_needs_friction.py tests/test_embedding_contract.py
python -m pytest -q
rg -n "max_output_tokens: int = 1200|and token not in _INTENSIFIERS" src/needs.py
git diff --check
git diff --name-only -- src/needs.py src/run.py tests/test_needs.py tests/test_needs_naming.py tests/test_needs_sentiment.py
```

Expected static result after implementation: no `= 1200` match remains in
`src/needs.py`, and exactly two intensifier-exclusion matches appear. Review the
final diff to confirm no UI, schema, config, data, review, or status files were
touched.
