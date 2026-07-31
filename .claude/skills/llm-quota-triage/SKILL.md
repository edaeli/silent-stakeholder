---
name: llm-quota-triage
description: Diagnose a Gemini run that stalls, crawls, or silently produces nothing — free-tier per-day vs per-minute quota, per-model buckets, and the stall signature that looks like a code bug but is not. Load when a --llm run hangs, when calls fail with 429, or before budgeting a full-corpus run. Complements gemini-vertex, which covers correct usage; this covers what to do when the quota fights back. Triggers: "429", "RESOURCE_EXHAUSTED", "quota", "stalled", "hangs", "no output", "rate limit", "free tier", "slow run".
---

# LLM quota triage

`gemini-vertex` tells you how to call Gemini correctly. This tells you what is
happening when a correct call produces nothing for ten minutes.

## Read the provider error before blaming your code

A stalled run and a truncated response look identical from outside: no
artifacts, a live process, a cache that stops growing. They have nothing to do
with each other.

**This has already cost this project an hour.** A run was diagnosed as a
`max_output_tokens` truncation bug — a real bug, filed as `REQ-D-01` — and then
the "fix verification" run stalled for the completely unrelated reason that the
daily quota was exhausted. The token bug was real; it was not why the second run
stalled.

Make **one direct call** and print the exception before theorising:

```python
from src.config import LLMConfig
from src.llm import build_client
c = LLMConfig.load(); cl = build_client(c, strict=True)
r = cl.models.generate_content(model=c.model, contents="Reply: OK",
                               config={"max_output_tokens": 2048})
```

The 429 body is specific and tells you everything: `quotaId`, `quotaValue`,
`retryDelay`.

## Two quota shapes, and only one is survivable

| `quotaId` contains | Meaning | Retries help? |
|---|---|---|
| `…PerMinutePerProjectPerModel` | N requests/minute | **Yes** — backoff rides it out |
| `…PerDayPerProjectPerModel` | N requests/**day** | **No.** Waiting cannot finish the run |

Measured on this project's free tier (2026-07-31, subject to change):

- `gemini-3.5-flash` → **20 per day**. A full-corpus run needs ~100+ calls, so
  this model **can never complete one on free tier**, no matter how long you wait.
- `gemini-3.5-flash-lite` → **15 per minute**. The retry backoff absorbs this and
  a full run completes.

If you see `PerDay`, stop retrying. Change model, or get billing enabled.

## Quota is per **model**, so a different model is a fresh bucket

`PerProjectPerModel` is literal. An exhausted model does not exhaust the account.
Probe cheaply before committing to a plan — `models.list` costs no
`generate_content` quota:

```python
for m in ["gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-2.0-flash"]:
    try: cl.models.generate_content(model=m, contents="Reply: OK",
                                    config={"max_output_tokens": 2048})
    except Exception as e: print(m, "429" in str(e))
```

Switching the model is legitimate and needs no code change
(`FIRECODE_GEMINI_MODEL`), but it **changes the instrument**. A lite model with
`FIRECODE_SC_SAMPLES=1` is not the pinned configuration. Say so in the manifest,
the deck, and out loud — see `gemini-vertex` on why the pin exists.

## The stall signature

A quota-blocked run looks like this, and none of it is a code fault:

- process alive, but **CPU time barely moves** (seconds of CPU over minutes of
  wall clock)
- `data/llm_cache/` stops growing
- no artifacts written
- the main thread is parked in `time_sleep` — full-jitter backoff, not deadlock

Confirm on macOS with `sample <pid> 3` (`py-spy` needs root and will refuse).
Look for `time_sleep` directly under the eval frames. If it is there, the process
is waiting on purpose — go read the 429.

## The cache is your quota budget

Responses are keyed by `sha256(model, contents, config)`. On a re-run after a
partial failure the cache does the heavy lifting: a real second pass here logged
**93 cache hits against 14 live calls**. That is the difference between a
re-run being possible on free tier and not.

- **Do not clear `data/llm_cache/` reflexively.** Clear it only when the cached
  responses are themselves wrong — e.g. truncated JSON from a genuine bug.
- Changing model or sampling config changes the key, so those re-runs pay full
  price. Budget for it.

## Verify what actually happened, not what was configured

`run_manifest.json` carries `llm_observed`, which is measured after the fact:

```json
{"status": "ok", "calls": 14, "cache_hits": 93, "retries": 0, "failures": 0}
```

`status` values: `not_requested`, `requested_but_no_calls`, `partial`, `ok`.

**`requested_but_no_calls` is the one that matters** — Gemini was configured,
nothing succeeded, and the need text in that artifact came from the offline
fallback frames. Without this field such a run reads as model-backed. Never
present an artifact as model-derived without checking it.
