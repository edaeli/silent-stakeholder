---
name: gemini-vertex
description: How to call Gemini correctly in THIS repo — client injection, structured output, self-consistency, caching, quotas, offline mode. Load BEFORE writing or debugging any code that talks to Gemini/Vertex/google-genai, touches `src/llm.py`, or configures models and credentials. Triggers: "gemini", "vertex", "google-genai", "genai", "LLM call", "response_schema", "API key", "quota", "429".
---

# Gemini / Vertex in this repo

This project uses Google Gemini. **Never reach for the `claude-api` skill here** —
wrong provider.

## The one architectural rule: inject the client

Analysis modules never construct a client and never read credentials. They accept
one and call exactly:

```python
client.models.generate_content(model=..., contents=..., config={...})
```

`src/llm.py` owns everything else: backend choice, auth, retry, rate limiting,
caching, accounting, and the offline stub. Adapters like `GeminiNeedExtractor`
(`src/needs.py`) and `GeminiGapAdjudicator` (`src/gaps.py`) are thin by design —
keep them that way.

```python
from src.config import LLMConfig
from src.llm import build_client

cfg = LLMConfig.load()
client = build_client(cfg)          # never raises for missing credentials
```

## Three backends, chosen from the environment

| Backend | Selected when | Notes |
|---|---|---|
| `vertex` | `GOOGLE_GENAI_USE_VERTEXAI=true` + `GOOGLE_CLOUD_PROJECT` | ADC, or express mode if `GOOGLE_API_KEY` is set |
| `developer_api` | `GOOGLE_API_KEY` present | simplest path |
| `offline` | no credentials, or `FIRECODE_OFFLINE=true` | deterministic stub, zero network |

`build_client` **degrades instead of crashing**: a teammate with no key still
runs every stage. Check what you actually got with
`python -m src.run doctor` or `src.llm.describe_backend()`.

## Structured output

Use native JSON-schema constrained decoding, not prose instructions and not
hand-parsing:

```python
config={
    "temperature": 0.0,
    "response_mime_type": "application/json",
    "response_json_schema": schema,     # src/llm.py auto-falls back to
}                                       # "response_schema" on older SDKs
```

Gemini schema limits — design around them, do not fight them:

- No `$ref`, `oneOf`, `allOf`, recursion, or `Union` (only `Optional`).
- Keep schemas **flat**. Nested Pydantic models generate `$defs`/`$ref`.
- `enum` on a string property is enforced at decode time — this is the
  mechanism behind the evidence contract. Use it for every ID field.

## Confidence: sample, never ask

Verbalized confidence ("I'm 90% sure") is systematically overconfident and is
**banned** as a reported number. Use agreement across independent samples:

```python
from src.llm import self_consistency

result = self_consistency(
    call, samples=cfg.self_consistency_samples,   # 3–5; gains plateau above that
    signature=lambda r: r["verdict"], temperature=0.7,
)
result.agreement   # -> a confidence *feature*, not the final confidence
```

Do not use `candidate_count` — it is capped/unreliable across Gemini models.
N separate calls at temperature ≈0.7 is the portable approach, and it
parallelizes.

## Cost and quota discipline

- **One call per cluster, never per review.** This is the difference between
  ~40 calls and ~3,000.
- **Everything is disk-cached** by `sha256(model, contents, config)` under
  `data/llm_cache/`. Re-runs during demo prep are free and the live demo can
  replay from cache with the network unplugged.
- Free tier is ~5–15 RPM; paid Tier 1 is ~150–300 RPM. **Enable billing** or a
  full run serializes into something too slow to demo.
- Retries use full-jitter exponential backoff; concurrency is bounded by
  `FIRECODE_LLM_CONCURRENCY`.

## Model choice

Default `gemini-3.6-flash` (newest GA). `gemini-3.5-flash` is a valid, stable
fallback. **Do not build the demo path on a `-preview` Pro model** — weaker
quota and it can change under you mid-hackathon. Flash is the right tier for
short structured extraction; verify on ~20 examples before spending budget on Pro.

The model name is environment-configurable (`FIRECODE_GEMINI_MODEL`) so a
retired alias never requires a code change.

## Never

- Never hardcode a key, project ID, or model name in source.
- Never print a key, even redacted, into logs, fixtures, or screenshots.
- Never let a missing credential crash a stage — fall back to offline.
