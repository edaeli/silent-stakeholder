# REQ-A-01 — add fixture provenance regression tests

**Raised by:** Block A · **To:** integration lead (`tests/test_ingest.py`) ·
**Severity:** medium

## Why this is a contract request

Block A owns `src/ingest.py` but the branch hook does not permit Block A to edit
`tests/test_ingest.py`. The implementation now preserves provenance carried by
a combined `github_raw.json` fixture instead of replacing source retrieval time
with reprocessing time.

## Tests requested

Add offline tests covering these boundaries:

1. A combined fixture with `repository`, `retrieved_at`, `api_version`, and
   `state_scope: all` preserves those fields in `ingest_scope.json`.
2. The same run records a non-empty, separate `processed_at`.
3. A fixture whose repository differs from the requested repository fails before
   artifacts are written.
4. A legacy synthetic fixture without provenance metadata remains
   `state_scope: fixture-provided` and does not invent a retrieval timestamp.

## Current verification evidence

The 178,027,944-byte authenticated WordPress raw snapshot was reprocessed
offline after the change. Its output preserved
`retrieved_at=2026-07-31T22:31:09.442200+00:00`, recorded
`processed_at=2026-07-31T22:36:58.970126+00:00`, retained `state_scope=all`, and
produced a byte-identical 9,206-record `roadmap.json` with SHA-256
`e6e5a52e1a99f69e04804ffa8371f6e9c5b8b9fd8cf6e8936386fcc91e278299`.
