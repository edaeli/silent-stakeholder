# REQ-D-01 — the `--llm` path truncates every extraction at 1,200 tokens

**Filed by:** block-d
**Date:** 2026-07-31
**Severity:** blocks the `--llm` path end to end on the real corpus
**Owners needed:** block-b (`src/needs.py`) — block-d can land a partial fix in
`src/run.py` alone, see "Fix" below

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

## Current state

- `out/wordpress-llm/` — **does not exist**; the run never wrote artifacts.
- `out/wordpress-offline/` — complete and valid: 2,974 signals → 5 top gaps,
  verdicts 3 IGNORED / 3 UNDER-PRIORITIZED, 0 MISUNDERSTOOD.
- The demo currently has no LLM-derived real-corpus result. Any claim that the
  latent needs were written by `gemini-3.5-flash` is, on the real corpus,
  **not yet true** — the offline path uses the hardcoded `_OFFLINE_DOMAINS`
  table (see also REQ-C-02).
