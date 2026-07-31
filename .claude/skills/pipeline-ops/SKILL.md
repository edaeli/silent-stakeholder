---
name: pipeline-ops
description: How to run, re-run, cache, and debug the Silent Stakeholder pipeline stages end to end. Load when running the pipeline, regenerating artifacts, diagnosing a stage, preparing the demo, or when a run's output looks wrong/empty. Triggers: "run the pipeline", "regenerate", "src.run", "stage", "cache", "artifacts", "out/", "demo run", "doctor".
---

# Pipeline operations

## Stage graph

```
ingest   ->  signals.json + roadmap.json     (IDs minted here, once, immutably)
needs    ->  needs.json                      (clusters -> latent needs)
gaps     ->  gaps.json                       (verdict tree vs roadmap)
confidence-> gaps.json + calibration.png     (features -> calibrated probability)
verify   ->  gaps.json                       (ID guard, quote check, critique)
rank     ->  top_gaps.json                   (final top-k)
```

Every stage reads and writes plain JSON under `out/`. That is deliberate: a judge
can open any intermediate, and any stage can be re-run alone.

## Commands

The CLI has exactly two subcommands. `analyze` runs the whole analytical chain
(needs → gaps → confidence → verify → rank) from cached inputs in one pass.

```powershell
python -m src.run demo                  # offline synthetic run -> out/; always works
python -m src.run analyze               # full chain, deterministic, no LLM
python -m src.run analyze --llm         # same, with configured Gemini inference
python -m src.run analyze --help        # every flag

streamlit run app.py                    # the gap explorer
python -m pytest                        # must pass offline
python -m ruff check .
```

Flags worth knowing on `analyze`:

| Flag | Why it matters |
|---|---|
| `--llm` | Off by default. The deterministic path runs with no credentials; this opts into Gemini. |
| `--as-of ISO8601` | Pins "now" so recency and priority are reproducible. **Use it for demo artifacts** — otherwise scores drift daily and yesterday's slide stops matching today's run. |
| `--labels` / `--min-calibration-labels` | Calibration inputs; below the minimum, output is marked uncalibrated. |
| `--embedding` | `hashing` (offline, deterministic) vs `sentence-transformers` (better quality). |
| `--include-covered` | Keeps COVERED rows — useful when answering "here's a gap you missed". |
| `--top-k {3,4,5}` | The brief asks for 3–5. |

Ingestion is separate (`src/ingest.py`, owned by M1) and writes the
`signals.json` / `roadmap.json` that `analyze` consumes via `--input-dir`.

## Golden rules

1. **`demo` must always work with the network unplugged.** It is the safety net
   if conference wifi dies mid-presentation. Test it that way on purpose.
2. **Never regenerate `out/` during a live demo** unless you are deliberately
   doing the "gap you missed" re-run. Freeze and commit artifacts before
   presenting.
3. **The LLM cache is a feature.** `data/llm_cache/` is keyed by
   `sha256(model, contents, config)`. Re-runs are free and reproducible. Delete
   it only when you intend to pay for a fresh run; `FIRECODE_LLM_NO_CACHE=true`
   bypasses without deleting.
4. **IDs are minted once.** Re-running `ingest` with different data invalidates
   every downstream artifact. Re-run the whole chain, never a middle stage alone.

## Debugging an empty or wrong result

Work backwards down the stage graph — the failure is almost always upstream of
where you noticed it:

| Symptom | Look at |
|---|---|
| No gaps at all | `thresholds.low` too low → everything reads as COVERED. Check `s*` distribution. |
| Everything IGNORED | Roadmap ingest empty or PR-filtered too aggressively. Count `roadmap.json`. |
| Needs look like complaints | No lens fired; check `latent_score` and the ABSA aspects. See `latent-need-method`. |
| Confidence all identical | Calibrator fell back to uncalibrated, or features are degenerate. |
| Evidence missing | Quote verification rejected it — that is correct behaviour. Check `match_ratio`. |
| LLM stage silently trivial | You are on the offline stub, or you forgot `--llm`. Check the backend reported in `run_manifest.json`. |

## Offline mode

`FIRECODE_OFFLINE=true` forces the deterministic stub. It synthesizes
schema-valid responses — including **only allowed enum IDs**, so the evidence
contract holds offline too. Tests must pass in this mode; CI has no credentials.

## Before you present

```powershell
$env:FIRECODE_OFFLINE="true"; python -m pytest        # green with no network
python -m src.run analyze --as-of 2026-08-01T00:00:00Z  # pin time, freeze artifacts
git add -f out/ ; git commit -m "freeze demo artifacts"
```

`out/` is gitignored, so freezing needs `-f`. Pin `--as-of` or the numbers on
your slides will not match the numbers on stage.

Then rehearse the live re-run (see `defense-drill`) until it takes <30 seconds.
