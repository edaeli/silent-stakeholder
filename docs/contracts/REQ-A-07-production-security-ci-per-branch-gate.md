# REQ-A-07 — production security CI and per-branch test gate

**Owner:** integration lead (CI, dependency lock, branch protection and all
unassigned test files) + each lane owner for that lane's implementation/tests

**Severity:** P0 before calling the repository production-ready

**Scope:** `.github/workflows/`, dependency locking, branch protection, the
offline test suite, security checks, and a machine-readable release receipt.
This request does not authorize UI changes.

## Current release blocker

At integration tip `5667325` (merged into Block A at `bfa17e2`), the only
workflow is `.github/workflows/pylint.yml`.
It runs on `push`, installs Pylint alone, and runs no pytest, Ruff, mypy,
compilation, dependency, secret, artifact, or adversarial security gate. It also
does not declare least-privilege workflow permissions, a timeout, or immutable
action revisions. A green Pylint score therefore does not establish that the
application imports, that its offline path works, or that a pull request is safe
to merge. The local hook tracked by REQ-A-05 is useful feedback but is not a
security boundary and cannot replace protected CI.

"100% secure" is not a measurable claim. The measurable replacement is: all
required checks pass on the exact release SHA, no P0/P1 finding is open or
silently waived, and every accepted exception has an owner and an expiry date.

## Required protected CI

The integration lead should replace the advisory push-only workflow with
required checks on every pull request and on pushes to the protected release
branch. Every job must declare `permissions: contents: read`, a bounded
`timeout-minutes`, explicit concurrency cancellation, and immutable commit-SHA
pins for third-party actions. Never use `pull_request_target` with contributor
code or expose repository secrets to forked pull requests.

Build one reproducible environment from a reviewed, hash-pinned lock for Python
3.11. Run compatibility tests on 3.11, 3.12, and 3.13, which are the versions in
`pyproject.toml`; the release receipt is produced on 3.11. CI installs the
project and its test dependencies before linting, then executes at least:

```powershell
$env:FIRECODE_OFFLINE = "true"
python -m pytest --strict-config --strict-markers
python -m pytest --cov=src --cov=report --cov-report=term-missing
python -m ruff check .
python -m ruff check --select S src scripts report.py
python -m mypy src report.py scripts
python -m pylint $(git ls-files '*.py')
python -m compileall -q src scripts report.py app.py
python -m pip check
```

The POSIX form of the Pylint file expansion may be used in Linux CI. Coverage is
a ratchet, not a vanity target: record the current passing baseline, never let
it decrease, and require 100% branch coverage for the security boundaries named
below (untrusted parsing, ID/quote validation, calibration admission, reviewer
packet return, and report escaping). A broad line-coverage percentage is not a
substitute for those boundary cases.

Add separate jobs for:

- dependency audit against the exact lock, blocking known high/critical
  vulnerabilities and unreviewed yanked packages; an exception needs advisory
  ID, compensating control, owner, and expiry;
- a redacted full-history secret scan plus a tracked-file scan. Logs report only
  path/rule/fingerprint, never the matched value;
- static security analysis (Ruff security rules plus Bandit or an equivalent)
  with every suppression narrow, documented, reviewed, and expiring;
- offline artifact/release verification on a freshly generated synthetic demo;
  no real `data/`, `out/`, label returns, credentials, or network are used;
- `release-evidence` followed by `artifact-red-team` on the exact candidate
  artifact. Either tool returning BLOCKED blocks the release.

Missing output, cancellation, timeout, skipped required job, XPASS, collection
error, dependency-audit failure, secret-scan failure, or an unavailable scanner
is a failure, not a warning. CI must not continue on error for a required gate.

## Per-lane test ownership and minimum matrix

The focused command is additional fast feedback; the full offline suite runs on
every branch and remains authoritative.

