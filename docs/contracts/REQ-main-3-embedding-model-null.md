# REQ-main-3 — `embedding.model: null` silently disables the real embedder

**Raised by:** integration lead (on `main`)
**Severity:** was a hard blocker — every `--embedding sentence-transformers` run died
**Worked around in:** `src/embedding.py` (defensive); real fix is below
**Touches:** `config/pipeline.json` (block-c), `src/config.py` (frozen)

## The defect

`config/pipeline.json`:

```json
"embedding": { "backend": "hashing", "model": null }
```

`src/config.py:199-200`:

```python
embedding_model=env_str("FIRECODE_EMBED_MODEL")
    or embedding.get("model", "BAAI/bge-small-en-v1.5"),
```

`dict.get(key, default)` returns the **stored value** when the key exists — and the
stored value is `null`. The documented `BAAI/bge-small-en-v1.5` default therefore
never applies. `PipelineConfig.embedding_model` resolves to `None`,
`src/run.py:369` forwards it, and `SentenceTransformer(None)` builds an object
whose transformer body is `None` **without raising**.

The run then failed several stages later with:

```
AttributeError: 'NoneType' object has no attribute 'tokenize'
```

pointing at `encode()` rather than at the config. Cost: a full debugging cycle,
and it would have cost more five minutes before a demo.

## Requested fix (either is sufficient)

**Option A — `config/pipeline.json`** (block-c). Give the key a real value and let
`backend: "hashing"` continue to control what shipped runs use:

```json
"embedding": { "backend": "hashing", "model": "BAAI/bge-small-en-v1.5" }
```

**Option B — `src/config.py`** (frozen; lead applies). Coalesce nulls:

```python
embedding_model=env_str("FIRECODE_EMBED_MODEL")
    or embedding.get("model")
    or "BAAI/bge-small-en-v1.5",
```

Option B is more robust — it fixes every future null in that position, not just
this one.

## What is already in place

`src/embedding.py` now resolves a null/blank name to `DEFAULT_MODEL_NAME` and
validates after construction that the transformer body loaded, raising a message
that names the cause. That is a backstop, not the fix: config should not be
emitting a null the code has to repair. Covered by
`tests/test_embedding_resolution.py`.

## Related operational finding — please document

On macOS + conda, the run **segfaults (exit 139)** during encoding unless OpenMP
threading is constrained:

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false KMP_DUPLICATE_LIB_OK=TRUE \
  python -m src.run analyze --embedding sentence-transformers ...
```

Without these the process dies with no Python traceback — only a leaked-semaphore
warning — which is indistinguishable from a hang if nobody checks the exit code.
This belongs in the README run recipe and in `pipeline-ops`, because a teammate
demoing the real embedder on a Mac will hit it.
