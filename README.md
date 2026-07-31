# The Silent Stakeholder

Find the three to five latent user needs that a product's public roadmap appears to ignore,
under-prioritize, or misunderstand—each with inspectable evidence IDs, checked quotes, an explicit
time scope, and a defensible ranking mechanism.

This repository is now a runnable implementation of `PLAN.md`, not only an architecture proposal.
It includes:

- deterministic review and GitHub ingestion with stable IDs;
- local embeddings, clustering, aspect sentiment, JTBD/Kano need inference, and offline fallbacks;
- a deterministic gap-verdict gate with optional Gemini adjudication;
- feature-derived confidence, cross-fitted Platt/isotonic calibration, ECE/Brier, and a reliability
  diagram;
- ID/quote verification and optional adversarial critique;
- a cached Streamlit explorer and judge challenge mode;
- a synthetic credential-free demo, tests, data/evaluation cards, threat model, and defense script.

## Important honesty contract

Three distinctions are enforced in code and UI:

1. Without independent human labels, confidence is an **uncalibrated ranking score**, not a
   probability.
2. Missing GitHub evidence means “not found in the inspected public scope,” not proof of a team's
   intent.
3. The supplied app reviews are historical. A current open-issue snapshot alone cannot prove that a
   2016–2017 need was ignored.

## Quickest start: no credentials

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[demo,dev]"
.\.venv\Scripts\python -m src.run demo
.\.venv\Scripts\python -m streamlit run app.py
```

The app will clearly display **DEMO DATA**. The fixtures are synthetic and test the complete evidence
navigation experience; they are not product findings.

Run the quality gate:

```powershell
.\scripts\verify.ps1
```

## Real WordPress run

The repository does not redistribute the review corpus—or processed artifacts containing verbatim
review text—because its published license is unknown.
Use the Hugging Face parquet file or the richer upstream CSV locally:

- [Hugging Face dataset card](https://huggingface.co/datasets/sealuzh/app_reviews)
- [upstream review CSV](https://raw.githubusercontent.com/sealuzh/user_quality/master/csv_files/reviews.csv)

The published parquet contains 288,065 reviews. Local profiling finds exactly 3,200 WordPress Android
rows and 2,974 deterministic signals after collapsing 226 exact text-and-rating duplicates.

Copy `.env.example` to `.env`, then add a GitHub token if you need all closed history. Add Google
credentials only if you want the LLM inference layer.

```powershell
# Open public roadmap scope; works without a token when GitHub's shared rate limit is available.
.\.venv\Scripts\python -m src.ingest `
  --app wordpress `
  --reviews-csv data/raw/app_reviews.parquet `
  --github-state open `
  --out-dir data/processed/wordpress-open `
  --as-of 2026-07-31T00:00:00Z

# Deterministic analytical baseline. Produces uncalibrated ordering, never a fake percentage.
.\.venv\Scripts\python -m src.run analyze `
  --input-dir data/processed/wordpress-open `
  --out-dir out `
  --embedding hashing `
  --mode exploratory_snapshot `
  --as-of 2026-07-31T00:00:00Z

.\.venv\Scripts\python -m streamlit run app.py
```

For the defensible full path:

```powershell
# GITHUB_TOKEN is required because all-state pagination is exhaustive.
.\.venv\Scripts\python -m src.ingest `
  --app wordpress `
  --reviews-csv data/raw/app_reviews.parquet `
  --github-state all `
  --out-dir data/processed/wordpress-all `
  --as-of 2026-07-31T00:00:00Z

.\.venv\Scripts\python -m src.run analyze `
  --input-dir data/processed/wordpress-all `
  --out-dir out `
  --embedding sentence-transformers `
  --llm `
  --labels eval/dev_labels.json `
  --mode historical_archive_check `
  --as-of 2026-07-31T00:00:00Z
```

The production command refuses to calibrate from `eval/dev_labels.example.json`. The default policy
requires at least 100 matched, adjudicated labels with both outcomes and uses cross-fitted Platt at
modest sample sizes. Isotonic is not selected below 1,000 examples.

## Configuration

| File/environment | Purpose |
|---|---|
| `config/apps.json` | package-to-GitHub join and primary/fallback products |
| `config/pipeline.json` | embeddings, clustering, verdict thresholds, confidence, verification |
| `GITHUB_TOKEN` | authenticated public repository reads; required for `--github-state all` |
| `GOOGLE_API_KEY` | Gemini Developer API path |
| `GOOGLE_GENAI_USE_VERTEXAI=true` + project/location | Vertex AI path |
| `FIRECODE_GEMINI_MODEL` | pinned experiment model; defaults to `gemini-3.5-flash` |
| `FIRECODE_OFFLINE=true` | prevent live model access |

Install the heavier NLP/LLM stack only when needed:

```powershell
.\.venv\Scripts\python -m pip install -e ".[all]"
```

## Artifacts

```text
signals.json
  └─> needs.json
roadmap.json ──┴─> gaps.json ─> verification.json ─> top_gaps.json
human labels ─────> calibration.png + run_manifest.json
```

Every canonical input and stage output remains readable JSON. `run_manifest.json` records scope,
counts, backend choices, calibration status, limitations, and input hashes.

## Repository map

```text
src/schema.py       strict data contracts and ID rules
src/ingest.py       reviews + GitHub pulls, scope metadata, PR filtering
src/needs.py        clustering, ABSA features, JTBD/Kano extraction
src/gaps.py         semantic match and deterministic verdict tree
src/confidence.py   features, cross-fitted calibration, ECE/Brier/plot
src/verify.py       ID and quote validation, optional skeptic
src/rank.py         calibrated production ranking
src/run.py          orchestration and explicit uncalibrated fallback ordering
app.py              read-only Streamlit explorer
```

Start with [architecture](docs/ARCHITECTURE.md), [evaluation protocol](docs/EVALUATION_PROTOCOL.md),
[data card](docs/DATA_CARD.md), [threat model](docs/THREAT_MODEL.md), and the
[live-defense playbook](docs/DEFENSE_PLAYBOOK.md). Before publishing, use the
[model card](docs/MODEL_CARD.md), [annotation guide](docs/ANNOTATION_GUIDE.md), and
[release checklist](docs/RELEASE_CHECKLIST.md).

## Known release blockers

- A GitHub token is needed to cache the exhaustive open+closed WordPress archive.
- Gemini/Vertex credentials are needed for second-order LLM inference and adversarial critique.
- Real double-reviewed labels are needed before the UI may claim calibrated probabilities.
- Recent user signals are needed for a present-day market claim; the bundled corpus validates the
  method on historical reviews.

None of these blockers prevents the deterministic tests or synthetic demo from running.
