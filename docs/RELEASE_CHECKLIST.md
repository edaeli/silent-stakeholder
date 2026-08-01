# Release checklist

Status as of 2026-07-31, verified on block-d at `92e3351`. An item is ticked only
when someone actually ran the check — a tick here is a claim a judge may test.

Legend: `[x]` verified · `[~]` partially true, caveat stated · `[ ]` not done.

## Automated

- [ ] `scripts/verify.ps1` passes. *(PowerShell; not runnable on the macOS
  checkout. `python -m pytest` + `ruff check .` were run instead: 124 tests green
  offline, lint clean.)*
- [ ] Real ingest records API version, retrieval time, scope, hashes, and dropped PR count.
  *(Not re-verified this pass; no ingest was run — the corpus was restored from
  git history rather than re-pulled.)*
- [x] Every top-gap ID and quote passes validation. *(`verification.json` reports
  every cited span `valid`; `tests/test_run.py` asserts fixture IDs resolve.)*
- [x] Streamlit opens cached artifacts with networking disabled. *(Run with
  `FIRECODE_OFFLINE=true`, bound to 127.0.0.1, HTTP 200, no errors in log.)*
- [x] Secret scan is clean. *(Pattern scan for API keys, PATs and private-key
  headers across the tree excluding `.venv/`, `.git/`, `data/`, `out/`: no hits.)*

## Research claim

- [x] Run mode is explicit. *(`run_manifest.json` carries `mode` and
  `scope.analysis_mode`; the demo stamps `demo_fixture`.)*
- [ ] Current mode uses recent evidence. *(Reviews are 2016–17; the shipping mode
  is `exploratory_snapshot` precisely because `current_opportunity` would be
  false. Correct as-is — this line should be reworded, not ticked.)*
- [ ] Historical archive mode uses all-state GitHub data. *(Ingest is open-only:
  774 open roadmap items. Blocks any "nothing was shipped/closed" claim.)*
- [x] Public states are used in the presentation; internal intent is not claimed.
  *(UI renders `public_planning_state`; `docs/SLIDES.md` §6 states the proxy
  limitation.)*
- [x] Dataset license/reuse decision is documented. *(`docs/DATA_CARD.md`:
  license unresolved, therefore not redistributed.)*
- [x] Raw reviews and processed artifacts containing verbatim reviews are not
  redistributed. *(`data/processed/**` and `out/**` are gitignored; only
  `data/CLAUDE.md` is tracked under those paths.)*
- [ ] "Shipped" claims have implementation/release proof. *(No shipped claim is
  made anywhere — this stays unticked until one is, deliberately.)*

## Models and scoring

- [~] Model, SDK, API, location, sampling count, seed, input/config hashes, and
  prompt/schema adapter source hash are pinned in the manifest. *(All present,
  plus new `llm_observed` measured counts and `code_version` git SHA. The
  prompt/schema adapter hash is covered indirectly via
  `inference_contract_sha256` over `needs.py`/`gaps.py`/`verify.py`.)*
- [x] Live structured-output smoke test passes. *(2026-07-31: live Gemini call
  returned valid structured JSON; 56 of 56 cached extraction responses parse.)*
- [ ] Need and roadmap-match evaluation sets are held out. *(No labels exist yet;
  `eval/labeling_worklist.json` is unlabelled.)*
- [~] Threshold sensitivity and cluster stability are reported. *(Retrieval-pool
  sensitivity and the need-text ablation are in `docs/SLIDES.md` §5. `τ_low`
  sensitivity is disclosed as unfitted but not tabulated; cluster stability is
  not reported.)*
- [x] Evidence score is not shown as a percentage. *(UI prints
  `Evidence score: 0.xxx (uncalibrated)`; no `%` on any score.)*
- [ ] Probability language is backed by cross-fitted/held-out calibration metrics
  and enough labels. *(Zero labels. The UI says "ranking scores, not probability
  claims" — correct, and this item must stay unticked.)*

## Demo

- [x] Synthetic demo is visibly marked. *(`mode: demo_fixture` read from the
  manifest drives an unmissable banner; provenance is never inferred from file
  presence.)*
- [~] Real exploratory output is visibly scoped and called uncalibrated.
  *(Manifest scope and uncalibrated wording are correct. The `--llm` WordPress
  run in `out/wordpress-llm/` has not been through a hand-check, so it is not
  demo-ready.)*
- [x] Top results are distinct. *(4 of 4 distinct latent needs in the demo
  artifact; the degenerate-duplicate failure does not reproduce.)*
- [x] Evidence, confidence, challenge, and provenance tabs work. *(All five tabs
  render; evidence is verification-gated and hides unverified spans. Each gap
  card opens its own score arithmetic, weakest assumption, counterevidence and
  verdict flip margin.)*
- [x] Stale artifacts are blocked. *(`stale_artifact_reasons()` recomputes the
  config and inference-contract hashes against the checkout and shows a blocking
  banner on mismatch. Fails **closed**: a source file that cannot be read is
  reported as unverifiable, not passed. Tested in three directions — fresh,
  drifted, unreadable.)*
- [x] No artifact content reaches raw HTML unescaped. *(One interpolation site
  remained; now `html.escape`d. An AST test fails on any unescaped
  interpolation into `unsafe_allow_html`, and was mutation-checked.)*
- [x] Findings are exportable as human-approved issue drafts. *(Verification-
  gated quotes, acceptance criteria, weakest assumption, provenance to the
  commit SHA. Files nothing; dedupes on cited-evidence identity, not title;
  excerpt-capped for the unresolved corpus licence.)*
- [x] Ranking decomposes on demand. *("Why this rank" tab shows
  `evidence × priority` per gap and names the deciding factor, including when
  the two disagree.)*
- [ ] The team rehearses `docs/DEFENSE_PLAYBOOK.md`. *(Not done this pass.)*

## Blocking before any demo freeze

1. Hand-check the 3 `--llm` MISUNDERSTOOD verdicts (blind, two reviewers) before
   any of them is shown or cited. Currently measured, not adjudicated.
2. ~~Re-run on the pinned `gemini-3.5-flash`~~ — **not achievable on this key.**
   Measured 2026-08-01: `gemini-3.5-flash` free tier is
   `GenerateRequestsPerDayPerProjectPerModel` = **20 requests per day**, so a
   full run (~30 calls for the 5-need packet at `SC_SAMPLES=5`) cannot complete
   regardless of waiting. `gemini-3.5-flash-lite` is a **per-minute** limit
   (15/min) that retry backoff rides out, and its structured-output path passes
   (1.06s, schema honoured). Set `FIRECODE_GEMINI_MODEL=gemini-3.5-flash-lite`
   to use it. Any LLM run is a **different instrument** from the `PLAN.md` pin
   and needs an explicit lead re-pin (P0.1 rule 4) — see `REQ-D-06`. Original
   note follows: re-run with `SC_SAMPLES=5` if quota allows;
   the current `--llm` artifact used `flash-lite` with self-consistency off.
3. Open audit items outside this lane: need-filter regression and evidence
   contamination (`src/needs.py`), `τ_low` fitting and backend pinning
   (lead-owned), stale `PLAN.md` / `LABELING_INSTRUCTIONS.md` (block-e).
