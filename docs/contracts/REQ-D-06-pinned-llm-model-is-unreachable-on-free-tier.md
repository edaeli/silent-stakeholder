# REQ-D-06 — the pinned LLM model cannot complete a run on this key

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (`src/config.py` is frozen; P0.1 re-pin is a lead decision)
**Severity:** decides whether an LLM run is possible at all before freeze

## Measured

Both models probed against the live key today:

| Model | Free-tier quota | Structured output | Usable for a run? |
|---|---|---|---|
| `gemini-3.5-flash` *(pinned)* | **20 per DAY** (`GenerateRequestsPerDayPerProjectPerModel`) | untested — quota exhausted before the smoke test ran | **No** |
| `gemini-3.5-flash-lite` | 15 per **minute** (`…PerMinute…`) | **passes** — 1.06 s, `response_schema` honoured, JSON parses | Yes |

The release packet has 5 needs. At `SC_SAMPLES=5` that is ~25 extraction calls
plus critic/adjudicator ≈ **30 calls**. A 20/day cap cannot reach 30, and unlike
a per-minute cap **no amount of waiting inside a run helps** — the retry backoff
in `src/llm.py` rides out per-minute limits and cannot ride out a daily one.

**Conclusion: the `PLAN.md` model pin is unreachable without billing.** This is a
fact about the key, not a bug.

## Correction to an earlier block-d claim

Block-d reported earlier today that "quota has reset, both models available."
That was wrong and is retracted. It rested on **one** successful probe per model;
`gemini-3.5-flash` had roughly a single request left, the probe consumed it, and
the next call returned 429. One success is not evidence of a reset — read the
`quotaId` and remaining budget, not the first 200.

## Decision needed from the lead

`config/pipeline.json` and `PLAN.md` pin `gemini-3.5-flash` because the
extraction-stability study relied on sampling controls that model honours. Three
options, all lead-owned:

1. **Ship offline** — the current P0.1 packet already does this, LLM `disabled`
   and disclosed. Nothing changes; this REQ is then just a recorded reason.
2. **Re-pin to `gemini-3.5-flash-lite`** for any LLM artifact, explicitly under
   P0.1 rule 4, and state in the deck that the stability study was run on a
   different model.
3. **Enable billing** — restores the pinned model and makes 1 and 2 moot.

Block-d's recommendation is **1** unless labels or a decision arrive that need an
LLM run; option 2 is defensible only if the model swap is disclosed wherever the
stability study is cited.

## Operational note

`FIRECODE_GEMINI_MODEL=gemini-3.5-flash-lite` in `.env` is the sanctioned
override — `CLAUDE.md` requires the model name to stay environment-configurable,
so no code change is needed to use it, and `src/config.py` stays frozen. The
`data/llm_cache/gemini-3.5-flash-lite/` cache already holds 72 responses, which
would absorb part of any re-run.
