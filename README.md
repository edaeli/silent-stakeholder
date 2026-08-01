# The Silent Stakeholder

**Turn large-scale user feedback into traceable product-roadmap decisions.**

The Silent Stakeholder connects app reviews with a product's public GitHub roadmap, discovers
recurring user needs, verifies every cited evidence span, and ranks the clearest opportunities for
product teams.

**[Open the live evidence explorer](https://gev44.github.io/silent-stakeholder/)**
· **[Watch the 3-minute presentation](https://gev44.github.io/silent-stakeholder/presentation.html)**

## Verified WordPress run

| Result | Value |
|---|---:|
| Review rows processed | **3,200** |
| Exact text-and-rating duplicates collapsed | **226** |
| Unique user signals | **2,974** |
| Public roadmap records compared | **774** |
| Evidence spans re-matched to source | **843 / 843** |
| Ranked product opportunities | **5** |

The five findings resolve into **two new roadmap opportunities** and **three recognized needs ready
for priority**. Every finding links the user job, supporting evidence, closest roadmap record,
verdict mechanism, and ranking reason.

## How it works

```text
App reviews
    → clean and deduplicate
    → assign stable evidence IDs
    → infer recurring user jobs
    → compare every need with the public GitHub roadmap
    → verify cited IDs and exact evidence spans
    → rank actionable opportunities
    → publish an inspectable report
```

Core capabilities:

- deterministic review and GitHub ingestion;
- clustering, aspect sentiment, JTBD and Kano need framing;
- explainable roadmap matching and verdicts;
- exact ID and quote verification before ranking;
- reproducible JSON artifacts and run manifests;
- self-contained HTML report and interactive Streamlit explorer;
- local analytical fallbacks plus optional Gemini adjudication.

## Quick start

Python **3.11–3.13** is supported.

```powershell
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -e ".[demo,dev]"
./.venv/Scripts/python.exe -m src.run demo
./.venv/Scripts/python.exe -m streamlit run app.py
```

The credential-free demo regenerates a complete synthetic run and opens the interactive explorer.

To preview the published report and presentation locally:

```powershell
./.venv/Scripts/python.exe -m http.server 8080 --bind 127.0.0.1 --directory docs
```

Open:

- report: [http://127.0.0.1:8080/](http://127.0.0.1:8080/)
- presentation: [http://127.0.0.1:8080/presentation.html](http://127.0.0.1:8080/presentation.html)

## Generate a report

```powershell
./.venv/Scripts/python.exe report.py `
  --artifacts out/wordpress-open `
  --out report.html `
  --profile internal
```

`report.html` is a single portable file generated directly from the run artifacts. The public
profile preserves evidence IDs, counts, roadmap provenance, ranking details, and verification
results for safe sharing.

## Quality gate

```powershell
./scripts/verify.ps1
```

The gate runs the offline test suite, Ruff, compilation checks, deterministic demo regeneration,
artifact validation, and security-focused checks.

## Repository map

```text
src/                 ingestion, need discovery, matching, verification and ranking
config/              application and pipeline configuration
examples/demo/       credential-free synthetic run
tests/               unit, integration, determinism and security tests
docs/index.html      deployed evidence explorer
docs/presentation.html
report.py            self-contained report generator
app.py               interactive Streamlit explorer
```

## Technology

Python · pandas · scikit-learn · Pydantic · Streamlit · GitHub API · optional Google Gemini

Built by the **Firecode** team.
