# BLOCK A — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other three agents and the lead
find out what you did, because nobody sees your branch until a merge train.

## Now

The authenticated all-state ingestion mission is complete. The local,
redistribution-restricted handoff is a required pair:
`data/processed/wordpress-all-20260801` is the authenticated raw source, and
`data/processed/wordpress-all-reprocessed-20260801` is its current-code output.
The second directory preserves the source's `state_scope=all` and retrieval time;
the first is required to substantiate authentication and raw reconciliation.

The lead can now rerun the pipeline in `historical_archive_check` mode, but must
first apply the closed-issue policy in
`docs/contracts/REQ-E-07-closed-completed-is-not-coverage.md`.

## Done

- Added `scripts/audit_ingest.py`, a read-only, standard-library audit that
  reports exact non-sensitive review, roadmap, state, priority-tier,
  low-priority, explicit-priority, and dropped-PR counts.
- Tightened the audit after independent red-team review. It now fails on
  duplicate/noncanonical IDs, invalid source arithmetic, repository/state-scope
  disagreement, missing priority reasons, raw/normalized identity differences,
  state/title differences, and PR-drop count differences.
- Completed an authenticated `--github-state all` WordPress ingest using an
  existing GitHub CLI session. The token was process-local and was neither
  printed nor persisted.
- Fixed fixture provenance in `src/ingest.py`: a raw snapshot's original
  `retrieved_at`, API version, repository, and `open`/`all` state scope survive
  reprocessing; a separate `processed_at` records when normalization ran.
- Reprocessed the exhaustive raw snapshot offline with current code and verified
  that its 9,206 roadmap identities and state/title fields reconcile exactly to
  the source snapshot.
- Added `--compare-reprocessed` so one command audits the authenticated raw
  source, audits the reprocessed output, compares scope/retrieval provenance,
  and requires byte-identical `signals.json` and `roadmap.json` files.

## Blocked / need from others

- **Lead policy:** 8,027 closed issues carry GitHub's default
  `state_reason: completed`, while targeted audit examples show that this does
  not prove a fix shipped. Closed records must not create `COVERED` without
  stronger merged-change/release evidence; use them as searched-history
  disclosure until that evidence exists.
- **Restricted artifacts:** the raw and processed archive contains public issue
  bodies and the review evidence remains redistribution-restricted. Nothing
  under `data/processed/` is staged or publishable. Another machine must rerun
  the documented ingest rather than obtain these files through Git.
- **Lead test ownership:** `REQ-A-01` asks the lead to add fixture-provenance
  regression cases in `tests/test_ingest.py`, which Block A's branch hook does
  not permit this lane to edit. The full existing suite and direct real-snapshot
  assertions pass; the new boundary still needs a committed unit regression.

## Numbers others depend on

Authenticated all-state snapshot:

- source retrieved: `2026-07-31T22:31:09.442200+00:00`;
- offline reprocessed: `2026-07-31T22:36:58.970126+00:00`, with priority
  `as_of=2026-08-01T00:00:00+00:00`;
- reviews: 3,200 matching rows → 2,974 signals; 226 duplicates removed; zero
  other matching rows excluded;
- raw GitHub: 307 milestones + 23,025 issue-endpoint records, including 14,126
  pull requests;
- normalized roadmap: 9,206 = 8,899 issues + 307 milestones;
- state distribution: 8,432 closed + 774 open. By type: 8,130 closed issues,
  769 open issues, 302 closed milestones, and 5 open milestones;
- priority tiers: backlog 165, high 434, low 5,671, medium 564,
  unspecified 2,372;
- 6,338/9,206 low-priority; 1,660/9,206 explicitly prioritized; 0/9,206
  missing an auditable priority reason;
- closed issue reasons: `completed` 8,027, `not_planned` 101, `duplicate` 2.

The prior 774-item open-only roadmap is exactly the open subset of this archive;
the new history adds 8,432 closed issues/milestones.

Frozen local hashes:

- raw `github_raw.json`: `df8b0ece78c131b6cec17ffa84b2bea266ca08a3a002c027d80e930614e1915a`;
- reprocessed `signals.json`: `9bbc1301543a580c853aad04ef5f3ce772d4277f7f5d5a1034536ae896f6d9f6`;
- reprocessed `roadmap.json`: `e6e5a52e1a99f69e04804ffa8371f6e9c5b8b9fd8cf6e8936386fcc91e278299`;
- reprocessed `ingest_scope.json`: `1df3e3084f310e2a1a034f151af811519e0ffb942dea8e4d184172534350af45`.

Reproduce the local checks:

```powershell
python scripts/audit_ingest.py data/processed/wordpress-all-20260801 `
  --compare-reprocessed data/processed/wordpress-all-reprocessed-20260801
