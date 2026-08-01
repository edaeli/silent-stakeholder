# REQ-A-12 — regenerate and re-audit the demo after P0.2

**Owner:** Block D / integration lead for `examples/demo/**`, `src/run.py`,
ranking/verification and UI tests

**Severity:** P0 before demo or release

**Observed at:** integration tip `ddd31f6`, merged into Block A at `1c69b9d`

**Still reproduced at:** integration tip `3bf057c`, merged at `639ddc3`

**Still reproduced after Block D's fixture refresh:** integration tip `5667325`,
merged at `bfa17e2`

Block A did not edit UI or demo artifacts. After the P0.2 merge, the offline full
suite has one failure:

```text
tests/test_app_safety.py::test_stale_artifact_is_detected_in_both_directions
pipeline code (`needs`/`gaps`/`verify`) changed since this run
```

The independent read-only artifact red-team also returned `NO-GO` for
`examples/demo`:

- manifest code/contract and packaged input hashes do not reconcile, while
  scoring/ranking files are outside the declared inference contract;
- rank-1 `G46ba0d497835` cites `S000015` and `S000017`, whose text concerns
  multi-site selection rather than drafting/publishing, so its support and
  ranking are not defensible even though verification says `DEFENSIBLE`;
- five of 26 signals support no emitted need, and plausible comment-notification
  evidence (`S000021`, `S000024`) is omitted without a dropped-cluster count.

## Required repair

1. Fix the semantic support/need assignment and strongest plausible omitted
   candidate in the owning inference/ranking files with focused regression
   tests. A quote being an exact substring is necessary but not sufficient:
   its meaning must support the claimed latent need.
2. Expand the inference contract to every file that can change candidate gaps,
   scores, verdicts or order. Declare and verify all input/config/code hashes.
3. From a clean final commit, regenerate `examples/demo` through the real
   offline pipeline into a fresh temporary directory, validate it, then replace
   the fixture atomically. Never hand-edit hashes or copy stale files.
4. Re-run full pytest, Ruff, exact ID/quote/semantic checks, two fresh demo runs,
   AppTest visibility, `release-evidence`, and one new independent
   `artifact-red-team` pass. Require all to PASS/GO on the same commit.
5. Expose the dropped/unclustered signal count and why the top-k contains fewer
   than five candidates; do not silently call four candidates a top five.

Until those steps pass, the synthetic demo is stale and cannot be the production
release artifact, even though the real P0.2 all-history packet has separate
documented hashes.
