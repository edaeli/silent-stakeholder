# tests/ — the proof, not the ceremony

Tests here exist to make specific defense claims checkable. A test that does not
protect an invariant or a judge-facing number is not worth its maintenance cost.

## The rule that shapes everything

**Every test must pass with no network and no credentials.**

```powershell
$env:FIRECODE_OFFLINE="true"; python -m pytest
```

CI has no API key, and neither does a teammate's laptop five minutes before the
demo. The offline stub in `src/llm.py` synthesizes schema-valid responses —
including only allowed enum IDs — so the LLM path is exercised deterministically
rather than skipped.

## What must be covered

Priority order, highest first:

1. **The fabrication test.** Feed a prompt that *tempts* invention (ask about
   something the evidence does not support) and assert the pipeline rejects
   rather than invents. This is the single most important test in the repo — it
   is the executable form of the evidence contract.
2. **ID immutability.** IDs minted at ingest survive every stage unchanged.
3. **Quote verification.** A quote absent from source text is rejected; a present
   one is accepted at the configured threshold.
4. **Verdict tree boundaries.** Each branch fires at the right similarity, and
   the boundaries themselves are tested — not just the comfortable middle.
5. **Calibration honesty.** Below the label minimum, output is marked
   *uncalibrated*. Assert this; it is the invariant most likely to rot silently.
6. **Determinism.** Same input plus same seed produces the same artifacts.

## Conventions

- Fixtures are small, hand-written, and readable — not dumps of real data.
- Test the boundary, not the middle: a threshold test that only checks 0.9 and
  0.1 proves nothing about where the line actually is.
- Name tests after the behaviour they protect
  (`test_rejects_unknown_signal_id`), not after the function they call.
- No network, no sleeps, no ordering dependencies between tests.

## Before freezing demo artifacts

Green suite offline, then `python -m src.run demo`, then run `release-evidence`
followed by `artifact-red-team`. Passing tests prove the mechanism; the release
gate checks reproducibility and artifact/UI integrity, while the independent
red-team checks the judgment calls tests cannot. Use `evidence-auditor` only for
a deliberately narrow citation-only check.
