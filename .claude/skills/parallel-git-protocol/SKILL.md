---
name: parallel-git-protocol
description: The working rules for four AI agents building this repo simultaneously — branch identity, file ownership, commit cadence, resync, and what to do when you hit a conflict. Load at the START of any session in this repo, before writing any file. Triggers: "which branch", "can I edit", "conflict", "merge", "push", "commit", "resync", "who owns", "parallel", "block-a", "block-b", "block-c", "block-d".
---

# Parallel build protocol

Four agents work this repo at once, on separate machines. There is no live
channel between sessions — **the repo is the only bus.** These rules are what
keep four parallel streams merge-clean.

## 1. Your branch is your identity

```powershell
git branch --show-current     # or: pwsh scripts/whoami.ps1
```

| Branch | You own (exclusive write) |
|---|---|
| `block-a` | `src/ingest.py`, `config/apps.json`, `scripts/` |
| `block-b` | `src/needs.py`, `src/embedding.py`, `tests/test_needs.py` |
| `block-d` | `src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `examples/demo/`, `tests/test_{verify,rank,run}.py` |
| `block-e` | `docs/`, `eval/*.json` label **data** only, `README.md`, `PLAN.md` — never a `.py` file |
| `main` | integration lead — also owns `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, `tests/test_{gaps,confidence}.py` |

(`block-c` has no teammate; its files belong to the lead on `main`.)

Always writable by anyone: `docs/status/BLOCK-<X>.md` (yours alone),
`docs/contracts/`, `docs/blocks/`.

**Frozen — nobody but the lead:** `src/schema.py`, `src/config.py`, `src/llm.py`,
`src/io_utils.py`, `pyproject.toml`.

Ownership is **file-disjoint on purpose**. Two agents never touch the same lines,
so merges are clean by construction rather than by luck. A pre-commit hook
enforces this; if it blocks you, it is working.

## 2. Need something outside your lane?

**Do not edit it.** Write `docs/contracts/REQ-<block>-<n>-<slug>.md` saying what
you need, the type/default, and why. Commit it — it reaches the lead at the next
merge train. Then **keep working**: carry the value in an existing
`dict[str, Any]` field or local state until the contract lands.

A uniquely-named new file can never conflict. That is the whole trick, and it is
why we do not use a shared `STATUS.md` that four agents append to — that would
conflict on every single merge.

`src/schema.py` uses `extra="forbid"`, so a producer emitting a field the schema
does not know about **crashes the consumer**. Schema changes must land first,
everywhere, before anyone emits the new field.

## 3. Daily commands — this is your entire git vocabulary

```powershell
# START (once per session)
git branch --show-current      # confirm you are on YOUR branch
git status                     # confirm clean

# DURING — every ~20 min, or after every green test
git add -A
git commit -m "<BLOCK>: what changed"

# WHEN THE LEAD ASKS
git push -u origin <your-branch>

# RESYNC (only when the lead announces a new main)
git add -A; git commit -m "wip before resync"
git fetch origin
git merge origin/main
```

Small frequent commits are the real conflict mitigation. The branch is just a
container for them.

## 4. Never run these

`git clean` · `git rebase` · `git switch` · `git checkout <branch>` ·
`git reset --hard` · `git push origin main` · `pip install` outside your own venv

> **`git clean -xfd` is repo-ending here.** It deletes ~60 MB of ingested data and
> your virtualenv. **None of it is in git** — the review corpus has an unresolved
> redistribution license, so data is deliberately untracked and must be
> re-ingested from source, which is rate-limited.

## 5. If you see the word CONFLICT

```powershell
git merge --abort
```

Then **stop and report the filename to the lead.** Do not resolve it yourself.

A conflict means the ownership rule was broken somewhere, and the lead needs to
see both sides in full. Never resolve with `-X ours` / `-X theirs` — that silently
discards someone's work, and you will not discover it until the demo.

## 6. Report status where it cannot collide

Update `docs/status/BLOCK-<X>.md` — yours alone — at every commit:
what you finished, what you are blocked on, what you need from whom, and any
number another block depends on. This is how the other three agents (and the
lead) find out what you did, because nobody sees your branch until a merge train.

## 7. Verify before you push

```powershell
$env:FIRECODE_OFFLINE="true"; python -m pytest -q     # must be green
python -m ruff check .
```

Tests must pass **offline** — CI has no credentials and neither will a teammate's
laptop five minutes before the demo.

## 8. Working directory sanity

Run this once per session if anything feels wrong:

```powershell
python -c "import src; print(src.__file__)"
```

It must print a path inside **your** clone. If it prints someone else's tree, you
are editing one copy and testing another — the failure mode where tests pass
locally and break after merge.

**And re-read any file immediately before editing it.** Never edit from a version
you read several tool calls ago; another agent may have changed it underneath you.
That exact mistake has already happened once on this repo.
