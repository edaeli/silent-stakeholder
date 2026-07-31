# Claude project contract

> ## CODEX RECONCILIATION — 2026-07-31
>
> Fetch `origin/main` before launching repair blocks. Commit `a625923` established
> the sanitized-data boundary and deterministic WordPress baseline; the current
> integration tip may be newer. That run yields five
> distinct framed needs and both `IGNORED` and `UNDER-PRIORITIZED` verdicts; the
> stale `out/wordpress-open` snapshot is not the current quality baseline.
> Forty-eight tests, Ruff, compilation, demo regeneration, UI QA, and a repeated
> 2,974-signal determinism check pass.
>
> Do **not** commit or publish `data/raw/`, `data/processed/`, or real-run `out/`
> artifacts. The dataset's redistribution license is unresolved and processed
> evidence still contains verbatim reviews. Commit `90658a6` was corrected at
> the tip; do not reintroduce those files.

> ## ⚠️ ACTIVE PARALLEL BUILD — READ BEFORE WRITING ANY FILE
>
> Five AI agents work this repo simultaneously, on separate machines. **Your branch
> is your identity.** Run `git branch --show-current`, then write only your files:
>
> | Branch | You own (exclusive write) |
> |---|---|
> | `block-a` | `src/ingest.py`, `config/apps.json`, `scripts/` |
> | `block-b` | `src/needs.py`, `src/embedding.py`, `tests/test_needs.py` |
> | `block-d` | `src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `examples/**`, `scripts/verify.ps1`, `tests/test_{verify,rank,run,app}*.py`, `docs/{DEMO_SCRIPT,DEFENSE_PLAYBOOK,SLIDES,MISUNDERSTOOD_REVIEW,COMPETITOR_REVIEW,RELEASE_CHECKLIST}.md` |
> | `block-e` | `docs/`, `eval/*.json` label **data**, `README.md`, `PLAN.md` — no `.py` at all |
> | `main` | **integration lead only** — also owns `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, `tests/test_{gaps,confidence}.py` (the MISUNDERSTOOD fix) |
>
> There is no teammate on `block-c`; that lane's files moved to the lead.
>
> Everything else belongs to someone else — **including `src/schema.py`,
> `src/config.py`, `src/llm.py`, `src/io_utils.py`, `pyproject.toml`**, which are
> frozen. Need a change there? Do not edit it. Write
> `docs/contracts/REQ-<block>-<n>-<slug>.md` and keep working around it.
>
> Everyone may always write `docs/status/BLOCK-<X>.md` (yours alone),
> `docs/contracts/`, and `docs/blocks/`.
>
> - Your mission: **`docs/blocks/BLOCK-<X>.md`**
> - The rules: **`.claude/skills/parallel-git-protocol/SKILL.md`**
> - What everyone else is doing: **`docs/PROMPTS.md`**
> - Who you are: `pwsh scripts/whoami.ps1`
>
> **Never run** `git clean` (deletes 60 MB of ungitted data), `git push` to main,
> `git rebase`, `git switch`, `git reset --hard`. If you see `CONFLICT`, run
> `git merge --abort` and report the filename to the lead — do not resolve it.

This repository implements **The Silent Stakeholder**: find the top evidence-backed latent user
needs that a real product roadmap ignores, under-prioritizes, or misunderstands.

## Who this is for — design every surface for them

**Engineering and product teams**: the people building software, who need to see
where what they shipped diverges from what users actually need. Not researchers,
not executives. That audience has three consequences everyone must design to:

1. **A gap is only useful if it implies work.** "Users can't reliably sign in"
   is an observation; a PM needs to know it maps to *these* signals, *this*
   open issue, and *this* priority decision. Every gap must land next to the
   roadmap artifact it concerns.
2. **They will challenge it in their own backlog's terms.** They know their
   issue tracker better than we do. Cite issue numbers, milestones, labels, and
   priority metadata — the objects already on their board — not our internal
   vocabulary. Our verdict names must map cleanly onto their triage decisions:
   IGNORED = not on the board, UNDER-PRIORITIZED = on the board and parked,
   MISUNDERSTOOD = on the board aimed at the wrong thing.
3. **They are the most skeptical possible reader.** This audience has seen
   dashboards assert priorities with no provenance. Every number must open into
   the mechanism that produced it, and every limitation we know about must be
   stated by us first. That is why the artifacts disclose unfitted thresholds,
   constant features, and uncalibrated confidence rather than hiding them.

A finding this audience cannot act on, argue with, or trace is not a finding.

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

### 🛑 REPOSITORY SYNC RULE
BEFORE making any modifications to the codebase, and BEFORE creating any git commits, you MUST execute `./skill_git_sync.sh` to ensure you have the latest code from the team. Never start writing code without pulling first.

It syncs with `git fetch` + `git merge` — never `git rebase`, which stays banned by
`.claude/skills/parallel-git-protocol/SKILL.md` §4. On a conflict it aborts, leaves your
branch untouched, and prints the filename to hand to the lead (§5). It never stashes
untracked files, so ungitted `data/` is safe. Exit 1 means stop and escalate.
