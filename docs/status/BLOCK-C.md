# BLOCK C — status (lead)

## 📌 P0.2 RE-PIN — full-history packet (pinned by the lead, 2026-08-01, final)

The open-only scope was the packet's weakest point: a judge asks "maybe they
fixed it in a closed issue," and open-only data cannot answer. Block-a's
all-state ingest can. Same reviews, same code, same thresholds — the roadmap
side grows from 774 open items to **9,206** (774 open + 8,432 closed, 14,126
PRs dropped), and the packet becomes:

| Field | Pinned value |
|---|---|
| Input | `data/processed/wordpress-all-reprocessed-20260801` — 2,974 signals × **9,206** roadmap items, `state_scope: all` |
| `signals_sha256` | `9bbc1301543a580c853aad04ef5f3ce772d4277f7f5d5a1034536ae896f6d9f6` *(identical to P0.1 — same reviews)* |
| `roadmap_sha256` | `e6e5a52e1a99f69e04804ffa8371f6e9c5b8b9fd8cf6e8936386fcc91e278299` |
| Provenance | snapshot retrieved 2026-07-31T22:31Z, reprocessed 22:36Z with the REQ-main-6 parser (1,660 priorities parsed) |
| Command | `analyze --embedding hashing --mode historical_archive_check --as-of 2026-08-01T00:00:00Z` (LLM disabled) |
| **Code commit** | **`bbf9eab` or later** — verified by a clean re-run at exactly `bbf9eab`: `top_gaps.json` byte-equivalent to the pinned packet. The original packet was produced with the lint-sweep edits still uncommitted; this check is what makes that irrelevant |
| **Result shape** | **5 gaps · 2 IGNORED / 1 MISUNDERSTOOD / 2 UNDER-PRIORITIZED · 795/795 quotes verified · uncalibrated** |

**The headline gap now fires MISUNDERSTOOD on real data.** With closed issues
in scope, rank 2 — *Lossless drafting and publishing*, 484 signals, 40/40
resampling survival — matches **closed #3913 "Can't schedule a saved draft"**:
that item covers 2 of 3 terms distinctive to the reported *symptom* (68% of IDF
mass: `save`, `chang`) while **no candidate** covers a majority of the *job*'s
terms (best 18%; missing `preserve`, `transition`). Same measure, same 50%
cutoff both sides; margin 49% clears the REQ-E-03 floor. All three verdict
types now appear on the shipped run, decided by the deterministic gate — not an
LLM, not the demo fixture.

