# animikaeliann/Silent-stakeholder-Fire

**Threat: HIGH — upgraded from LOW at 22:35.** They shipped the spec. In roughly two hours this went
from one normalization script to a complete, tested, end-to-end pipeline with a rejection log, an
API and a dashboard. **Now the most methodologically disciplined entry in the field, including ours.**

- Target: **Bluesky** (`bluesky-social/social-app`), 8,359 Play Store reviews
- Stack: Python, no LLM at all — fully deterministic
- 11 commits (was 3), 1 contributor, **1,160 LOC** (was 89), **13 passing tests**
- Last commit 22:35

## What exists now

```
SPEC.md                            the contract, locked at kickoff
scripts/01_normalize_reviews.py    normalize reviews
scripts/02_fetch_github_roadmap.py roadmap pull (unauthenticated, open scope)
scripts/03_infer_gaps.py           gap inference, no external API
scripts/04_generate_report.py      presentation-ready report
tests/test_pipeline.py             13 tests, all passing
backend/app.py + tests/test_api.py API layer with its own tests
frontend/index.html                dashboard
output/gaps.json / gaps.md         ranked output
output/rejected_candidates.jsonl   falsification log
logs/filtered.jsonl                what normalization rejected, and why
```

Verified locally: `pytest tests/` → **13 passed**. (Their backend tests need `fastapi`, absent from
my environment — not their defect.)

## Their output beats ours on the thing judges read first

Their needs are **specific**; ours are **categories**:

| Theirs | Ours |
|---|---|
| "Users can't sign in or join the waitlist because the on-screen keyboard flashes…" | "Dependable account and self-hosted access" |
| "Users have no way to stop bot/spam accounts from following them: there is no pri…" | "Unambiguous multi-site management" |
| "Follower counts and follower lists don't reflect reality: blocked accounts still…" | "Responsive, crash-free mobile work" |

Our own `cluster-quality` skill sets the test: *"if the title could be pasted into a bug tracker
unchanged, it is a complaint — reframe it."* Theirs read as jobs a person is trying to get done.
Ours are drawn from an eight-entry domain menu and read as categories. **This is our single largest
qualitative deficit and it is visible in the first ten seconds of any comparison.**

## The 2-source rule is real, enforced, and we would fail it

Verified against their shipped artifact — every gap cites reviews **and** GitHub issues:

```
#1 ['review-play-04353','review-play-04921','github-issue-6264','github-issue-2371']  PASS
#2 ['review-play-02336','review-play-04510','github-issue-1155','github-issue-1160']  PASS
#3 ['review-play-07735','review-play-05862','github-issue-853','github-issue-7370']   PASS
```

Our `div` (source-diversity) feature is **0.0 on every gap**, because all 2,974 of our signals are
`source: app_review`. Their hard rule would reject every gap we ship. Ours does not model this at all.

## The rejection log is the single best artifact any competitor has produced

`output/rejected_candidates.jsonl` records candidates that did not survive falsification, with
reasons. Real entries:

- *"falsified: resolved during the data window. 30 independent c…"*
- *"falsified: feature appears to already exist. The ask (review…"*
- *"rejected: signal is confounded with partisan sentiment about…"*

That third one is genuine analytical maturity — recognising that a signal is confounded by politics
rather than product. It is exactly the reasoning a judge probes for and cannot usually find.

We drop **1,407 praise signals and 3 clusters** and persist only *counts*. `artifact-red-team`
flagged precisely this: the dropped clusters' contents are recorded nowhere, so "nothing nameable
was discarded" cannot be checked. Their design made it checkable from the first commit.

## The spec is better than ours in three specific places

`SPEC.md` opens: *"Locked at kickoff. Any change to this file after T+2h needs a team-wide ack in
the PR."* Change control on the contract, written before the code. Three ideas worth stealing:

**1. Two-source evidence rule.**

> Hard rule: no gap ships with fewer than 2 evidence entries from at least 2 distinct `source_types`.

Stronger than our "no evidence, no gap". We require evidence to exist; they require it to be
*corroborated across source types*. Our run would struggle here — every one of our 2,974 signals is
`source: app_review`, so our diversity feature `div` is **0.0 for every gap**. Their rule would have
caught that; ours did not.

**2. `rejected_alternative_explanations` as a required output field.**

Every gap must state what else could explain the evidence and why that was rejected. That is
falsification built into the artifact, and it is exactly the question a judge asks when they cannot
fault the evidence. We have `counterevidence` and `weakest_assumption`, which is close — but ours
records disagreement, theirs requires refuting a rival hypothesis.

**3. A rejection log.**

> `output/rejected_candidates.jsonl` — every candidate that didn't survive falsification, with a reason.

We drop 1,407 praise signals and 3 clusters and persist only *counts*. `artifact-red-team` flagged
exactly that: the dropped clusters' contents are recorded nowhere, so "nothing nameable was
discarded" cannot be checked. Their design would have made it checkable from the start.

Their confidence rubric is also explicit and code-side:

```
confidence = 0.35*corroboration + 0.25*signal_count + 0.20*latency + 0.20*roadmap_disconfirmation
Round to nearest 0.05. A gap under 0.5 does not ship.
```

Note `roadmap_disconfirmation` at weight 0.20 — evidence that the roadmap *contradicts* the need
lowers confidence. None of the rest of us model disconfirmation at all.

## What is bad

- **Only one verdict type ships.** All three gaps are `UNDER-PRIORITIZED` — no `IGNORED`, no
  `MISUNDERSTOOD`. Their own SPEC defines all three, so a judge will ask why two thirds of the
  taxonomy never fires. Ours ships 2 `MISUNDERSTOOD` + 3 `UNDER-PRIORITIZED`, which is more
  convincing evidence that the tree discriminates. *(Caveat: our own block-e review rejected 3 of 5
  `MISUNDERSTOOD` verdicts on inspection — REQ-E-03 — so our variety may be partly noise.)*
- **Only 3 gaps** against a 3–5 brief. Fewer shots at a resonant finding.
- **Confidence is a rubric, not calibration.** Weights 0.35/0.25/0.20/0.20 are asserted, and
  rounding to 0.05 invites "why 0.95 and not 0.93?" with nothing behind either number. Same class of
  problem as ours — though at least their rubric is legible.
- **No quote verification.** They cite IDs and excerpts, but nothing checks the excerpt against
  immutable source text. Our 875/875 span check has no counterpart here.
- **Raw and normalized corpora committed** — same licence exposure as lilit.
- **Different app (Bluesky)**, so no head-to-head collision with us on findings.
- **Zero independent audit.** Nobody has red-teamed their output; we have run two gates against ours
  and published the failures.

## Attack lines

1. "All three of your gaps are UNDER-PRIORITIZED. When does IGNORED or MISUNDERSTOOD ever fire?"
2. "Your rubric weights are 0.35/0.25/0.20/0.20. Where did those come from?"
3. "What checks that your quoted excerpt actually appears in the review you cite?"
4. "What is the licence on the 8,359 reviews you committed?"

## What to take — the most valuable competitor findings in this review

1. **Require evidence from ≥2 distinct source types.** Our `div` feature is 0.0 across every gap and
   nothing flags it. At minimum, surface that as a stated limitation.
2. **Persist rejected candidates with reasons**, not just counts. This directly answers the
   `artifact-red-team` finding about our 3 dropped clusters.
3. **Model roadmap *disconfirmation*,** not just absence of a match.
