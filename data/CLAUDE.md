# data/ — the licensing boundary

**Nothing under `data/` may ever be committed or published.** The review corpus
(`sealuzh/app_reviews`) has no confirmed redistribution license, and processed
artifacts (`signals.json`, evidence traces) contain verbatim review text. This
was committed once, and deliberately reverted at `a625923`. Do not reintroduce
it — the `.gitignore` rules here are load-bearing, not housekeeping.

## Layout

- `raw/` — the corpus as downloaded from the original source (parquet/CSV).
  ~40 MB. Each machine downloads its own copy under the original terms.
- `processed/<app>/` — ingest output: `signals.json`, `roadmap.json`,
  `github_raw.json`, `ingest_scope.json`. Regenerate with `python -m src.ingest`.
- `llm_cache/` — disk cache of Gemini responses keyed by
  `sha256(model, contents, config)`. Safe to delete; costs money to refill.

## Rules

1. IDs are minted from content hashes at ingestion — re-ingesting adds rows
   without renumbering, which is why hand labels survive a re-ingest.
2. `Signal.text` is immutable after ingestion; it is the ground truth for quote
   verification. Normalize copies, never the source.
3. **Never run `git clean -xfd`** — everything in this directory is untracked
   by design, irreplaceable without a rate-limited re-pull, and it would also
   delete the venv.
4. If a teammate cannot ingest, transfer `processed/` files directly
   (file-sharing, not git). Ask before publishing anything derived from them.
