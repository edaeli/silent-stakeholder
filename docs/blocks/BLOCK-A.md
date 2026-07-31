# BLOCK A — Ingest, data, and provenance

**Branch:** `block-a` · **Repo:** https://github.com/GEV44/silent-stakeholder
**Working directory:** `C:\Users\Gevorg\Desktop\firecode` (already on `block-a`)

You own, and may write, **only** these:

- `src/ingest.py`
- `config/apps.json`
- `scripts/`
- `docs/status/BLOCK-A.md` (yours alone)

**Do not touch** `src/needs.py`, `src/gaps.py`, `src/confidence.py`,
`src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `config/pipeline.json`,
`eval/`, or any frozen file (`src/schema.py`, `src/config.py`, `src/llm.py`,
`src/io_utils.py`, `pyproject.toml`). Other agents own those and edits there will
be discarded at merge. Need a change? Write `docs/contracts/REQ-A-<n>-<slug>.md`.

---

## Mission

You own the foundation. Every downstream number traces to IDs you mint, and one
open question about your data weakens every verdict the system produces.

1. **Re-ingest with a `GITHUB_TOKEN` so `--github-state all` works.**
   The current pull was unauthenticated and **open-issues only**. That means we
   cannot rule out that a need was already addressed in a **closed** issue — which
   undercuts every `IGNORED` verdict we report. This is the single most valuable
   thing you can do. Unauthenticated is 60 req/hr; a token is 5,000.
2. **Report exact counts, never estimates.** Signals, roadmap items, PRs dropped,
   milestones, and how many items fall into each priority tier. If a count
   surprises you, investigate before reporting it — a wrong count here becomes a
   wrong claim on stage.
3. **Keep priority metadata rich.** `PriorityMetadata.reasons` must be non-empty
   for backlog / undated / stale items; that list *is* the UNDER-PRIORITIZED
   argument Block C makes on stage. Note only ~3.1% of open issues are
   milestone-assigned, so milestone-based signals alone are thin — make sure the
   other signals (age, activity, labels, `milestone=none`) are captured.

## Data licensing — a hard constraint

The review corpus has an **unresolved redistribution license**, and processed
artifacts contain **verbatim review text**. Therefore:

- **Never commit** `data/raw/`, `data/processed/`, or real-run `out/` artifacts.
- An earlier commit did this and was reverted at `a625923`. Do not reintroduce it.
- Teammates obtain data by **running ingestion themselves** from the original
  source, under the original terms — not by pulling it from our repo.

Your job includes making that path smooth: `python -m src.ingest` should get a
teammate from a clean clone to usable `signals.json` / `roadmap.json` with clear
instructions and good failure messages.

## Definition of done

- An authenticated `--github-state all` ingest has run, with counts reported in
  `docs/status/BLOCK-A.md`
- Closed issues are included, so `IGNORED` means "absent from open *and* closed
  public artifacts"
- A teammate can reproduce ingestion from a clean clone using documented commands
- `$env:FIRECODE_OFFLINE="true"; python -m pytest -q` green; `ruff` clean

## What you must be able to defend on stage

> "How is priority derived? Why these IDs? What is the data's provenance and
> vintage, and what does its license permit?"

## Git

```powershell
git add -A
git commit -m "A: <what changed>"
```

Do not push, do not merge, and **never run `git clean`** — it would delete 60 MB
of ingested data that is deliberately not in git.
