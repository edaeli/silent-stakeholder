# REQ-main-2 — promote friction/merge thresholds into `config/pipeline.json`

**Raised by:** integration lead (working on `main`)
**Blocks:** nothing — `src/needs.py` ships working defaults today
**Touches:** `config/pipeline.json`, `src/config.py` — both outside this change's lane

## What is needed

The junk-needs fix added four tunables to `NeedConfig` in `src/needs.py`. Per
`src/CLAUDE.md` invariant 6 ("Thresholds and weights come from
`config/pipeline.json`, never literals") these belong in the pipeline config, but
that file and `src/config.py` were explicitly out of scope for this change, so
the defaults currently live on the dataclass.

| Key | Type | Default | Meaning |
|---|---|---|---|
| `needs.friction_filter` | bool | `true` | Drop praise-only signals before clustering |
| `needs.praise_rating_floor` | int | `4` | Ratings at/above this count as praise unless friction language is present |
| `needs.merge_similar_needs` | bool | `true` | Collapse redundant needs after extraction |
| `needs.merge_similarity` | float | `0.9` | Cosine at/above which two needs are the same job |

## Suggested shape

```json
"needs": {
  "friction_filter": true,
  "praise_rating_floor": 4,
  "merge_similar_needs": true,
  "merge_similarity": 0.9
}
```

Then in `src/run.py`, pass them through where `NeedConfig` is already built
(currently `src/run.py:388`). No signature changes are required — the fields have
defaults, so an un-migrated config keeps working.

## Why 0.9

From `.claude/skills/cluster-quality`: "no two need centroids above ~0.9 cosine"
is the stated definition of healthy. The value is not tuned on our corpus yet;
it should be re-checked against a real WordPress run before the demo, and the
distinct-titles-over-total-needs ratio recorded alongside it.

## Related finding — the more important one

`merge_similarity` cannot fix the duplicate-needs problem on its own. Offline,
`_offline_need_frame` labels every cluster from a fixed menu of eight domains,
so distinct clusters routinely receive **byte-identical** titles and merge at
cosine 1.0. No threshold separates them, because there is no distance between
them.

That is failure mode #2 in the `cluster-quality` skill (under-specified
labelling), and its cure is in the labeller: feed the title generator each
cluster's *distinguishing* terms (c-TF-IDF — high in this cluster, low
elsewhere) instead of its most frequent ones. `tests/test_needs_friction.py::`
`test_identical_offline_titles_do_collapse` pins the current behaviour so the
limitation is visible rather than silent.

Owner for that fix is **block-b** (`src/needs.py` labelling path).
