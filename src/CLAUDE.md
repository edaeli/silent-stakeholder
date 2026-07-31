# src/ — analysis core

Flat by design. One file per pipeline stage, each readable end to end. Prefer a
small explicit function over framework indirection — a judge must be able to
follow any number back to the line that produced it.

## Layering (do not violate)

```
config.py     settings + paths            (depends on nothing)
schema.py     contracts + ID rules        (depends on nothing)
io_utils.py   atomic JSON read/write
embedding.py  vectors, with offline fallback
llm.py        Gemini access               (credentials, retry, cache, offline stub)
   |
   +-- ingest.py -> needs.py -> gaps.py -> confidence.py -> verify.py -> rank.py
                                                                          |
                                                                       run.py
```

`schema.py` and `config.py` import from no other project module. Analysis stages
never import each other sideways — they communicate through JSON artifacts in
`out/`.

## The client-injection rule

Analysis modules **never** construct an LLM client and **never** read credentials.
They accept one and call:

```python
client.models.generate_content(model=..., contents=..., config={...})
```

`llm.py` owns backend selection, auth, retry, rate limiting, caching, accounting,
and the offline stub. Adapters (`GeminiNeedExtractor`, `GeminiGapAdjudicator`)
stay thin — that is what keeps the deterministic core testable without a network.

## Invariants enforced here

1. IDs are minted once in `ingest.py` and are immutable thereafter.
2. Every evidence-ID field in an LLM schema is `enum`-constrained **and**
   revalidated in code after the call.
3. `Signal.text` is never rewritten after ingestion — it is the ground truth for
   quote verification.
4. Confidence is feature-derived. A model's verbalized confidence is never
   reported, anywhere.
5. Every stage must run offline. No stage may hard-fail on missing credentials.
6. Thresholds and weights come from `config/pipeline.json`, never literals.

## Conventions

- `from __future__ import annotations` at the top of every module.
- Type hints on all public functions; `slots=True` on dataclasses.
- Docstrings explain **why**, not what — the what is readable from the code.
- Optional heavy dependencies (sentence-transformers, hdbscan, google-genai) are
  imported lazily inside the function that needs them, with a working fallback.
- ruff, line length 100.

## Before you change a stage

Read `PLAN.md`, `docs/ARCHITECTURE.md`, and that stage's tests. Load the skill
that governs it: `latent-need-method` (needs), `gap-verdict-calibration`
(gaps/confidence), `evidence-contract` (any prompt or schema), `gemini-vertex`
(any LLM code).
