# animikaeliann/Silent-stakeholder-Fire

**Threat: LOW on delivery, HIGH on method design.** The best-written specification in the field,
attached to 89 lines of code.

- Target: **Bluesky** (`bluesky-social/social-app`), 8,359 Play Store reviews
- Stack: Python; one normalization script
- 3 commits, 1 contributor, **89 LOC**, **zero tests**
- Last commit 20:45 — the most recent activity of any entry

## What exists

```
SPEC.md                          the contract, locked at kickoff
scripts/01_normalize_reviews.py  89 LOC
data/raw/bluesky_reviews.csv     8,359 raw records (committed)
data/normalized/reviews.jsonl    normalized output (committed)
logs/filtered.jsonl              what normalization rejected, and why
```

Ingest and normalization only. No clustering, no matching, no verdicts, no output.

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

- **Almost nothing is built.** 89 LOC, one script. With hours left, the spec may stay a spec —
  and an unimplemented contract scores nothing.
- **Different app (Bluesky)**, so no head-to-head collision with us.
- **Zero tests.**
- **Raw and normalized corpora committed** — same licence exposure as lilit.
- **Round-to-0.05 on confidence** invites "why is this 0.85 and not 0.83?" with no calibration
  behind either number. Same class of problem as ours, dressed more precisely.
- The rubric is asserted, not fitted — the four weights have no labels behind them.

## Attack lines

1. "Show me a gap." — none exists.
2. "Your rubric weights are 0.35/0.25/0.20/0.20. Where did those come from?"
3. "What is the licence on the 8,359 reviews you committed?"

## What to take — the most valuable competitor findings in this review

1. **Require evidence from ≥2 distinct source types.** Our `div` feature is 0.0 across every gap and
   nothing flags it. At minimum, surface that as a stated limitation.
2. **Persist rejected candidates with reasons**, not just counts. This directly answers the
   `artifact-red-team` finding about our 3 dropped clusters.
3. **Model roadmap *disconfirmation*,** not just absence of a match.