```

## 2026-08-01 continuation verification

- Synced `block-a` again after the lead merged Block D and Block E: the current
  `origin/main` is `37fb00e` and the resulting local merge tip is `c85f1f1`.
- Re-ran the whole repository offline after that merge: 194 tests passed and
  three UI artifact-selection cases remained explicitly expected failures;
  Ruff reported no findings and `compileall` completed successfully.
- Re-ran the authenticated all-state comparison: both artifact directories pass,
  all 9,206 roadmap records reconcile, and normalized `signals.json` / `roadmap.json`
  remain byte-identical.
- An independent in-lane audit found no defensible remaining Block A code change.
  `REQ-A-01` (fixture-provenance tests) and `REQ-E-07` (closed-history coverage
  policy) remain integration-lead work; ingestion already preserves every field
  needed by the lead policy.
- Refreshed all five public competitor repositories without modifying another
  lane's files. The complete immutable-SHA handoff for the `review/` owner is
  `docs/contracts/REQ-review-01-refresh-public-competitor-snapshot-20260801.md`.
- No UI file was edited.

## 2026-08-01 final backend/review pass

- Integrated the latest shared main state through `5900f45`, including Fable's
  UI-only commit, without authoring or modifying any UI file in this lane.
- Added `scripts/reviewer_packet.py` for REQ-E-06. It exports exactly four blind
  files through an atomic outside-repository or gitignored destination, records
  immutable hashes for `gaps.json`, `needs.json`, `roadmap.json`, and
  `run_manifest.json`, and refuses protected/pre-review paths, schema drift,
  forbidden evidence fields, cross-run artifacts, stale IDs or embedded text,
  incomplete human protocol, partial binding, alien labels, invalid `gap_id`,
  and non-adjudicated returns. A later unrelated Git commit is provenance-only:
  exact packet and run hashes remain the binding authority.
- The reviewer-packet success/refusal matrix passed on a synthetic two-gap run.
  It accepted a complete two-reviewer return after a simulated unrelated HEAD
  change and rejected partial labels, a false gap ID, an unadjudicated row,
  incomplete reviewer decisions, a changed artifact hash, and a duplicate
  packet identity field. It never modified the run or returned labels.
- The checked-in 30-pair worklist is stale against every locally retained
  candidate shipping run. Against `out/wordpress-e08`, all six worklist need IDs
  are absent while all roadmap IDs still exist; export exits 2 and leaves no
  destination. The integration lead must choose the shipping configuration and
  regenerate the worklist before asking humans to label it.
- Added implementation-ready, non-UI handoffs for the remaining owned changes:
  `REQ-A-02` (closed history cannot create coverage), `REQ-A-03` (complete demo
  scope plus two-commit fixture provenance), `REQ-A-04` (Block B extraction,
  intensifier, and token-budget fixes), and `REQ-A-05` (activate the tracked
  pre-commit gate). These documents do not modify another lane's source/tests.
- Fresh integrated verification passes: 196 tests passed with three expected
  UI xfails; Ruff and `compileall` pass; the authenticated all-state audit again
  reconciles 9,206 roadmap rows and confirms byte-identical normalized signals
  and roadmap artifacts.
- The read-only release gate remains **BLOCKED**. Demo ranking is deterministic
  across supplied and two fresh runs (`top_gaps.json` SHA-256
  `ff9ee796574f64edea6839a773a285ea8f28f1cde8f1728a6ff78ff0dd1cfda1`),
  calibration language/counts/hashes pass, exact IDs and 22 quotes pass, and the
  headless UI has no exception. Blocking items are: missing demo scope fields
  `signal_window` and `roadmap_snapshot`, stale supplied `code_version`, and the
  UI still not rendering the exact `R000001` roadmap quote.
- Process gate remains external: `.githooks/pre-commit` is tracked as `100644`
  and this clone has no `core.hooksPath`, so the integration lead must apply
  REQ-A-05 before claiming automatic ownership/protected-data enforcement.
- Safely resynced after the next shared-main pin (`origin/main ee9cb58`; local
  merge `f4bc0b8`). Main changed the worklist to schema 2.0, so the reviewer
  tool now validates both the exact v1 and v2 shapes. The independent v1/v2
  matrix passes export, complete return, partial-return refusal, and v2 agreed-
  coverage drift refusal; v2 emits a prominent warning that it does not collect
  the calibrator's `public_claim_defensible` target.
- Added `REQ-A-06` after reconciling the new worklist with the release pin. The
  file declares `out/wp-current` and sentence-transformers need IDs, while the
  canonical release is hashing/LLM-disabled at `714db83` or later. Its human
  instructions also still describe v1 fields. It must be regenerated from the
  exact pinned run and its intended agreement-versus-calibration schema must be
  made consistent before human work begins. The stale committed answer key was
  neither opened nor copied.
- Post-merge verification remains green: 196 passed, three expected UI xfails,
  Ruff and `compileall` clean, and the authenticated all-state comparison PASS.
