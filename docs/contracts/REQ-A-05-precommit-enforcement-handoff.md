# REQ-A-05 — activate the tracked pre-commit gate

**Owner:** integration lead · **Requested by:** block-a · **Scope:** `.githooks/` and repository/clone Git configuration

## Evidence

Read-only checks on HEAD `5900f454b351b4294fe467f49be6dd5c12594055` returned:

```text
$ git ls-files -s -- .githooks/pre-commit
100644 653a64102bcb313ad9ca0d32f26502088a778c08 0 .githooks/pre-commit

$ git config --show-origin --get-all core.hooksPath
# no output; exit 1
```

Git therefore sees the tracked hook as non-executable (`100644`), and this clone
has no `core.hooksPath`. Git defaults to `.git/hooks`, so the tracked
`.githooks/pre-commit` is not discovered automatically. Its branch-based staged
path ownership gate does not run on ordinary commits. Any protected-data check
expected to run through the repository hook path is likewise bypassed. The
current hook itself is lane/ownership-only; enabling it must not be represented
as a complete protected-data guard unless that separate check is also present in
the configured hook chain.

## Integration-lead remediation

From the repository root, the integration lead should apply and commit the mode
change, then enable the hook in every developer clone and CI checkout:

```bash
git update-index --chmod=+x .githooks/pre-commit
git config --local core.hooksPath .githooks
```

The first command records mode `100755` in Git. The second is clone-local and is
not propagated by a commit, so repository setup/bootstrap and CI must run it
explicitly. The hook is Bash: POSIX runners and Git for Windows with Git Bash
can execute it; PowerShell-only or shell-restricted environments need an
equivalent wrapper or CI enforcement before the gate can be called universal.

Block-a did not run either command because it does not own `.githooks/` or Git
repository configuration.

## Verification

```bash
git ls-files -s -- .githooks/pre-commit
git config --show-origin --get-all core.hooksPath
git diff --cached --name-only --diff-filter=ACMR
test -x .githooks/pre-commit  # POSIX/Git Bash
```

In a disposable clone or worktree, verify that an out-of-lane staged file on a
`block-*` branch makes the hook exit nonzero and name the offender, while an
allowed lane file succeeds. Separately exercise the configured protected-data
guard with a harmless sentinel fixture; never use real restricted data.

## Acceptance criteria

- The index reports `.githooks/pre-commit` as `100755`.
- `core.hooksPath` resolves to `.githooks` in each supported clone and CI job.
- The ownership negative/positive checks behave as described on every supported
  platform, or an explicit equivalent CI gate covers unsupported shells.
- A harmless protected-data sentinel is rejected by the configured guard; if no
  such guard exists, that limitation remains explicit and release-blocking.
- No real protected data, answer keys, or secrets are staged during verification.