Disclosures that ride with this packet, stated before they are asked:
- **Ranks 3 and 4 match closed issues** (#5265, #7382) and still read
  UNDER-PRIORITIZED from ingest priority metadata. The honest sentence is "the
  symptom area was worked and closed, current reviews still show the friction" —
  say the match state out loud; both surfaces print `[closed]`.
- **Rank 5 is a midpoint call.** Similarity 0.408 sits in the ambiguous band
  and its nearest record (#62) carries an explicit high-priority label, so the
  low-priority branch is closed and, with the adjudicator offline, the
  ambiguous band falls to the IGNORED side of the midpoint. Recorded in the
  gap's own metadata.
- Ranks and scores are unchanged from P0.1 (`13.2754` etc.); only verdicts
  moved, because verdicts are the part that reads the roadmap's state and
  history.

The **open-scope P0.1 packet below stays as the sensitivity companion** — it is
the answer to "what does the picture look like on open work only," and its
0-MISUNDERSTOOD split is quotable *only* as that.

### `REQ-D-10` — answered, `REQ-E-12` REOPENED, and the on-stage rule for ranks 2/3

Block-d's asks, in order:

**1. Which artifact produced the authoritative table, with its hashes.** The
P0.1 table (13.2754, deck order) was produced on the lead's machine at
`714db83` from inputs `signals 9bbc1301…` + `roadmap 853bf577…` (the original
ingest), then re-verified on this machine at `714db83` against
`roadmap 598a2edf…` (the re-ingest): **byte-identical top five both times.**
So on this machine the published hash pair produces 13.2754 and the deck
order. Block-d, on their machine, at a qualifying commit, from inputs hashing
to the same published pair, gets 13.4704 and the swapped order. **Same bytes
in, same code family, different numbers out on two machines.** That is no
longer an input-provenance dispute — it is an unexplained machine-level
divergence, and naming it is more honest than pretending either side
mis-measured.

**2. `REQ-E-12` is REOPENED.** Its dismissal claimed the parser fix explains
the swap; `7f16bc0` measured that the parser fix moves nothing. Both were
mine, both cannot be true, and block-d is right to call it. Block-e's order
is what the published bytes produce on at least one other machine.

**3. Adopted — the on-stage rule.** All five **verdicts** and ranks 1, 4, 5
are stable across every machine and run. The **ordering of ranks 2 and 3** is
inside the cross-machine disagreement (they are separated by ≲1.0 opportunity
on every measurement). Nobody presents that ordering as a hard claim. The
demo runs on the machine whose artifacts generated the deck, so screen and
slide agree; if asked why #2 is #2, the answer is the recorded arithmetic on
this machine *plus* the disclosure that an adjacent-pair swap reproduces on
other hardware and is documented in `REQ-D-10`.

**Ask back to block-d (one line):** publish `out/wp-pinned`'s
`reproducibility.inference_contract_sha256`, `numpy` version, and platform
from its manifest. Identical input hashes + identical contract hash +
different output isolates the divergence to the numeric stack, which is the
last variable standing.

This applies to P0.2 unchanged: P0.2's ranks 2/3 are the same adjacent pair,
so the same on-stage rule rides with the shipped packet.

## 📌 P0.1 DECISION — superseded by P0.2 above; kept as the open-scope companion

Three real-run stories have circulated (hashing/offline, sentence-transformers,
flash-lite LLM) with different counts and verdicts. As of now exactly **one** is
canonical, and every judge-facing number must resolve from it:

| Field | Pinned value |
|---|---|
| Backend | `HashingEmbedder` — offline, deterministic, zero credentials |
| LLM | `disabled` (offline run; disclosed as such, needs are template-frame derived) |
| Input | `data/processed/wordpress-open` — 2,974 signals × 774 roadmap items |
| `--as-of` | `2026-08-01T00:00:00Z` |
| Config | `config/pipeline.json` at the freeze commit |
| **Code commit** | **`714db83` or later.** Not optional — see the box below |
| **`signals_sha256`** | `9bbc1301543a580c853aad04ef5f3ce772d4277f7f5d5a1034536ae896f6d9f6` |
| **`roadmap_sha256`** | `598a2edf41a959a4c1d5184a7f93178881094c204a5ead77599fefd0fdae3a21` |
| Input provenance | GitHub snapshot retrieved **2026-07-31T09:15:22Z**, `state_scope: open`, unauthenticated, 18 pull requests dropped; reviews from `data/raw/app_reviews.parquet`, 3,200 matching rows → 226 duplicates removed → 2,974 signals |
| Result shape | 5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD · 5 ranked · uncalibrated *(re-verified against `689ffac`; the earlier 6-gap 3/3/0 shape predated REQ-E-03/E-08 and the junk-need kill — do not quote it)* |

### ⚠️ The pin was under-specified, and it cost us three contradictory reports

Until now this table named a *config file* and an *input directory* but no **code
commit**. Two teammates each reproduced "the pin" faithfully and got numbers that
disagree with the current tree, because `src/ingest.py`, `src/gaps.py`,
`src/confidence.py` and `config/pipeline.json` all changed after their runs —
above all `5aa09ea` (REQ-main-6), which taught the priority parser to read the
maintainers' bracketed `[Pri]` labels. Priority feeds `opportunity_score`, which
feeds `rank_score`, which sets the order. So the pipeline legitimately moved and
every pre-`5aa09ea` measurement of the packet is stale, including ones that
reported themselves as exact matches.

**A reproduction claim that does not name a commit is not a reproduction claim.**

### Authoritative reproduction — run at `714db83`, lead, 2026-08-01

`--input-dir data/processed/wordpress-open --embedding hashing --mode
exploratory_snapshot --as-of 2026-08-01T00:00:00Z`, LLM disabled.

| Rank | rank_score | evidence | opportunity | Verdict | Need |
|---|---|---|---|---|---|
| 1 | 8.1976 | 0.6175 | **13.2754** | IGNORED | Dependable account and self-hosted access |
| 2 | 6.8824 | 0.5567 | 12.3630 | IGNORED | Lossless drafting and publishing |
| 3 | 6.4098 | 0.5590 | 11.4666 | UNDER-PRIORITIZED | Recoverable media uploads |
| 4 | 5.3969 | 0.5929 | 9.1022 | UNDER-PRIORITIZED | Flexible mobile formatting and customization |
| 5 | 5.3213 | 0.5695 | 9.3445 | UNDER-PRIORITIZED | Unambiguous multi-site management |

These are the only quotable numbers. `docs/SLIDES.md` §4 agrees with this table,
including the rank 2/3 order.

**`REQ-D-07` — RESOLVED.** The hashing/offline packet stays pinned; block-e
retracted the conflicting sentence-transformers section from the deck at
`2007750`, so there is no longer a second live headline. No re-pin needed.

**`REQ-E-12` — DOES NOT REPRODUCE, no deck change.** Block-e reports rank 2 and 3
swapped and opportunity `13.4704`. Both are pre-`5aa09ea` values: the bracketed
`[Pri]` labels that REQ-main-6 now reads change #2's and #3's opportunity enough
to swap them. Re-run at `714db83` and the deck's order is correct.

**Correction to `a67e957`.** That merge message told block-d their 13.47 was
wrong because their check "did not compare the number it reported." The figure
13.28 is right, but the accusation was not: block-d measured correctly against
`149ee85`, and the number moved underneath them. The defect was this pin's, not
theirs.

### `REQ-D-08` — input hashes published, and my diagnosis of `REQ-E-12` retracted

Block-d was right that naming an *input directory* is not a pin: `data/processed/`
is gitignored, so the same path holds different bytes on every machine. The two
hashes are now in the table above, and `run_manifest.json` has been recording
them all along under `inputs`.

**The priority parser is not the variable, and my earlier explanation was wrong.**
I attributed block-e's differing rank order (`REQ-E-12`) to their running
pre-`5aa09ea` code. That is now disproven by measurement. The pinned corpus was
ingested at 2026-07-31T09:15:22Z and parses **1 of 234** bracketed `[Pri]` labels;
re-ingesting the *same cached snapshot* with current code parses **235**. Re-running
the pin on that corrected input produces a **byte-identical top five** — same
order, same `rank_score`, same opportunity to four decimals:

| Corpus | `[Pri]` parsed | #1 opportunity | Rank 2 / 3 |
|---|---|---|---|
| pinned, as ingested | 1 of 234 | 13.2754 | Lossless drafting / Recoverable media |
| same snapshot, re-ingested at current code | 235 | 13.2754 | unchanged |

`signals.json` is byte-identical across both (`9bbc1301…`), so the reviews side is
reproducible from the parquet; only `roadmap.json` changed, and it moved nothing.

So the parser fix is correct in itself and **does not move the packet**. The
disagreement with block-d and block-e is an input difference elsewhere — most
likely the GitHub snapshot, since they re-parsed the `90658a6` restored dump while
this pin used a live fetch. Both teams should now compare `inputs.signals_sha256`
before reporting agreement or disagreement; that is what the hashes are for.

I have now given two wrong explanations for the same disagreement. The measured
facts are the table above; treat the earlier reasoning as retracted, not the
numbers.

Rules that follow:
1. **No slide, defense line, or doc may quote a count or verdict from any other
   run.** The rejected LLM-run verdicts and the old 34-need figures are not
   release facts. The sentence-transformers story may be *mentioned* only as a
   sensitivity note, never as the shipped result.
2. The freeze commit and artifact hashes get stamped into this table when the
   post-audit fixes land; until then the packet is this procedure + these values.
3. The demo fixture (`examples/demo/`, all three verdicts) is a **mechanism
   demonstration on synthetic input** — never presented as the real result.
4. If the Gemini key or filled labels arrive before freeze, the lead re-pins
   explicitly; nobody silently swaps the packet.

### Resampling stability of the pinned five (measured 2026-08-01, `REQ-main-8`)

40 subsamples at 80% without replacement, real `infer_needs`, `HashingEmbedder`,
pinned config. The baseline reproduces the packet's five needs exactly.

| Packet rank | Need | Survival | Mean Jaccard |
|---|---|---|---|
| 1 | Dependable account and self-hosted access | **100%** | 0.23 |
| 2 | Lossless drafting and publishing | **100%** | 0.33 |
| 3 | Recoverable media uploads | **100%** | 0.17 |
| 4 | **Flexible mobile formatting and customization** | **42%** | 0.14 |
| 5 | Unambiguous multi-site management | 95% | 0.07 |

Two consequences, both to be said before they are asked:

- **The headline is the most stress-tested claim we have.** "Lossless drafting
  and publishing" reappears in 40 of 40 resamples, on top of surviving the
  0-of-774 coverage sweep.
- **Rank 4 is the weak one and ships anyway.** It reappears in 42% of resamples
  and rests on 40 supporting signals against the headline's 484. Kept in the
  packet deliberately — re-shaping to a top-4 an hour before freeze costs more
  than the disclosure — but it is disclosed, not defended.

Jaccard is low (0.07–0.33) for *every* need, including the 100% ones: the needs
are stable, their exact supporting membership is not. Quote both numbers.

`docs/CLUSTER_STABILITY.md` (block-e) measures a different run and mislabels
which needs ship; `REQ-main-8` records the correction.

## The judge-facing surface is `report.py`, not Streamlit

```
python report.py --artifacts out/wordpress-open --out report.html
```

One self-contained HTML file, no network, generated from the same run directory
the explorer reads — there is no second source of truth. Streamlit stays as the
interactive analyst tool; it cannot be made to look like a product because its
own chrome, widgets and type scale show through any styling laid over them, and
the people we are pitching judge partly on that.

Resampling stability is now a pipeline artifact rather than a doc:
`--stability N` writes `stability.json`, and both surfaces show a per-finding
survival figure when it is present and omit the panel when it is not. Off by
default — it re-runs need inference once per iteration.

## Now
Framing-coverage MISUNDERSTOOD gate: **implemented, tested, on `main`.** Next:
re-measure after Block B's need-text enrichment; keep the merge train running.

## Done
- Replaced the structurally-unreachable `symptom_sim − latent_sim > δ` rule
  (delta negative on 34/34 real gaps) with disjoint, equal-size, IDF-weighted
  **framing probes** + one-sided majority coverage. Verdict sits ahead of the
  low gate, carries its own exact-substring roadmap quote, and the LLM
  adjudicator can never override it.
- Fixed the `latent_similarity = similarity` alias — now the JTBD sentence
  alone vs the same matched item.
- `tune_thresholds` no longer grid-searches the MISUNDERSTOOD constant:
  `framing_coverage = 0.5` is a majority, deliberately untuned.
- Tests: fire-and-cite, **flip** (adding a job-covering item turns the verdict
  off), **swap** (asymmetry, not magnitude), ineligibility of inseparable
  framings, verdict order, probe determinism. 82/82 green offline, ruff clean.

## Numbers others depend on — CORRECTS the "1 of 34" in older docs
Real corpus (2,974 signals / 774 roadmap items, `--as-of 2026-08-01`), current
6-need output:

| retrieval pool | MISUNDERSTOOD fires |
|---|---|
| 5 | 0 |
| **10 — pre-registered default, SHIPPING** | **0** · runner-up "Dependable account…" sym 0.46 vs job 0.22 |
| 25 | 1 ("Lossless drafting…" sym 0.536) |
| 50 | 2 |

**Default stays 10.** It predates these measurements; moving it after seeing
what flips would fit the constant to the answer. Demo line: *"implemented,
proven reachable and discriminating by tests; at the pre-registered retrieval
depth nothing crosses the majority yet — here is the runner-up at 0.46 and
exactly which terms are missing."* Pool sensitivity is reported openly, not
hidden.

**Block E note:** the "1 of 34" figure in the brief/deck was the design-phase
prototype on the old 34-need corpus. Current measured truth is the table above
— use it for the ablation slide's final row, and note the prototype figure as
the design-phase measurement it was. Your 100%-adjudication must-ship is
currently satisfied vacuously (nothing ships as MISUNDERSTOOD); adjudicate the
runner-up anyway as the "why it missed the majority" exhibit.

## 📊 CANONICAL RANKING — real WordPress corpus (unblocks Block E's "why #1")

Block E's defense drill found *"why is this #1"* unanswerable: no real-corpus
ranking is committed anywhere, and the artifacts cannot be committed because
they carry verbatim review text under an unresolved license. This table is the
**derived** answer — scores, counts, and coverages only, **no review text** —
so it is safe to publish and to put on a slide.

Run: `src.run analyze --input-dir data/processed/wordpress-open --as-of
2026-08-01T00:00:00Z`, offline/deterministic, 2,974 signals × 774 roadmap items.
**Supersedes every 21/13/0 and 34-need figure still in the docs.**

*Regenerated after the `coh` feature landed — supersedes the earlier
0.702/9.320 figures, which predate it.*

| # | Latent need | Verdict | Evidence score | Priority proxy | Rank score | Signals | Neg share | Cohesion |
|---|---|---|---|---|---|---|---|---|
| 1 | Dependable account and self-hosted access | IGNORED | 0.618 | 13.28 | **8.198** | 106 | 0.887 | 0.122 |
| 2 | Lossless drafting and publishing | IGNORED | 0.557 | 12.36 | 6.882 | 484 | 0.624 | 0.106 |
| 3 | Recoverable media uploads | UNDER-PRIORITIZED | 0.559 | 11.47 | 6.410 | 120 | 0.708 | 0.125 |
| 4 | Flexible mobile formatting and customization | UNDER-PRIORITIZED | 0.593 | 9.10 | 5.397 | 40 | 0.475 | **0.043** |
| 5 | Unambiguous multi-site management | UNDER-PRIORITIZED | 0.569 | 9.34 | 5.321 | 45 | 0.533 | 0.155 |

6 gaps total, 5 ranked. **3 IGNORED / 3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD.**
`calibrated_confidence` is `null` by design — no adjudicated labels, so we
report an evidence score and say so.

**Answer to "why is #1 first?"** — verbatim from the artifact:
`priority proxy 13.28 × evidence score 0.618 = 8.198; not a probability`.
Every gap now also carries `metadata.score_breakdown`: each feature's value,
weight, and contribution, the intercept, the logit, and the sigmoid — so the
arithmetic on screen is the arithmetic in the pipeline, not a re-derivation.

**The stronger point to make with this table:** #1 rests on **106** signals
while #2 rests on **484**. If we ranked by frequency, #2 would lead. #1 wins on
*intensity* — an 0.887 negative share against #2's 0.624 — which is exactly the
claim that we rank inferred need, not complaint volume. That single comparison
is the best available rebuttal to "you just counted complaints."

**Counterevidence makes the same point a second, independent way.** Every gap
now carries `metadata.counterevidence` — the cited signals that read *positive*
about the same area, named rather than merely counted:

| # | need | dissent | share of cited |
|---|---|---|---|
| 1 | Dependable account and self-hosted access | 12 | **11.3%** |
| 2 | Lossless drafting and publishing | 144 | 29.8% |
| 3 | Recoverable media uploads | 37 | 30.8% |
| 4 | Flexible mobile formatting and customization | 3 | 7.5% |
| 5 | Unambiguous multi-site management | 11 | 24.4% |

So #2 has **4.5× the volume of #1 and nearly 3× the dissent rate**. #1 leads on
volume-adjusted intensity *and* on evidence cleanliness. Two independent
measures, same answer.

These are already folded into `cons`; listing them lets a reader check we did
not cherry-pick, which counting alone never proves.

**Weakest row, say it before a judge finds it:** #4 has only 40 supporting
signals and a 0.475 negative share — the thinnest evidence in the top five, and
its symptom/job coverages (0.102 vs 0.102) are effectively tied, meaning the
framing gate can say nothing about it either way.

## 🚨 The `low` threshold is load-bearing and unfitted — say this before a judge finds it

`low = 0.38` decides IGNORED vs everything else. **Nobody fitted it.** It is a
default, and the entire headline verdict split swings on it:

| `low` | verdict split |
|---|---|
| 0.28 | 6 UNDER-PRIORITIZED, **0 IGNORED** |
| 0.32 | 4 UNDER-PRIORITIZED, 2 IGNORED |
| 0.36 | 3 / 3 |
| **0.38 — SHIPPING** | **3 IGNORED / 3 UNDER-PRIORITIZED** |
| 0.42 | 5 IGNORED, 1 UNDER-PRIORITIZED |
| 0.46 | **6 IGNORED**, 0 UNDER-PRIORITIZED |

Move it ±0.08 and the result inverts. The one mild comfort: **0.36 and 0.38 give
identical splits**, so we sit on a small plateau rather than a knife edge — but
the plateau is narrow.

**We are NOT moving it.** Choosing a threshold after seeing which one produces a
nicer split is the exact fitting-to-the-answer move we refuse elsewhere. We ship
the default and disclose the curve.

**Stage answer:** *"It's a default, and it's load-bearing — here is the full
sensitivity curve. We ship the unfitted value rather than one picked after
seeing the outcome. Fixing this properly needs adjudicated labels, which we
don't have — which is the same reason we report an evidence score instead of a
calibrated probability. This is our single biggest methodological gap and we'd
rather show you the curve than a number we can't justify."*

### Second finding: `COVERED` is structurally unreachable
Max observed similarity is **0.458**; `high` is 0.62 and the midpoint fallback
is 0.50. **The system cannot currently output COVERED at all** — it can only
ever report gaps, never confirm the roadmap serves a need. Disclose it if asked
"would you recognise a need that IS covered?" — on this corpus, no.

### → Block E: the highest-value use of your labels just changed
Don't spend the 30 labels on calibration (we've already decided not to claim
it). Spend ~20 of them adjudicating **"is this need genuinely absent from the
roadmap, yes/no?"** on pairs spanning similarity 0.30–0.46. That would let us
fit `low` defensibly and convert the biggest hole above into a strength. It is
worth more than any other labelling we could do.

## 🔻 PPSSPP generalization failure — diagnosed, and it is our table not our embedder

Block E ran the unchanged pipeline on PPSSPP: **14 of 15 needs junk**, all
`Reliable <word>`, all 15 gaps IGNORED. They suspected the hashing embedder.
Measured cause is narrower — `_OFFLINE_DOMAINS` keyword coverage:

| corpus | vocabulary covered |
|---|---|
| WordPress | **15/15** |
| PPSSPP | **1/24** (only "save", which in our table means "save draft") |

The eight domains are WordPress product vocabulary. On PPSSPP almost nothing
matches, so clusters fall through to generic `Reliable <top-token>` naming.

**This is the competitor defect we planned to attack, pointed at us.** Their
hardcoded merge groups were curation for one run; our domain table is curation
for one product. Full diagnosis and the do-not-do in
`docs/contracts/REQ-C-02-offline-domains-are-wordpress-specific.md`.

**The reframing that holds up:** the LLM path never touches this table —
`GeminiNeedExtractor` derives need/JTBD/symptom from cluster text with no
product prior. So the failure belongs to the *offline fallback*, not the method.
Say: *"the deterministic path is product-tuned and degrades off-target — we ran
PPSSPP and are telling you 14 of 15 were junk. The model path has no such prior.
What you see offline is a reproducibility guarantee, not the method."*

Do **not** fix this by adding PPSSPP keywords to the table. That is curating a
second corpus by hand — the exact defect, made worse and hidden.

## 🎯 Each verdict now carries its own flip margin

`metadata.verdict_stability` gives, per gap, the distance to the decision
boundary, what the verdict would become on the other side, and a `borderline`
flag. The gate is `low`, and because the tree tests `similarity < low` first,
the flip point is exactly `similarity` — closed form, not searched.

| # | verdict | | margin | would become |
|---|---|---|---|---|
| 1 | IGNORED | **BORDERLINE** | 0.0348 | UNDER-PRIORITIZED |
| 2 | IGNORED | firm | 0.0770 | UNDER-PRIORITIZED |
| 3 | UNDER-PRIORITIZED | firm | 0.0782 | IGNORED |
| 4 | UNDER-PRIORITIZED | **BORDERLINE** | 0.0046 | IGNORED |
| 5 | UNDER-PRIORITIZED | **BORDERLINE** | 0.0019 | IGNORED |

**MISUNDERSTOOD is exempt by construction** — it is decided by one-sided framing
coverage, which no `low` value can move. That is a real structural advantage of
the framing gate over the similarity gate, and it is now visible per gap rather
than asserted in prose.

Say the distinction precisely, because a judge will otherwise infer the stronger
claim: **the ranking is robust; three of the five verdict labels are not.** Rank
order comes from the priority proxy (span 7.1–13.3) and the evidence score, so
none of these margins move a gap's position in the list.

## 🪤 Every gap now names its own weakest assumption — and the answer is uncomfortable

`metadata.weakest_assumption` derives each gap's most fragile input from measured
fields only, with what would have to change to retire it. On the shipping run:

| # | weakest assumption | value |
|---|---|---|
| 1 | verdict sits near the similarity gate | margin **0.0348** |
| 2 | large minority of cited evidence disagrees | 29.8% |
| 3 | large minority of cited evidence disagrees | 30.8% |
| 4 | verdict sits near the similarity gate | margin **0.0046** |
| 5 | verdict sits near the similarity gate | margin **0.0019** |

**Three of five verdicts sit within 0.035 of the gate; one is within 0.002.**
Combined with the sensitivity table above — where ±0.08 inverts the whole split —
this says plainly that the IGNORED/UNDER-PRIORITIZED assignment is the least
robust thing we ship.

It does **not** undermine the ranked list: rank order is driven by the priority
proxy (span 7.1–13.3) and evidence score, not by which side of the gate a gap
falls on. But it does mean **the verdict label is softer than the ranking**, and
we should say so before a judge derives it.

**Stage answer:** *"Rank order is robust; the verdict label on three of these is
not. Here is each gap's margin to the gate, which we compute and publish. Fixing
it needs adjudicated labels — the same gap that keeps our confidence
uncalibrated. We would rather show you the margin than a verdict that looks
firmer than it is."*

This is the strongest argument yet for spending Block E's labels on gate-fitting
rather than calibration.

## ⚖️ Cohesion: what it does and does not tell you

`coh` = mean pairwise cosine over a gap's cited signals, in the **original**
embedding space. Added because `div`/`selfc`/`agree` are constant here, leaving
the score almost no range. It varies (spread 0.231, second only to `cons`) and
cut dead weight from 57.9% → **47.8%**.

**Limitation, and we say it first: cohesion measures tightness, not validity.**
The junk need "Reliable more" scores **highest** (0.274) — a small cluster of
near-identical vacuous text is still tight. It does correctly flag our weakest
real gap: #4 at **0.043**, the one whose evidence is genuinely scattered.

So read it as *"are these signals talking about the same thing?"* — never as
*"is this need real?"* Those are different questions and only the first is
answered here.

## 🔬 What the evidence score is actually made of (pre-empt this question)

`gaps.json` now carries `metadata.feature_diagnostics` on every gap. Measured on
the shipping run:

| | features | note |
|---|---|---|
| **Constant — zero discriminating power** | `agree`=0.75, `div`=0.0, `selfc`=0.5 | **57.9% of live weight** |
| **Actually varying** | `cons` (0.257), `sent` (0.257), `vol` (0.033), `rec` (~0) | `sent`/`rec` are weighted 0 by design |

**So the evidence score is, in practice, almost entirely the consistency
feature**, and its total range across all six gaps is **0.064**.

We did **not** renormalize the constants away — that would hide the score's real
dynamic range. They are named in the artifact instead.

**Stage answer if asked "what work is each feature doing?":** *"Three of seven
are constant on this run and we say so in the artifact. That is a property of
the data, not a bug: `div` needs more than one signal source and we have one;
`selfc` needs LLM sampling and this run is deterministic. Both come alive the
moment we add a source or run with the model. Today the score is mostly
consistency, its range is 0.064, and that is why we rank on the priority proxy —
which spans 7.1 to 13.3 — and why we call it an evidence score rather than a
probability."*

That answer is stronger than a wide-looking score we could not decompose.

## ⚠️ Honesty constraint for the deck → Block E, and the demo → Block D

The regenerated `examples/demo/` fixture now shows **all three verdicts,
including one MISUNDERSTOOD**, produced by the real engine over an *engineered
synthetic* corpus. The **real WordPress corpus still fires zero MISUNDERSTOOD**
at the pre-registered pool of 10.

Both facts are fine. Conflating them is not. The deck and the live demo must
never let a judge infer the real run produced a MISUNDERSTOOD. Say it plainly:
*"the mechanism is proven end-to-end on a corpus built to exercise it; on the
real 2016–17 WordPress snapshot nothing crosses the majority — here is the
runner-up at 0.46 and the two terms it is missing (`sign`, `cannot`)."*
That is a stronger answer than a fabricated fire, and it is checkable.

## Decision issued → Block D (priority shape)

**The `PriorityMetadata` mapping is canonical; `gaps.py` will not accept
string priorities.** `src/schema.py` already defines the shape, and coercing a
bare string would hide exactly the schema drift your fixture audit caught.
What changed on `main` for you: `priority_is_low` now fails **loud and
actionable** on a string priority (ValueError naming the item, the canonical
shape, and the fix) instead of an opaque TypeError from a helper. Regenerate
the fixture with mapping-form priorities and the engine will take it —
and per your own note, add the `Gap.model_validate` test over
`examples/demo/top_gaps.json` when you do, or it drifts again.

## Decision issued → Block D (REQ-D-05 pt.2: constant-feature weight)

**No change. Constant features keep their nominal weight; the diagnostic stays
the correction, not the weights.**

Asked: should `div`/`selfc`/`agree` — constant on this run (single-source
corpus, no LLM sampling) and carrying 65.2% of live weight per
`feature_diagnostics` — be zeroed or renormalized away now that we can see
they're dead weight?

No, for the reason the REQ itself names: renormalizing *after* observing which
features happened to vary on this run is choosing weights by outcome, which is
the same failure mode this project refuses everywhere else a threshold could
be picked to make a result look better (`low`/`high` unfitted,
`framing_coverage` undrawn from these five cases, `min_coverage_margin`
likewise — see REQ-E-03 above). The weights describe what each feature is
worth *if it varies*, not what it happens to be doing on one corpus; `div` is
0.0 here because we have one source, not because diversity is worthless
evidence in general.

The correct fix for 65.2% dead weight is what REQ-D-05 pt.2 itself already
names: a genuinely independent second signal source (block-a) makes `div`
real, and `selfc`/`agree` come alive with LLM sampling turned on. Both are
environment/data facts, not weight facts. Until then, `feature_diagnostics`
naming the dead share on every gap — already shipped — is the honest
disclosure; a narrower-looking score computed by hiding the constants would be
less honest, not more.

## Decision issued → Block D (REQ-D-05 pt.3: `rejected_alternative_explanations`)

**Not now.** Real, well-scoped idea — `counterevidence` names dissenting
signals and `weakest_assumption` names what would change the conclusion, but
neither states a rival hypothesis for the same evidence and refutes it, which
is a genuinely different question a skeptical judge can ask. If added, it
belongs on the critique pass (`src/verify.py`, your lane) since that is
already the stage that reasons about an alternative reading of the evidence,
not a new field bolted onto `gaps.py`.

Deferring anyway: eight merge-train cycles have now landed real, tested work
in this lane on top of an `examples/demo/**` fixture that was never
regenerated (`docs/contracts/REQ-main-5`), which means none of it has reached
`main` yet. Adding a new cross-cutting field right now grows what's stuck
behind that one blocker instead of shrinking it. Worth revisiting once a
regen clears the backlog — the idea doesn't go stale, the queue does.

## ✅ Re-ingest with the fixed priority parser — measured, and it changes no verdict

`REQ-main-6` fixed `[Pri] High/Medium/Low` parsing. I re-ingested the real
corpus offline from the saved `github_raw.json` snapshot (same 2,974 signals,
same 774 roadmap items, `--as-of 2026-07-31`) and ran the **same current code**
over the old and new priority data, so the only variable is the parser.

**What the parser fix changed in the data:**

| | broken parser | fixed parser |
|---|---|---|
| `has_explicit_priority` | **1** / 774 | **235** / 774 |
| `is_low_priority` | 770 / 774 (99.5%) | 759 / 774 (98.1%) |
| tiers | low 753, backlog 16, unspecified 4, medium 1 | low 679, **medium 69**, backlog 11, **high 11**, unspecified 4 |

Exactly **11 items** flipped out of low-priority — all 11 the `[Pri] High` set,
including `R7504f9506a76` *"Editor: Post contains local changes even when the
user doesn't…"* and `R02be18e81616` *"Preview Out-Of-Date if Save is In
Progress"*, both squarely inside the drafting need.

**What it changed in the output: nothing.**

| need | verdict, broken parser | verdict, fixed parser |
|---|---|---|
| Dependable account and self-hosted access | IGNORED | IGNORED |
| Lossless drafting and publishing | IGNORED | IGNORED |
| Recoverable media uploads | UNDER-PRIORITIZED | UNDER-PRIORITIZED |
| Flexible mobile formatting and customization | UNDER-PRIORITIZED | UNDER-PRIORITIZED |
| Unambiguous multi-site management | UNDER-PRIORITIZED | UNDER-PRIORITIZED |

Cause: none of the five *matched* roadmap items is among the 11 that flipped.
The match is chosen by embedding retrieval, and those 11 were not retrieved.

**Say this plainly rather than burying it.** It cuts both ways and both halves
are worth volunteering:

- *Good:* our published verdicts were **not** resting on the parser bug. The
  headline survives a fix that could have moved it.
- *Honest:* the fix therefore does **not** rescue UNDER-PRIORITIZED from being
  near-vacuous. 98.1% of the roadmap still qualifies, because only **18 of 774**
  items carry a milestone at all, so `"no committed release milestone"` fires on
  98.2% regardless of how well we read labels. That is why the fix ships
  alongside `priority_reason_diagnostics` rather than as a claimed win.

**One real gain in claim quality.** Before the fix all five matched items read
as having no stated priority. Now two of five cite the maintainers' own label:
`R1db2c9bdadde` is `[Pri] Low` (rank 1's match) and `Rfd5be6fa4e1a` is
`[Pri] Medium` (rank 4's match). So rank 4's UNDER-PRIORITIZED is no longer us
inferring parking from a missing milestone — the maintainers labelled it
Medium and never scheduled it. That is a materially stronger sentence even
though the verdict string did not change.

**Also settled:** *"Flexible mobile formatting and customization"* — which an
audit reported as existing in no artifact on disk — **is real**, at rank 4 on
the current code. The deck's table was stale, not fabricated.

Artifacts live in `out/wordpress-repri` and `out/wordpress-oldpri` on the
ingest machine and are **not committed** (licence boundary). Reproduce with
`python -m src.ingest … --github-fixture data/processed/wordpress-open/github_raw.json --offline`.

## Blocked / need from others

**Both prior items resolved.** Block B's naming fix (`79b2bdf`) and off-target
guard (`3919f31`) landed; Block E has real-artifact access and has since filed
REQ-E-01 through E-05 from it, two of which (E-01, E-03) are independently
replicated findings already fixed on `main`.

- **Block D**: `examples/demo/**` regeneration — **RESOLVED** at `4cb8e54`.
  Ten merge-train cycles were blocked on it. The reason it kept failing was
  ordering: regenerating *before* merging is wasted, because every later `src/`
  change re-stales the pinned contract hash. The regen has to be the **last**
  code-touching step in a batch.

## 📎 Scale appendix — PPSSPP measured on current code (2026-08-01)

We held the full 288,065-row corpus (395 apps) and had only ever processed
WordPress. PPSSPP is the locked scale appendix, so it was ingested from data we
already hold. **No new data was downloaded and none was generated.**

```
python -m src.ingest --app ppsspp --reviews-csv data/raw/app_reviews.parquet \
  --github-state open --out-dir data/processed/ppsspp-open --as-of 2026-08-01T00:00:00Z
python -m src.run analyze --input-dir data/processed/ppsspp-open --out-dir out/ppsspp \
  --embedding hashing --mode exploratory_snapshot --as-of 2026-08-01T00:00:00Z
```

| | PPSSPP | WordPress (canonical) |
|---|---|---|
| reviews → signals | 9,771 → **8,316** (1,455 dupes) | 3,200 → 2,974 |
| roadmap items | **1,322** | 774 |
| praise filtered | 4,995 (60%) | 1,407 (47%) |
| needs / gaps | **1 / 1** (IGNORED) | 5 / 5 (2 IGNORED, 3 UNDER-PRIORITIZED) |

Signal counts reproduce arsengspeyan's independently published 9,771 → 8,316 on
the same corpus, which is a free external check on our ingest.

### The measured result, and it updates REQ-C-02

`REQ-C-02` recorded PPSSPP producing **15 needs, 14 of them junk** (`Reliable psp`,
`Reliable hai`, `Reliable its`). On current code that is no longer true, and the
change is worth stating precisely:

- **The naming gate works.** Zero junk titles now ship. Block B's
  `is_unnameable_cluster` suppresses exactly the rows REQ-C-02 complained about.
- **The domain table still does not transfer.** Of 41 real clusters (n≥5),
  **25 (61%) are dropped as unnameable** because `_OFFLINE_DOMAINS` is a
  WordPress vocabulary and PPSSPP users write about games, emulators, ROMs and
  savestates. Largest casualties: n=322, n=152, n=132, n=106.

So the failure mode moved from *fabricating junk* to *honestly declining* — a
real improvement, and the correct behaviour when the vocabulary is absent. The
coverage gap is unchanged and remains REQ-C-02's business.

Fair caveat against over-claiming the loss: several dropped clusters are
genuinely low-information in any vocabulary (`waste, awesome, games, hai` /
`game, play, plz, some`). The 61% is an upper bound on what a better domain
table would recover, not a promise.

### What to say if a judge asks "does this generalize?"

> *We ran the unchanged pipeline on a second app, 2.8× the signals. The verdict
> machinery, ID grounding and quote verification all held. What did not transfer
> is the **offline** need-naming table, which is WordPress-specific — so 61% of
> PPSSPP's clusters were declined rather than named. We know because we measured
> it, it is tracked in REQ-C-02, and the offline path is a credential-free
> fallback, not the designed path.*

Do not present PPSSPP as a second success story. It is a scale **and honesty**
appendix: the machinery generalizes, the offline vocabulary does not.
