# Pre-demo brief — read this one, not the other eight

**One page. 2026-08-01.** Everything below links to a longer document; none of
those are worth opening in the last hour.

---

## 1. The one decision blocking everything

**Which configuration do we present?** It changes the verdict split, the headline
gap, *and* which needs exist at all. Unmade, and it is the lead's.

| | hashing | sentence-transformers |
|---|---|---|
| MISUNDERSTOOD | 0 | **1** |
| needs it uniquely finds | Flexible mobile formatting | Responsive crash-free · Actionable notifications |
| the headline gap exists? | **no** | **yes** |

**Recommendation: sentence-transformers.** It is the only configuration where our
strongest finding exists, and it produces no junk titles. Cost: we lose the
formatting need, which becomes our most likely "gap you missed" — answer prepared
in §4.

Everything else in this brief assumes that choice.

---

## 2. What to show

```
FIRECODE_OUTPUT_DIR=out/wp-current streamlit run app.py

# and for any live re-run on stage — WITHOUT THESE IT CRASHES WITH NO WIFI:
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  python -m src.run analyze --input-dir data/processed/wordpress-open \
  --out-dir out/wp-current --embedding sentence-transformers \
  --mode exploratory_snapshot --as-of 2026-07-31T00:00:00Z
```

⚠️ **Tested with the network cut: the `sentence-transformers` re-run fails
without those two variables** — the HF hub is contacted even on a warm cache.
With them: 12 s. `hashing` survives offline unaided in 3 s, so it is the fallback
if anything goes wrong.

**Pin it.** The sidebar picker offers every cached run with no quality gate,
including the PPSSPP runs we have decided not to present. Verified working, serves
in ~1 s, no staleness banner.

**Lead with rank #2, `Ge8ce84f342e3` — "Lossless drafting and publishing."**

The roadmap item it matches is titled *"**Perceived** content loss when users
**mistakenly** overwrite published posts with drafts."* WordPress diagnoses real
data loss as user misperception; users need edits preserved across transitions.
**The misframing is quotable from their own words** — that is the whole pitch in
one sentence.

Live re-run for "gap you missed": **4 s** (hashing) / **20 s** (s-transformers),
both inside budget. Warm the model cache first.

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
