#!/usr/bin/env bash
#
# skill_git_sync.sh — pull teammates' latest work into this clone, safely.
#
# Built to obey .claude/skills/parallel-git-protocol/SKILL.md:
#   §3  resync is `git fetch origin` + `git merge origin/main`
#   §4  never `git rebase` / `git clean` / `git reset --hard` / `git switch`
#   §5  on CONFLICT: `git merge --abort`, report the filename, do not resolve
#
# Deliberately absent: rebase (§4), and `git stash -u`. Untracked files stay put
# because ~60 MB of ingested review data lives untracked in data/ and is not
# recoverable from git.
#
# Exit codes: 0 synced (or already current) · 1 needs the lead · 2 bad state

set -euo pipefail

say()  { printf '%s\n' "$*"; }
fail() { printf 'ERROR: %s\n' "$*" >&2; exit 2; }

git rev-parse --git-dir >/dev/null 2>&1 || fail "not inside a git repository"
cd "$(git rev-parse --show-toplevel)"

# --- refuse to touch a half-finished operation -------------------------------
gitdir=$(git rev-parse --git-dir)
for marker in MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD rebase-merge rebase-apply; do
  if [ -e "$gitdir/$marker" ]; then
    fail "an operation is already in progress ($marker). Resolve or abort it first."
  fi
done

branch=$(git branch --show-current)
[ -n "$branch" ] || fail "detached HEAD — checkout your block branch first"

# --- resolve the integration branch (main, or master on older clones) --------
remote_head=$(git symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null || true)
if [ -n "$remote_head" ]; then
  base=${remote_head#origin/}
elif git show-ref -q --verify refs/remotes/origin/main; then
  base=main
elif git show-ref -q --verify refs/remotes/origin/master; then
  base=master
else
  fail "cannot find origin/main or origin/master"
fi

say "branch : $branch"
say "base   : origin/$base"

# --- stash, but only if there is genuinely something to stash ----------------
# `git stash push` is a no-op on a clean tree and does NOT move refs/stash.
# Comparing the ref before/after is what stops us popping a *stale* stash
# that some earlier run — or a teammate — left on the stack.
before=$(git rev-parse -q --verify refs/stash || echo none)
if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  say "stash  : saving local changes (tracked files only)"
  git stash push --message "skill_git_sync auto $(date -u +%Y-%m-%dT%H:%M:%SZ)" >/dev/null
fi
after=$(git rev-parse -q --verify refs/stash || echo none)
if [ "$before" != "$after" ]; then stashed=1; else stashed=0; say "stash  : nothing to stash"; fi

restore_stash() {
  [ "$stashed" -eq 1 ] || return 0
  say "stash  : reapplying your changes"
  if ! git stash pop; then
    say ""
    say "!! Your changes conflicted with the incoming code."
    say "!! They are SAFE — still on the stash stack as stash@{0}."
    say "!! Recover with:  git checkout --merge -- .   then re-run this script,"
    say "!! or hand the filename below to the integration lead (protocol §5)."
    git diff --name-only --diff-filter=U 2>/dev/null | sed 's/^/!!   /' || true
    exit 1
  fi
}

say "fetch  : origin"
git fetch --quiet origin

if git merge-base --is-ancestor "origin/$base" HEAD; then
  say "result : already up to date with origin/$base"
  restore_stash
  exit 0
fi

# --- integrate -----------------------------------------------------------
# On main the lead should only ever fast-forward; a diverged main means someone
# pushed to it, which is an escalation, not something to auto-merge.
# On a block branch a real merge commit is the protocol-sanctioned resync (§3).
if [ "$branch" = "$base" ]; then
  say "merge  : fast-forward only (integration branch)"
  if ! git merge --ff-only "origin/$base" >/dev/null 2>&1; then
    say ""
    say "!! Local '$base' has diverged from origin/$base."
    say "!! Not auto-merging — rewriting shared history is exactly what §4 forbids."
    say "!! Stop and report this to the integration lead."
    restore_stash
    exit 1
  fi
else
  say "merge  : origin/$base -> $branch"
  if ! git merge --no-edit "origin/$base" >/dev/null 2>&1; then
    conflicts=$(git diff --name-only --diff-filter=U 2>/dev/null || true)
    git merge --abort 2>/dev/null || true
    say ""
    say "!! CONFLICT — merge aborted, your branch is untouched (protocol §5)."
    say "!! Do NOT resolve this yourself. Report these files to the lead:"
    printf '%s\n' "$conflicts" | sed 's/^/!!   /'
    restore_stash
    exit 1
  fi
fi

say "result : synced to $(git rev-parse --short "origin/$base")"
restore_stash
say "done   : safe to edit and commit"
