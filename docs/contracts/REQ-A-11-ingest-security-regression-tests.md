# REQ-A-11 — land Block A ingest security regressions in pytest

**Owner:** integration lead for `tests/test_ingest.py`; Block A for
`src/ingest.py`

**Severity:** P0 before merging the Block A hardening without tests

Block A cannot write the test file under the active lane contract. The current
implementation has passed an offline adversarial refusal matrix and the existing
16 ingest tests, but the behavior must become permanent CI coverage.

Add tests with local fakes only (no DNS or network) for all of these boundaries:

1. An absolute, scheme-relative, credential-bearing, or wrong-origin initial
   GitHub endpoint is rejected before `session.get`; the fake call list remains
   empty and no Authorization value appears in the exception.
2. HTTP redirects on the credential-bearing GitHub request are disabled and
   rejected. Pagination accepts only the exact HTTPS origin, including port,
   and rejects downgrade, userinfo and cross-origin links before a second call.
3. A GitHub page over the byte cap, invalid UTF-8/JSON, excessive item count,
   pagination loop, or excessive page count fails and closes every response.
4. Remote review URLs accept only approved HTTPS source hosts on port 443.
   Private/reserved DNS answers, a disallowed host, downgrade/cross-allowlist
   redirect, redirect loop, bad/missing Location, non-2xx response and oversized
   body all fail without logging query/path credentials.
5. A Requests session containing auth, cookies, proxies or any custom header
   such as `X-Auth-Token` is not reused. The created download session has
   `trust_env=False`, no auth/cookies/proxies/hooks, and cannot consume netrc or
   proxy credentials.
6. UNC, SMB and Windows device/pipe paths (`\\host\share`, `//host/share`,
   `\\.\`, `\\?\`) fail before filesystem access. Local input must be a regular
   file read from one bounded file descriptor.
7. Parquet metadata over the row or uncompressed-byte cap fails before batch
   materialization; a directory, malformed file and oversized compressed input
   fail cleanly. A valid fixture streams in bounded batches and retains the
   current deterministic IDs/counts.
8. Per-text, aggregate-text, file-byte and row caps fail at their exact
   boundaries. A million repeated duplicates stores only count plus the best
   deterministic representative, not a million candidate dictionaries.
9. `ingest_scope.json` records only `local-review-input` for local files or the
   approved HTTPS origin for remote files. Secret-looking path components,
   signed queries, userinfo, absolute private paths and customer filenames are
   absent from both output and error text.
10. Every refusal leaves the previous complete artifact byte-identical and
    creates no partial `signals.json`, `roadmap.json`, `ingest_scope.json` or raw
    snapshot.

Run these with `$env:FIRECODE_OFFLINE='true'`, then the full offline suite, Ruff,
Ruff security and the strict production gate. The merge is blocked if any test
needs live credentials, a public DNS lookup, or prints a secret canary.
