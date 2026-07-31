---
name: artifact-freshness
description: Cached artifacts outlive the code that produced them. How to tell whether a run in out/ still describes the checked-out pipeline, why "reproducible" can be vacuously true, and what to check before showing any number to a judge. Load before a demo, before quoting a figure in a doc or deck, or when two runs disagree. Triggers: "stale", "reproducible", "re-run", "hashes", "out/", "artifact", "before the demo", "is this current", "numbers changed".
---

# Artifact freshness

Every number in `out/` was produced by a specific commit and config. Neither is
attached to the number unless you check. Defending a figure the current pipeline
no longer produces is the most avoidable way to lose the rigor score.

## The check

`run_manifest.json` records two hashes under `reproducibility`:

- `pipeline_config_sha256` — `config/pipeline.json` at run time
- `inference_contract_sha256` — a combined hash of `src/needs.py`,
  `src/gaps.py`, `src/verify.py` (files listed in `inference_contract_files`)

`app.py:stale_artifact_reasons()` recomputes both against the checkout and shows
a blocking banner on mismatch. `tests/test_app_safety.py` pins that it fires in
both directions — a fresh artifact must pass, a drifted hash must be caught.

**A red staleness banner is not a UI bug. It means the numbers on screen are not
what this code produces. Re-run before presenting.**

The manifest also carries `code_version` (git SHA) and `llm_observed`, so an
artifact can always be traced back to the commit and the actual call outcome.

## "Reproducible" can be vacuously true

`src.run demo` once ran `shutil.copyfile` over `examples/demo/`. Two "runs" were
byte-identical because **neither ran anything**. Every reproducibility check
passed while stale code and config hashes survived underneath.

`demo` now runs `analyze()` over the committed synthetic inputs at a pinned
`--as-of`. `--copy-only` preserves the old behaviour and says in its help text
that reproducibility means nothing against a copy.

When you assert reproducibility, assert something a copy could not satisfy:
identical output **plus** manifest hashes matching the checkout **plus** derived
artifacts (`needs.json`, `verification.json`) existing at all.

## Numbers move, and the docs do not follow

Upstream changes silently invalidate written claims. Real examples from one day:

- A junk-cluster filter took the offline run from 6 needs to 5. The deck's
  "here's a gap you missed" answer named a need that no longer exists, and the
  verdict split changed from 3/3 to 2/3.
- Restoring `FIRECODE_SC_SAMPLES` from 1 to 3 removed a false-positive
  MISUNDERSTOOD, changing the headline count from 3 to 2.

**After any re-run, grep the docs for the numbers you just changed.** In this
repo that means `docs/SLIDES.md`, `docs/MISUNDERSTOOD_REVIEW.md`,
`docs/RELEASE_CHECKLIST.md`, and `docs/status/BLOCK-*.md`. A stale number in a
deck is indistinguishable from a fabricated one to someone checking your work.

## Before any demo

1. Re-run, or confirm no staleness banner on every artifact you might open —
   including the ones behind the sidebar selector.
2. Check `llm_observed.status`. `requested_but_no_calls` means the needs came
   from offline fallback frames, whatever the deck says.
3. Confirm the demo fixture still validates (`Gap.model_validate`) and that its
   cited IDs resolve — `tests/test_run.py` does both.
4. Re-read any doc that quotes a count, a score, or a verdict split.

## Never

- Never hand-edit an artifact to make it match a doc. Regenerate, or change the
  doc. A hand-edited fixture has already shipped here once claiming a verdict the
  code could not emit — see `examples/CLAUDE.md`.
- Never present a run whose staleness banner you dismissed.
- Never quote a number from an artifact you have not confirmed is current.
