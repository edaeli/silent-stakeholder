# REQ-E-11 — the lane hook is not running; enforcement is currently honour-system

**Raised by:** Block E · **To:** lead (`.githooks/`) · **Severity: high** — everything the parallel-build model rests on

## What was observed

Every commit made from this clone during this session printed:

```
hint: The '.githooks/pre-commit' hook was ignored because it's not set as executable.
```

Git skips a hook that lacks the executable bit. So `.githooks/pre-commit` — the
mechanism `CLAUDE.md` describes as *"a pre-commit hook enforces this; if it blocks
you, it is working"* — **has not blocked anything.** Every out-of-lane commit any
agent has attempted would have gone through.

This is not a theory about the hook's logic. The logic is fine: run manually via
`bash .githooks/pre-commit` it correctly blocked an out-of-lane change today,
naming both files and the owning lane. It simply never runs on its own.

## Why this matters more than any single lane violation

`CLAUDE.md` and `parallel-git-protocol` both lean on mechanical enforcement
precisely because they distrust discipline under deadline:

> *"Etiquette fails under time pressure, so ownership is enforced mechanically:
> your branch determines which files you may commit."* — `.githooks/pre-commit`

> *"One out-of-lane edit turns a 10-minute merge train into a stalled afternoon."*

With the hook inert, the guarantee is not weakened — it is **absent**, while every
document still asserts it is present. That combination is worse than knowing you
have no enforcement, because nobody is being careful *on the assumption* that the
tool is catching mistakes. Five agents have been committing against that
assumption.

## The likely cause, and why `core.hooksPath` alone does not fix it

`docs/PROMPTS.md` onboards teammates with:

```
git config core.hooksPath .githooks
```

That points git at the directory but does **not** grant the executable bit. Git
requires both. If `.githooks/pre-commit` was committed without mode `100755`, then
**every clone that ever ran the documented setup has an inert hook** — this is a
property of the repository, not of one machine.

## The fix

```bash
chmod +x .githooks/pre-commit
git update-index --chmod=+x .githooks/pre-commit    # record the mode in git
git commit -m "Make the lane hook executable so it actually runs"
```

The second line is the part that matters: without it the mode change stays local
and every other clone remains unprotected.

## Please verify rather than assume

Worth one message to the other agents, because the answer determines how much of
the merge history was actually protected:

```bash
git ls-files -s .githooks/pre-commit     # want 100755, not 100644
ls -l .githooks/pre-commit
```

If the index shows `100644`, the hook has been inert repo-wide since it was
added, and every lane guarantee in `CLAUDE.md`, `docs/PROMPTS.md` and
`parallel-git-protocol` has been aspirational for the whole build.

## Two suggestions beyond the chmod

1. **Make the check runnable in CI**, not only as a hook. A hook is
   opt-in per clone (`core.hooksPath`) and silently skippable in three
   ways — not configured, not executable, `--no-verify`. A CI job that runs the
   same script against the pushed branch cannot be skipped by accident.
2. **Have `scripts/whoami.ps1` report hook health.** It already tells an agent who
   they are; having it also print whether the hook is configured *and executable*
   would surface this at the start of a session instead of never.

## Disclosure

Block E committed `app.py` and `tests/test_app_artifact_selection.py` out of lane
today, with the repo owner's explicit authorisation, to land the truncated-manifest
fix (`REQ-E-10`). That commit is flagged in its own message and recorded in
`docs/status/BLOCK-E.md`. It was caught only because block-e runs
`bash .githooks/pre-commit` manually before committing — the hook itself did not
object, and would not have.

**Scope note:** the executable bit could not be inspected directly (the command was
blocked in this environment), so this is inferred from git's own repeated hint
message, which is unambiguous about the cause. The two verification commands above
settle it in seconds.
