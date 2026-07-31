# Claude project contract

This repository implements **The Silent Stakeholder**: find the top evidence-backed latent user
needs that a real product roadmap ignores, under-prioritizes, or misunderstands.

## Data distribution boundary

The review dataset has no confirmed redistribution license. Never stage, commit, or publish
`data/raw/`, `data/processed/`, or real-run `out/` artifacts: processed signals and evidence traces
still contain verbatim review text. Share the synthetic `examples/demo/` fixture and the documented
ingest recipe instead.

## Locked product choices

- Primary product: WordPress for Android
- Android package: `org.wordpress.android`
- GitHub repository: `wordpress-mobile/WordPress-Android`
- Scale appendix: PPSSPP (`org.ppsspp.ppsspp`, `hrydgard/ppsspp`)
- LLM client: `google-genai`; model name must remain environment-configurable
- Embeddings run locally and are cached; a deterministic TF-IDF fallback must keep tests/demo usable

## Load-bearing invariants

1. Assign stable IDs at ingestion. Signals use `S000001`; roadmap items use `R000001`.
2. Generated evidence may cite only IDs present in the exact prompt/input batch.
3. Every quote must be checked against the immutable source text.
4. Pull requests returned by the GitHub issues endpoint are not roadmap issues and must be dropped.
5. Confidence is never a model's verbal percentage. It is feature-derived and, when labels permit,
   calibrated with held-out human judgments.
6. Never claim calibration from fewer labels than the configured method requires. Use cross-fitted
   Platt for modest sets; do not select isotonic below 1,000 labels. Mark demo-mode estimates clearly
   as uncalibrated evidence scores.
7. Keep every intermediate JSON artifact inspectable and reproducible.
8. No secrets, raw tokens, credentials, or private paths in source, fixtures, logs, or screenshots.

## File responsibilities

- `src/schema.py`: canonical contracts and ID rules
- `src/ingest.py`: reviews + GitHub ingestion only
- `src/needs.py`: clustering, ABSA features, JTBD/Kano inference
- `src/gaps.py`: roadmap similarity and deterministic verdict gate
- `src/confidence.py`: features, calibration, ECE/Brier, reliability plot
- `src/verify.py`: ID and quote validation plus optional critique
- `src/rank.py`: final scoring and top-k output
- `src/run.py`: orchestration only
- `app.py`: read-only explorer over cached outputs

## Working rules

- Read `PLAN.md`, `docs/ARCHITECTURE.md`, and the relevant tests before changing a stage.
- Keep optional network/model paths behind explicit flags; tests must run offline.
- Add or update tests with behavior changes.
- Prefer a small readable function over framework indirection.
- Do not rewrite another agent's unrelated changes.

## Standard checks

```powershell
python -m pytest
python -m ruff check .
python -m src.run demo
streamlit run app.py
```
