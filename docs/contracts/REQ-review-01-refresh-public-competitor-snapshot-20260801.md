# REQ-review-01 — refresh competitor reviews from the 2026-08-01 public snapshot

**Raised by:** Block A continuation audit · **To:** owner of `review/` / integration lead ·
**Severity:** high for pre-demo competitive claims

## Why this handoff exists

`review/README.md` is pinned to 2026-07-31 ~22:45 +04. A public-GitHub recheck at
approximately 2026-08-01 08:30 +04 found material changes in four of the five watched
repositories. Block A cannot edit `review/` without violating the lane contract, so this file
preserves the exact facts and primary links for the review owner.

## Exact default-branch state

| Repo | Latest commit | Time (+04) | Current history | Delta from recorded snapshot |
|---|---|---:|---:|---:|
| `animikaeliann/Silent-stakeholder-Fire` | [`eef83d1`](https://github.com/animikaeliann/Silent-stakeholder-Fire/commit/eef83d1c7f14a346b83e3eb2c1f17de5a70949e3) | 2026-08-01 01:37:49 | 26 commits | +15 from [`28767d4`](https://github.com/animikaeliann/Silent-stakeholder-Fire/commit/28767d4f2053e98710dfe3b05a32a77e86c9a17e) |
| `arsengspeyan/Silent-Stakeholder` | [`a4df900`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/a4df9008255ef2c1067cd963c423d033a1d9cda7) | 2026-08-01 02:15:43 | 23 commits | +7 from [`b856625`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/b8566256843d595992c17c9b4547ed28cd6914a5) |
| `lilitkarapetyanofficial/silent-stakeholder-hackathon` | [`6995d9b`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/6995d9bed4d02996594bc6c6fe12f5d59dbb3fe7) | 2026-08-01 00:07:39 | 20 commits | +6 from [`022afbf`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/022afbf9a5e84e6b070ec56db842bc135f8c92e7) |
| `nshany/silent-stakeholder` | [`da9241d`](https://github.com/nshany/silent-stakeholder/commit/da9241d2e9ecbb7c9818c8f3484d8fb9f8e32868) | 2026-07-31 12:41:09 | 8 commits | no change |
| `Srbuhi01/horizonai-silent-stakeholder` | [`b464ff5`](https://github.com/Srbuhi01/horizonai-silent-stakeholder/commit/b464ff53ad352c61a66cc43899b3941182912c79) | 2026-08-01 02:42:35 | 2 commits in replacement history | history replaced; do not report this as -1 commit |

Srbuhi's old three-commit tip was [`4df75b0`](https://github.com/Srbuhi01/horizonai-silent-stakeholder/commit/4df75b09311a2077469977ea4ae682c86de9104b).
The new history begins at parentless [`6d13092`](https://github.com/Srbuhi01/horizonai-silent-stakeholder/commit/6d130926341b59014e36631e8e9fc2c62adf4e49), so this is a force-push/history replacement, not a development regression.

## Material corrections for the per-repo files

### Animika — threat remains HIGH

- [The 15-commit delta](https://github.com/animikaeliann/Silent-stakeholder-Fire/compare/28767d4f2053e98710dfe3b05a32a77e86c9a17e...eef83d1c7f14a346b83e3eb2c1f17de5a70949e3)
  adds semantic-clustering validation, a 21-point rubric sensitivity analysis, team routing,
  notification drafting/safe sending, API endpoints, architecture documentation, and a redesign.
- The current artifact ships four gaps, all `UNDER-PRIORITIZED`, and adds CAPTCHA-blocked signup
  at rank 2: [`output/gaps.md`](https://github.com/animikaeliann/Silent-stakeholder-Fire/blob/eef83d1c7f14a346b83e3eb2c1f17de5a70949e3/output/gaps.md#L3-L48).
- The repository now tracks 46 test functions across seven files (744 test lines), not 13. There
  is still no GitHub CI evidence, so "passing" remains the repository author's claim.
- `gaps.md` ships the CAPTCHA finding while `ARCHITECTURE.md` still calls it unresolved/unvalidated:
  [stale limitation](https://github.com/animikaeliann/Silent-stakeholder-Fire/blob/eef83d1c7f14a346b83e3eb2c1f17de5a70949e3/ARCHITECTURE.md#L111-L116).
- The rubric remains uncalibrated: no independent labels or calibration evaluation were added.

### Arsen — threat remains HIGH

- [The seven-commit delta](https://github.com/arsengspeyan/Silent-Stakeholder/compare/b8566256843d595992c17c9b4547ed28cd6914a5...a4df9008255ef2c1067cd963c423d033a1d9cda7)
  adds an optional Claude QA critic, viewer/guide redesign, and a GitHub Pages bundle.
- No QA result is tracked because `data/` and `viewer/gaps_qa.json` are ignored. "2 pass, 3 warn"
  is therefore an author-stated example, not an inspectable audit artifact.
- The committed artifact contains five headline gaps and 18 total, not the README's 19; the
  headline spread remains four UP plus one MIS: [`gaps.json`](https://github.com/arsengspeyan/Silent-Stakeholder/blob/a4df9008255ef2c1067cd963c423d033a1d9cda7/gaps.json).
- It still has zero tests. Hardcoded merge groups, verdict-derived `gap_clarity`, and the unsupported
  "calibrated" label remain in [`src/score.py`](https://github.com/arsengspeyan/Silent-Stakeholder/blob/a4df9008255ef2c1067cd963c423d033a1d9cda7/src/score.py#L4-L13).

### Lilit — threat remains LOW

- [The six-commit delta](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/compare/022afbf9a5e84e6b070ec56db842bc135f8c92e7...6995d9bed4d02996594bc6c6fe12f5d59dbb3fe7)
  removes the old `[88,82,78,70]` artifact.
- The current artifact has three gaps: two `IGNORED`, one UP; LLM confidence 88/82/79 and parallel
  code-derived diagnostic confidence 17/21/22. All three diverge by more than 15 points:
  [`output/analysis.json`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/6995d9bed4d02996594bc6c6fe12f5d59dbb3fe7/output/analysis.json).
- "Confidence only from LLM" is now stale. The UI exposes both values, but Gemini still supplies
  the headline confidence and the ordered top 3-5, so ranking remains model-controlled.
- Only one of three current gaps has both review and issue evidence; there are still zero tests,
  the raw corpus remains tracked, and the 200-character prompt-prefix cache key remains.

### nshany — threat remains LOW

No new commits. The existing review remains current: eight commits, 438 Python lines, 11 test
functions / 155 test lines, off-brief roadmap-vs-code framing, and LLM-assigned severity/ranking.

### Srbuhi — raise LOW to MEDIUM (inference, label it as such)

- The replacement history contains a roughly 2,200-line Python implementation: dynamic resolver,
  live review/issue ingestion, Anthropic -> Gemini -> local fallback, Pydantic/JSON contracts,
  exact-substring evidence repair, code scoring, and a committed AnkiDroid artifact.
- It now ships three real ranked gaps, all `UNDER-PRIORITIZED` and all confidence 78:
  [`final_audit_report.json`](https://github.com/Srbuhi01/horizonai-silent-stakeholder/blob/b464ff53ad352c61a66cc43899b3941182912c79/final_audit_report.json).
- Exact-substring quote repair and issue-ID resolution are implemented in
  [`orchestrator.py`](https://github.com/Srbuhi01/horizonai-silent-stakeholder/blob/b464ff53ad352c61a66cc43899b3941182912c79/orchestrator.py#L688-L737).
- Confidence is formula-derived but incorrectly called `[Calibrated Math]`; there are no labels or
  calibration metrics. One shipped need is the phrase "it's" experience matched to gamepad
  detection, exposing lexical fallback failure. There are still zero tests and no falsification log.

## Required review-file changes

1. Update the snapshot timestamp, commit counts, last-commit times, and Srbuhi threat in
   `review/README.md`.
2. Apply the factual corrections above to all five per-repo files; preserve earlier movement logs.
3. Reconcile `review/TECHNIQUES.md`: Animika now has semantic validation/sensitivity, Srbuhi has
   exact-substring repair, and Lilit has a diagnostic code score alongside model ranking.
4. Keep direct links to immutable commit SHAs rather than default-branch URLs.
5. State that tracked test functions are code inventory, not proof of passing, unless CI evidence
   exists.
