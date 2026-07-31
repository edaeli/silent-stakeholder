# Onboarding and all four missions

Everything a teammate needs. **Send each person only the bootstrap below** — the
full mission lives in the repo, so nobody ends up holding a stale copy of a
prompt, and fixing a prompt is an edit-and-push rather than re-messaging people.

---

## Bootstrap — send this to each teammate

Replace `<X>` with their block letter (`b`, `c`, or `d`).

```powershell
# 1. Accept the GitHub invite to GEV44/silent-stakeholder, then:
git clone https://github.com/GEV44/silent-stakeholder.git
cd silent-stakeholder

# 2. Local git setup (both matter)
git config core.autocrlf false          # or every doc churns
git config core.hooksPath .githooks     # enforces file ownership

# 3. Your branch = your identity
git switch -c block-<X> origin/main

# 4. Environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[all]"
$env:FIRECODE_OFFLINE="true"; python -m pytest -q     # expect all green

# 5. Get the data (see "Data access" below — it is NOT in the repo)

# 6. Open Claude Code in this folder and paste exactly:
#      Read CLAUDE.md, then docs/blocks/BLOCK-<X>.md, then
#      .claude/skills/parallel-git-protocol/SKILL.md. Then start your block.
```

Confirm identity any time with `pwsh scripts/whoami.ps1`.

---

## Data access — why it is not in the repo

The review corpus has an **unresolved redistribution license**, and processed
artifacts contain **verbatim review text**. Committing them was tried and
deliberately reverted at `a625923`. **Do not reintroduce them.**

Each machine obtains data from the original source under the original terms:

```powershell
# Reviews: download the sealuzh/app_reviews parquet from Hugging Face into data/raw/
#   https://huggingface.co/datasets/sealuzh/app_reviews
# Then ingest (needs a GitHub token for the roadmap side):
$env:GITHUB_TOKEN="<your token>"
python -m src.ingest --app wordpress --github-state all
```

If a teammate cannot ingest, the repo owner can transfer
`data/processed/wordpress-open/` **directly** (file transfer, not the repo) so
everyone analyses byte-identical inputs. Ask before publishing any of it.

Until data lands, every block has real work that needs none — see each brief.

---

## Ownership at a glance

| Branch | Owner | Owns (exclusive write) |
|---|---|---|
| `block-a` | Codex | `src/ingest.py`, `config/apps.json`, `scripts/` |
| `block-b` | Pro #1 | `src/needs.py`, `src/embedding.py`, `tests/test_needs.py` |
| `block-c` | Pro #2 | `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, `eval/`, `tests/test_{gaps,confidence}.py` |
| `block-d` | Pro #3 | `src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `tests/test_{verify,rank,run}.py` |
| `main` | Lead | frozen contracts, `docs/`, `.claude/`, merges |

**Frozen (lead only):** `src/schema.py`, `src/config.py`, `src/llm.py`,
`src/io_utils.py`, `pyproject.toml`.

---

## The four missions

Read your own in full; skim the others so you know who to ask.

- **[BLOCK A — Ingest, data, provenance](blocks/BLOCK-A.md)**
  Re-ingest authenticated with `--github-state all`. Right now the pull is
  open-issues-only, so we cannot rule out that a need was addressed in a *closed*
  issue — which weakens every `IGNORED` verdict we report.

- **[BLOCK B — Latent need quality](blocks/BLOCK-B.md)**
  34 needs currently collapse to ~4 distinct titles ("Lossless drafting and
  publishing" ×3). Make them distinct, phrase them as jobs, and prove each is
  *latent* rather than merely frequent. This is the "are you a summarizer?" block.

- **[BLOCK C — Verdicts and calibration](blocks/BLOCK-C.md)**
  `MISUNDERSTOOD` never fires (0 of 34). And confidence is `null` everywhere
  because there are no labels — so there is no reliability diagram, and "defend
  this confidence" is half the live score.

- **[BLOCK D — Verification, demo, defense](blocks/BLOCK-D.md)**
  The app can render synthetic fixtures with **no DEMO banner** — a real
  credibility risk. Plus the scope caption is blank on real runs, and the
  <30-second "gap you missed" re-run needs building.

---

## Cadence

Commit every ~20 minutes. The lead calls a **merge train every 60–90 minutes**:

1. Lead announces "CHECKPOINT — commit and push your branch, pause 10 minutes"
2. You: `git add -A && git commit -m "<BLOCK>: ..."` then `git push -u origin block-<X>`
3. Lead merges each branch into `main`, running tests as a gate after each
4. Lead announces "main @ `<sha>`"
5. You: `git fetch origin && git merge origin/main`

That resync is the **only** way you see anyone else's work. Between trains you
are working blind by design — so keep `docs/status/BLOCK-<X>.md` current, because
it is how the rest of the team knows what you did.

Anything urgent goes through the repo owner, verbally. Sessions cannot message
each other.

---

## Claim scope — binds everyone

Reviews are **2016–17**; the roadmap snapshot is **2026**; public GitHub issues
are a **planning proxy**, not the complete roadmap and not proof of internal
priority.

Phrase every finding as *"no matching artifact in the inspected public scope"* —
**never** *"the team ignored this."* Overclaiming here is the easiest way to lose
the rigor half of the score, and a judge from a product org will catch it.
