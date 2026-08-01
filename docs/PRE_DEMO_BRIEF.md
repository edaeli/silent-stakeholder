# Pre-demo brief — read this one, not the other eight

**One page. 2026-08-01.** Everything below links to a longer document; none of
those are worth opening in the last hour.

---

## 1. The decision is MADE — the pin

Superseded my earlier recommendation. **The lead pinned the release packet**
(`docs/status/BLOCK-C.md` P0.1): `HashingEmbedder`, **LLM disabled**,
`data/processed/wordpress-open`, `--as-of 2026-08-01T00:00:00Z`.

> **5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD · uncalibrated.**

Block-e reproduced it independently: shape matches exactly, and "why #1"
checks out at opportunity **13.4704**.

**P0.1 rule 1: no slide or defense line may quote a count or verdict from any
other run.** That kills three things this brief used to say — the
`sentence-transformers` recommendation, the 6-gap 3/3/0 shape, and the
`Ge8ce84f342e3` MISUNDERSTOOD headline. **None of them are release facts.**
They survive only as *sensitivity* and *method* findings.

⚠️ **One live discrepancy — `REQ-E-12`.** The deck's top-5 lists Lossless
drafting at rank 2 and Recoverable media at rank 3; the pin reproduces them the
other way round, by a decisive 0.771 in `rank_score`. Pairings agree, order does
not. **Check which is right before presenting**, because a judge reading rank 2
on a slide and opening the app will see something else.

---

## 2. What to show

```
FIRECODE_OUTPUT_DIR=out/pinned streamlit run app.py

# live re-run — reproduces the pin, and WITHOUT the offline vars it crashes with no wifi:
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  python -m src.run analyze --input-dir data/processed/wordpress-open \
  --out-dir out/pinned --embedding hashing --mode exploratory_snapshot \
  --as-of 2026-08-01T00:00:00Z
```

Hashing needs no model download and re-runs in **3 s**. **Pin the output dir** —
the sidebar offers every cached run with no quality gate, including PPSSPP.

