# REQ-D-01 — the `--llm` path truncates every extraction at 1,200 tokens

**Filed by:** block-d
**Date:** 2026-07-31
**Severity:** blocked the `--llm` path end to end on the real corpus
**Status:** **block-d half FIXED and VERIFIED** — block-b's half still open
**Owners needed:** block-b (`src/needs.py`)

## Verified outcome (2026-07-31, after the fix)

Passing the configured budget through in `src/run.py` resolves the truncation
completely. Measured on the real corpus (2,974 signals / 774 roadmap records):

| | before fix | after fix |
|---|---|---|
| cached responses | 16 | 56 |
| **truncated / unparseable** | **15 of 16** | **0 of 56** |
| run completes | no (stalled) | yes |
| needs extracted | — | 26 |
| MISUNDERSTOOD verdicts | 0 (offline table) | **3** |

The verdict change is the significant part: the offline `_OFFLINE_DOMAINS`
frames reuse symptom vocabulary between `symptom` and `jtbd`, which starves the
disjoint framing probes. Model-written JTBD text separates cleanly, so
MISUNDERSTOOD becomes reachable on the real corpus. This corroborates
`docs/status/BLOCK-C.md`'s finding that the zero was an input-quality problem,
not a threshold problem.

**Caveats on that run:** it used `gemini-3.5-flash-lite` (not the pinned
`gemini-3.5-flash`) and `FIRECODE_SC_SAMPLES=1` (not 5), because the free tier's
per-day quota on `gemini-3.5-flash` was exhausted. Self-consistency was
therefore off, so its confidence features are weaker than the method intends.
The verdicts need the same blind two-reviewer hand-check that the synthetic
MISUNDERSTOOD received before any of them is defended on a slide.

## Symptom

`analyze --llm` over the real WordPress corpus (2,974 signals / 774 roadmap
records) never completes. It produced **16 cached responses in 12 minutes, then
stalled with no further progress** and had to be killed.

**15 of 16 cached responses are unparseable JSON, truncated mid-token:**

```
"latent_need": "Users need a mobile application that matches the feature set
and editing capabilities of the web platform, enabling seamless site management on
```

```
"latent_need": "Users need a reliable, seamless transition between drafting on
their computers and editing on their mobile devices without fear of losing
content or dealing with outdated
```

Response text length across the 16: min 125, max 857, mean 227 characters.

Each truncated response fails schema validation, retries, and consumes free-tier
quota — which is why the run stalls rather than erroring cleanly.

## Root cause

The configured token budget never reaches the request.

- `src/config.py:283` reads `FIRECODE_MAX_OUTPUT_TOKENS`, default **8192**.
- `src/needs.py:230` and `:317` declare `max_output_tokens: int = 1200` as a
  **hardcoded keyword default**.
- `src/run.py:378-380` constructs the adapters **without passing the configured
  value**:

  ```python
  extractor  = GeminiNeedExtractor(client, llm_cfg.model)
  adjudicator = GeminiGapAdjudicator(client, llm_cfg.model)
  critic      = GeminiGapCritic(client, llm_cfg.model)
  ```

So `LLMConfig.max_output_tokens` is loaded, reported by `doctor`, and then
silently discarded. Every extraction runs at 1,200 tokens regardless of
configuration.

## Why 1,200 is not merely "a bit small"

The observed truncations land at ~200–850 characters, far short of what 1,200
tokens should permit. The likely explanation is that `gemini-3.5-flash` spends a
large share of that budget on internal reasoning tokens before emitting any JSON,
leaving only a few hundred tokens for the payload. If that is right, raising the
ceiling is necessary but the interaction with reasoning-token accounting should
be measured, not assumed.

**This should be verified against the provider's token accounting before the
number is re-tuned** — block-d did not confirm it, and the fix should not rest on
an unverified mechanism.

## Fix

Two parts, in different lanes.

1. **`src/run.py` (block-d, can land immediately).** Pass the configured budget
   through:

   ```python
   extractor = GeminiNeedExtractor(
       client, llm_cfg.model, max_output_tokens=llm_cfg.max_output_tokens
   )
   ```
   …and the same for the adjudicator and critic. This alone makes
   `FIRECODE_MAX_OUTPUT_TOKENS` load-bearing again.

2. **`src/needs.py` (block-b).** The `1200` default is the trap: any caller that
   forgets the keyword silently gets a truncating client. Either take the value
   from `LLMConfig` directly, or make the parameter required so the omission is a
   type error rather than a silent 15/16 failure rate.

## Also observed

`LLMConfig.load()` returns `None` for `rpm`, `retries`, and `timeout`, even
though `.env.example` documents `FIRECODE_LLM_RPM`, `FIRECODE_LLM_RETRIES`, and
`FIRECODE_LLM_TIMEOUT`. Not investigated; may be unrelated attribute naming, but
worth checking whether those env vars are wired at all.

## Note for whoever verified the `--llm` path

`47e1130` reports verifying `--llm` end to end. That verification did not catch a
15/16 truncation rate on the real corpus, so it likely exercised a narrower path
(smaller corpus, or the offline stub). Worth re-running against
`data/processed/wordpress-open` before the demo.

## Correction to the original diagnosis

The first re-run after the fix still stalled, and this document originally
implied the token bug was why. It was not. That stall was
`429 RESOURCE_EXHAUSTED` — the free tier allows **20 `generate_content` requests
per day** on `gemini-3.5-flash`, and the first run consumed all of them. The
truncation and the stall were two independent problems that happened to look
alike from the outside. Read the provider error before attributing a stall to a
code path.

## Current state

- `out/wordpress-llm/` — complete: 2,974 signals → 26 needs → 5 top gaps,
  candidate verdicts 20 IGNORED / 3 UNDER-PRIORITIZED / 3 MISUNDERSTOOD.
- `out/wordpress-offline/` — complete: same corpus, 6 needs, 3 IGNORED /
  3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD.
- Both are gitignored and stay out of the repository.
- The offline path still uses the hardcoded `_OFFLINE_DOMAINS` table, so any
  claim that a demo's latent needs were "written by Gemini" is true only of the
  `--llm` artifacts (see also REQ-C-02).
