# REQ-A-10 — bind stability to the run and keep it out of calibration claims

**Owner:** integration lead for `src/confidence.py` and its tests; Block D for
`src/run.py`, `report.py`, `app.py` and their tests; Block E for release wording

**Severity:** P0 for a stability claim; P1 for the optional analysis feature

This is a backend/evidence handoff. It does not authorize Block A to edit the UI.

## Evidence from the completed 40-run job

The external job completed on 2026-08-01 after approximately 11 minutes 52
seconds. It analyzed 2,974 signals and 9,206 all-state roadmap artifacts in
`historical_archive_check` mode with hashing embeddings and the LLM disabled.
Its manifest names code `7f16bc0`, signals SHA-256
`9bbc1301543a580c853aad04ef5f3ce772d4277f7f5d5a1034536ae896f6d9f6`, and
roadmap SHA-256
`e6e5a52e1a99f69e04804ffa8371f6e9c5b8b9fd8cf6e8936386fcc91e278299`.
Those inputs now match the P0.2 full-history pin, but the job's code predates
P0.2's required `bbf9eab` and the optional artifact is not manifest-bound. It
is therefore still not evidence for the exact current release candidate.

The five exact-title survival/Jaccard results were:

| Need | Survival | Mean Jaccard |
|---|---:|---:|
| Dependable account and self-hosted access | 1.000 | 0.2273 |
| Flexible mobile formatting and customization | 0.425 | 0.1377 |
| Lossless drafting and publishing | 1.000 | 0.3268 |
| Recoverable media uploads | 1.000 | 0.1655 |
| Unambiguous multi-site management | 0.950 | 0.0686 |

Two unshipped titles also appeared in subsamples. These numbers show that title
recurrence and evidence membership are different questions; they do not prove
correctness, calibration, or a probability. In particular, the 0.425 result is
a release-significant fragility warning, while all five Jaccard values show
substantial membership churn.

## Current integrity failures

1. `run_manifest.json` does not declare `stability.json`, its hash, method,
   iterations, matching basis, inference backend, or source code hash. A stale
   file left in a reused output directory can therefore be displayed as current.
2. The bootstrap matches clusters by the exact generated title. A semantically
   equivalent need with different wording counts as absent; this limitation is
   not encoded in the artifact contract.
3. The baseline `--llm` path passes the configured extractor, but stability
   resamples call `infer_needs` without that extractor. An LLM run can therefore
   present an offline-fallback stability study as if it measured the same
   instrument.
4. The standalone report reads any nearby `stability.json`. It also says to
   label about 30 pairs and then fit Platt, while the enforced policy minimum is
   100. That wording must not survive a release.
5. A run without `--stability` does not establish that a prior stability file is
   absent or invalid. Output publication is file-by-file rather than one atomic
   run-directory transaction.

## Required implementation and tests

- Build every run in a fresh temporary directory and atomically publish the
  complete directory. A non-stability run contains no prior stability state.
- Add a manifest artifact inventory with schema version, SHA-256 and byte count
  for every consumed/displayed file. Consumers read optional artifacts only
  when declared and hash-valid.
- Record the stability algorithm version, seed, fraction, iterations, corpus
  hash/count, exact matching basis, embedding backend/model, LLM observed mode,
  and inference-contract hash. Refuse mixed-instrument LLM stability until the
  identical extractor can be rerun under a documented deterministic/quota
  contract.
- Add a test that reuses an output path: stability-on followed by stability-off
  must expose no old values. Add missing/malformed/hash-drift/symlink tests and
  require fail-closed consumer behavior.
- Add a test proving what exact-title matching does when only wording changes.
  Either disclose it prominently or replace it with a predeclared, validated
  matching method and report sensitivity to that method.
- Change every 30-label calibration instruction to `>= configured minimum,
  never below 100`; stability must always be labelled `label-free`,
  `not correctness`, and `not a calibrated probability`.
- Include a performance benchmark for 2,974/774 and 2,974/9,206. Targets for the
  deterministic path are warm report/API p95 below 300 ms, cold below 1 second,
  pinned analysis p95 below 20 seconds, peak RSS below 512 MiB, zero network in
  offline mode, and deterministic artifact hashes. If the all-state path misses
  the analysis target, cache/version roadmap embeddings and stream large JSON;
  do not hide the miss by changing the measured corpus.

Supabase remains deferred for this immutable single-process dataset. The local
artifacts are roughly 17.6 MiB and avoid network/auth/RLS failure modes. Revisit
only for measured multi-user/incremental requirements or materially larger
corpora, with immutable run keys, deny-by-default RLS, tenant-isolation tests,
indexes, migrations, timeouts and local-cache parity.

## Release rule

The completed 40-run artifact is useful diagnostic evidence but is not current
release evidence and is not calibration. Until the manifest binding, stale-file
tests, same-instrument rule and current-release rerun pass, omit stability values
from public release claims or label them as an explicitly off-pin experiment.
