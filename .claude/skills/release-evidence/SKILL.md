---
name: release-evidence
description: Run Firecode's read-only offline release gate before a demo or release, and rerun it after changes to top-gap results, calibration/confidence language, evidence handling, ranking, or the UI. Use with an explicit artifact directory to return a compact PASS or BLOCKED decision backed by commands and evidence.
---

# Release Evidence

Require an explicit artifact directory and resolve it to an absolute path. If it is missing,
ambiguous, outside the caller's intended scope, or lacks required artifacts, return `BLOCKED`.

Treat the repository and supplied artifacts as read-only. Never edit files, stage or commit changes,
or run `git add` (especially `git add -f`). Permit writes only to unique OS temporary directories
created for fresh demo runs. Keep the gate offline and credential-free.

## Run the gate

1. Record the repository root, commit, branch, Python version, absolute artifact path, and initial
   `git status --short`. Select `.venv/Scripts/python.exe` when present, otherwise `python`.
2. Inspect the staged path list. Return `BLOCKED` if anything under `data/raw/`,
   `data/processed/`, or `out/` is staged, except the corresponding `.gitkeep` files. Do not unstage
   or repair it.
3. Require readable JSON for `signals.json`, `roadmap.json`, `needs.json`, `gaps.json`,
   `verification.json`, `top_gaps.json`, and `run_manifest.json` in the supplied directory.
4. Set `FIRECODE_OFFLINE=true` and `PYTHONDONTWRITEBYTECODE=1`, then run fresh:
   - `<python> -m pytest -p no:cacheprovider`
   - `<python> -m ruff check --no-cache .`
   - `<python> -m src.run demo --out-dir <temp-a>`
   - `<python> -m src.run demo --out-dir <temp-b>`
   Record commands, exit codes, test count, and concise output. Do not use `scripts/verify.ps1` because
   it writes to repository `out/`.
5. Audit the supplied JSON with a read-only inline Python check:
   - **Scope:** For `demo_fixture`, require synthetic product, signal-window, and roadmap-snapshot
     scope. For analyzed runs, require `analysis_mode`, `analysis_as_of`, evidence-window bounds,
     public-planning-proxy language, the inspected GitHub state, and a claim that absence means no
     match in the inspected public scope—not knowledge of private intent. Reconcile manifest counts
     and input/config/contract hashes when those fields apply.
   - **Calibration language:** If uncalibrated, require explicit `uncalibrated` and
     `not a probability` language and reject non-null `calibrated_confidence`, percentage claims, or
     probability labels. If calibrated, require enough independent matched labels, cross-fitted
     evaluation, fold methods, ECE, Brier, and a reliability artifact before allowing probability
     language; reject isotonic below 1,000 labels.
   - **IDs and quotes:** Require unique IDs; every top gap's need, signal, and matched-roadmap IDs
     must exist in the supplied canonical artifacts. Each quote ID must be declared by that gap and
     each quote span must be an exact substring of the immutable source text. Require every released
     top gap's verification record to be valid.
   - **Ranking:** Require unique contiguous ranks, stored order equal to rank order, distinct top-gap
     IDs/needs, correct score arithmetic, and documented deterministic tie-breaking. Compare
     canonical JSON and rank tuples from the two fresh demo directories. For a supplied demo, also
     compare it with the fresh demo. For a non-demo release, run its documented exact offline
     reproduction command twice into temporary directories and compare canonical `top_gaps.json`;
     if the command, frozen inputs, seed, or hashes are unavailable, return `BLOCKED`.
6. Set `FIRECODE_OUTPUT_DIR` to the supplied directory and run `app.py` with Streamlit's headless
   `AppTest`. Require no exception and visible top gaps, evidence IDs/quotes, scope/provenance, and
   confidence status. Require an unmistakable `DEMO DATA` banner only for demo artifacts; require
   uncalibrated score/not-probability wording or calibrated metrics as appropriate. Source inspection
   or server startup alone does not prove UI visibility.
7. Re-run `git status --short` and report any delta. Repository changes caused by the gate make the
   result `BLOCKED`.

Continue independent checks after a failure when safe so the report is useful. Do not fix failures.

## Output

Return only a compact checklist:

```text
Release gate: PASS | BLOCKED
Artifacts: <absolute path>
- [PASS|BLOCKED] Offline tests — <command>; <evidence>
- [PASS|BLOCKED] Ruff — <command>; <evidence>
- [PASS|BLOCKED] Fresh demo + ranking reproducibility — <commands>; <hash/rank evidence>
- [PASS|BLOCKED] Manifest scope + calibration — <evidence>
- [PASS|BLOCKED] Exact IDs + quotes — <counts/evidence>
- [PASS|BLOCKED] UI visibility — <command>; <visible evidence>
- [PASS|BLOCKED] Protected/staged data + clean read-only run — <evidence>
Decision: <one-sentence release decision; list blocking items by name>
```

Return `PASS` only when every item passes.