**The pinned top-5** (from block-e's reproduction; see the `REQ-E-12` caveat):

| # | verdict | need | closest public item |
|---|---|---|---|
| 1 | IGNORED | Dependable account and self-hosted access | #17771 Site Picker duplicated in back stack |
| 2 | UNDER-PRIORITIZED | Recoverable media uploads | #13906 Slow thumbnail loading |
| 3 | IGNORED | Lossless drafting and publishing | #23095 Jetpack cannot upload media |
| 4 | UNDER-PRIORITIZED | Flexible mobile formatting | #16999 Initial revision not recorded |
| 5 | UNDER-PRIORITIZED | Unambiguous multi-site management | #10141 Remote Preview / Progress Dialog |

### The zero is the story — do not apologise for it

There are **no MISUNDERSTOOD verdicts in the release**, and that is a finding, not
a shortfall:

> *"On the pinned configuration, zero. That zero is a measured property of a
> configuration we fixed in advance, not a claim that WordPress has no misframed
> needs — and we can show you exactly which lever moves it. The mechanism works:
> here it is firing on a corpus built to exercise it."*

Then walk the **demo-corpus** MISUNDERSTOOD, clearly labelled as the demo corpus.
That is the honest version and it is already in `SLIDES.md`.

**What still holds from the red-team work** — the method findings, which are not
counts and so are not gated by P0.1: the evidence trace verifies 398/398 exact
against the original corpus; closed history was searched and the three closest
issues were closed unfixed while flagged `completed`; and #10187 was closed
*"failed to reproduce"* the same day #10292 was filed. Use those as **method**
evidence, never as a release verdict.

---

## 3. The four attacks it already survived

Say this — it is stronger than presenting the finding as self-evident.

| attack | result |
|---|---|
| A closed issue already fixed it? | **No.** Closest three were closed *unfixed* — "Failed to reproduce", `[Status] Stale`, task unticked — all flagged `completed` by GitHub |
| Evidence fabricated or fuzzy-matched? | **No.** 398/398 exact substrings; the 0.92 fuzzy tolerance was never used; all 398 traced to the original published corpus |
| Another roadmap item covers the job? | **No.** 0 of **774** clear the cutoff, not just the 10 in the candidate pool |
| Is the cluster an over-merged umbrella? | **No.** Cohesion 0.806, mid-range across the six needs; no clean sub-split |

**The killer detail:** #10187 — same reproduction steps — was closed as
*unreproducible* on 2019-07-26, and #10292, the item we cite, was filed **the same
day** re-titled "*Perceived*… *mistakenly*". The misframing has a date.

---

## 4. Five hostile questions, one-line answers

**"These centroids are 0.95 similar — same need twice."** *(Our own docs arm this
one.)* Random **disjoint** subsets score **0.993**; individual reviews 0.573.
Averaging short text collapses everything toward the mean, so every real pair is
*below* the random floor — more separated than chance.

**"You missed formatting/layout."** Yes, and we can quantify it: 48 uncited
reviews cluster on it, our hashing config surfaces it as a need, and it emerges
unprompted in **55% of resamples** — **more often than one need we do ship**
(*"Actionable engagement notifications"*, 28%). Two independent methods, same
conclusion. We know exactly where it sits.

**"Your top need cites 13% of the corpus."** The core draft/publish vocabulary is
in ~237 of the 398. Say that, don't defend all 398 equally.

**"Is 67% vs 19% actually significant?"** *(New — and don't bluff it.)* No, and it
can't be: the probes hold 3 terms each, so there are only **20 possible splits**
and the p-value floor is **0.05**. Ours is 0.066 — the most extreme split
available. Say: *"the arithmetic finds the candidate; it can't certify it. What
carries this is their own title saying 'perceived' and 'mistakenly', and #10187
closed 'failed to reproduce' the same day #10292 was filed."* Full test:
`docs/PERMUTATION_TEST.md`.

**"Defend this confidence."** We don't claim one. `calibrated: false`,
`label_count: 0`, uncalibrated evidence score — stated in the artifact and the UI.
100+ blind labels cost more than this sprint had.

**"What did you miss?"** 64.3% of the friction population is cited, and **83% of
what isn't belongs to themes already in the top five.**

**"How do you know these needs are real and not artifacts of your sample?"**
*(Strongest new answer you have.)* Resampled the corpus 40 times at 80%. The
headline gap reappeared in **all 40**. Two caveats to volunteer: *"Actionable
engagement notifications"* survives only **28%** — treat it as noise, not a
finding — and membership churns, so say **"roughly 400 reviews"**, not "398".
`docs/CLUSTER_STABILITY.md`.

**"Isn't your need-naming hardcoded to WordPress?"** Only the *offline* fallback
is. The model path sends the cluster's own text plus cluster-derived aspects —
verified, no product table reaches the prompt. And we can tell you per need which
path produced it: `metadata.inference`. *(Caveat: a `--llm` run falls back per
cluster when samples fail, so check `llm_observed.status` isn't `partial` before
quoting that run — see `REQ-C-02`.)*

---

## 4b. "It's Monday — what do I do?"

You had no answer to this. One line per gap now in `docs/RECOMMENDATIONS.md`.
The summary sentence, which is the product:

> *"In three of five cases the roadmap has no relevant item at all; in one it has
> the right item, unscheduled since 2017; in one it has the right subject with the
> wrong diagnosis."*

⚠️ **The five matches are not equal quality, and a panel will find this.** #2 and
#4 are strong. #3 is narrower than the need. **#1 and #5 are weak — their closest
items are about account *closure* and *single*-site users respectively.** State
that caveat *before* they spot it: a weak closest match is *why* the gap is real,
not a defect in it. But rank #1 having a loosely-related match while sitting top
of the list is exactly the thread to pull, so pull it yourself.

Lead with **#2** (misframing quotable from WordPress's own title), follow with
**#4** ([#5166](https://github.com/wordpress-mobile/WordPress-Android/issues/5166)
"Auto retry on failed uploads" — the right fix, open since **February 2017**).

---

## 5. Do not

- **Do not show PPSSPP.** Its offline need titles are fabricated WordPress
  vocabulary — on retail complaints the same namer produced 4-of-4 fabrications
  (`REQ-E-01`).
- **Do not present from `out/`** — stale on both hashes, and it is what
  `docs/SLIDES.md` currently shows.
- **Do not say "calibrated"** anywhere.
- **Do not claim backend invariance** — verdicts change with the embedder.
- **Do not say "the team ignored this"** — always *"no matching artifact in the
  inspected public scope."*

---

## 6. Open, with owners

| what | who | state |
|---|---|---|
| Pick the shipping configuration | **lead** | blocks the deck |
| `docs/SLIDES.md` still shows the stale hashing run | **block-d** | `REQ-E-02` |
| Adjudicate MISUNDERSTOOD — 1 real row + 1 control | **2 humans** | sheet ready: `eval/misunderstood_adjudication_blind.json` |
| PPSSPP naming fix, or drop the appendix | block-b / lead | `REQ-E-01` |
| Lane hook is **not executable** — enforcement inert repo-wide | **lead** | `REQ-E-11` |
| Laundered MIT mirror warning → `data/CLAUDE.md`, ingest agent | lead | `REQ-E-05` |
| Reviewer-packet export | Codex | `REQ-E-06` |

**Never verified:** demo-ui invariants 2/3/5 by eye; the offline path with the
network physically off; and **nobody has read the five-minute script aloud against
the live UI with a timer.** That last one is the only item on this page a document
cannot fix.

---

*Depth, if a question goes deeper than the answers above:
`HEADLINE_GAP_REDTEAM` · `RECALL_AUDIT` · `EVIDENCE_TRACE_AUDIT` ·
`CLOSED_ISSUE_AUDIT` · `CLUSTER_COHESION_AUDIT` · `DEMO_DRESS_REHEARSAL` ·
`DEFENSE_DRILL_RESULTS` · `DATA_LICENSE_SURVEY`.*