| Lane | Exact owner | Required focused tests and adversarial boundaries |
|---|---|---|
| Block A | Block A owns `src/ingest.py`, `config/apps.json`, and `scripts/`; integration lead owns/lands test files not assigned to A | `tests/test_ingest.py` plus dedicated reviewer-packet/audit tests. Cover malformed and duplicate-key JSON/CSV, encoding errors, duplicate IDs, pagination/rate limits/timeouts, PR filtering, untrusted text/size limits, atomic output, symlink/path traversal, protected answer-key/pre-review paths, packet outside-repo/gitignored enforcement, wrong hashes, alien/partial returns, and zero partial output after refusal. |
| Block B | Block B owns `src/needs.py`, `src/embedding.py`, and `tests/test_needs.py`; integration lead lands the other frozen embedding/needs test files | `tests/test_needs*.py` and `tests/test_embedding*.py`. Cover deterministic offline fallback, hostile/oversized text, empty and degenerate clusters, NaN/Inf rejection, fabricated IDs, model/cache failure, bounded memory/runtime, fixed-seed repeatability, and no network or credential lookup when offline. |
| Block D | Block D owns `src/verify.py`, `src/rank.py`, `src/run.py` and `tests/test_{verify,rank,run,app}*.py` | Those suites plus integration-lead-owned report tests. Cover unknown/duplicate IDs, absent or altered quotes, threshold boundaries, artifact/path traversal and symlinks, manifest/hash mismatch, stale output reuse, calibration receipt rejection, invalid CLI combinations, deterministic ranking, and safe failure without leaking paths/tokens. Existing app tests may run, but this request requires no UI edit. |
| Block E | Block E owns docs and permitted `eval/*.json` label data and writes no Python | Integration lead supplies schema/privacy validators. Validate every committed JSON against the declared version, reject raw review/out/data material and private label returns, reject active-tree answer keys/pre-reviews in blind packets, verify release-pin hashes/claims, and ensure instructions, generator, reviewer fields, and calibration purpose agree. |
| Main | Integration lead owns integration, `src/gaps.py`, `src/confidence.py`, config/schema/IO changes, `tests/test_{gaps,confidence}.py`, CI and unassigned tests | Full suite plus gap-boundary, calibration, schema/strict-JSON, atomic-write and report-export tests. Exercise both verdict sides at exact thresholds, cross-fitted metrics, class/minimum rules, stale calibration/stability removal, output hash declarations, file-size/depth limits, and all P0 handoff acceptance tests. |

No lane may weaken, deselect, mark xfail, or delete a failing test solely to make
its branch green. A behavior change and its test land together; changes to a
frozen or differently owned file are requested through a uniquely named
contract and merged by its owner.

## Production abuse and performance limits

Offline correctness is necessary but not sufficient. Add deterministic tests
for bounded input bytes, record counts, JSON nesting, model/output tokens,
request retries, connect/read timeouts, and total stage time. Exhaustion must
return a typed error and preserve the previous complete artifact; it must not
hang, allocate without a cap, retry forever, or publish a partial run. Network
tests use local fakes and assert HTTPS, the expected GitHub host/repository, and
least-privilege token handling. No test prints environment values.

Supabase is not required for this gate. Adding a remote database would add
authentication, RLS, migration, availability, egress, and secret-management
surfaces; it should happen only after measured scale/concurrency requires it and
then needs its own RLS-deny-by-default and tenant-isolation test suite.

## Release receipt and fail-closed acceptance

CI writes a machine-readable receipt containing the exact commit, dirty flag
(must be false), Python/tool/lock hashes, job names and results, test counts,
coverage, vulnerability database timestamp, artifact hashes, and the
release-evidence/red-team decisions. It contains no secrets, raw matched scan
text, local private paths, or real review spans.

Acceptance requires all of the following:

1. A pull request cannot merge unless every required job above passes on its
   current head SHA; dismissing/re-pushing invalidates stale approvals/results.
2. The full suite passes offline on 3.11–3.13, and the focused lane matrix passes
   on the branch that owns the change.
3. Dependency, secret, and static-security gates pass with no unexpired P0/P1;
   waivers are visible, scoped, owned, and expire automatically.
4. A clean synthetic run is regenerated and verified; reuse of a prior output
   directory cannot make stale files appear current.
5. CI and the release receipt fail closed on missing/skipped/timed-out tools,
   hash drift, a dirty tree, partial artifacts, or a BLOCKED audit.
6. Branch protection requires the gate; a local hook or a manually pasted test
   transcript cannot satisfy it.
