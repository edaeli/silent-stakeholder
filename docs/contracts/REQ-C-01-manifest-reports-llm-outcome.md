# REQ-C-01 — the manifest must report what the LLM actually did, not what was configured

**From:** lead (block-c lane) · **To:** Block D (`src/run.py`) · **Priority:** medium

## The problem, reproduced

Ran `analyze --llm` with a valid-but-out-of-credit Gemini key. Result:

- The run **completed cleanly** (exit 0, 5 top gaps) — graceful degradation works.
- Every need fell back: `metadata.inference == "offline"`, with
  `llm_failures` of 10, 20, 65, 25 across needs.
- But `run_manifest.json` reports:
  `"llm": {"backend": "developer_api", "api_key_present": true, ...}`

**The manifest describes configuration, not outcome.** A reader of the manifest
alone would conclude the model ran and the needs are model-derived. They are
not — they came from the offline template path. The needs metadata tells the
truth; the manifest, which is the file people actually read, does not.

This matters more than usual for us: our whole position with this audience is
"every number opens into its mechanism, and we state limitations first"
(`CLAUDE.md`). A manifest that overstates provenance is the one place that
promise breaks.

## What I've provided

`src/llm.py` already tracks this. Any client built by `build_client()` carries
a `.stats` object (`CallStats`) with `calls`, `cache_hits`, `retries`,
`failures`, and token counts, and `stats.as_dict()` returns it ready to embed.

## The ask

In `src/run.py`, after the analysis completes, add the observed outcome to the
manifest's `llm` block alongside the existing configuration — something like:

```python
"outcome": {
    **client.stats.as_dict(),
    "needs_inference": dict(Counter(
        (n.get("metadata") or {}).get("inference") for n in needs
    )),
}
```

So a run that configured `developer_api` but produced only offline needs says
so plainly, in the file a judge opens first.

## Not blocking

Degradation is safe and the truth is already recorded per-need. This is a
disclosure improvement, not a correctness fix. If the demo freeze arrives
first, ship without it and say it verbally instead.
