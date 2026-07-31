# Cluster cohesion audit — is the headline need an over-merged umbrella?

**2026-08-01, block-e.** The last open question from the headline-gap red-team
(`docs/HEADLINE_GAP_REDTEAM.md`). Diagnostics per `.claude/skills/cluster-quality`.

The concern: `Ge8ce84f342e3` cites **398 signals — 13.4% of the corpus** — and its
`merged_need_count` is **10** (next largest is 4). It is an umbrella by
construction. Merging is the *correct fix* for over-fragmentation, but only if the
ten merged clusters were genuinely one concept.

## Verdict: the merge was defensible. One real caveat to disclose.

### 1. Cohesion is normal — the biggest cluster is not the loosest

Cosine of each signal to its own need centroid:

| need | n | mean | median | p10 | min |
|---|---|---|---|---|---|
| **Lossless drafting and publishing** | **398** | **0.806** | 0.814 | 0.736 | 0.587 |
| Recoverable media uploads | 160 | 0.800 | 0.819 | 0.680 | 0.590 |
| Dependable account and self-hosted access | 139 | 0.822 | 0.835 | 0.759 | 0.668 |
| Unambiguous multi-site management | 119 | 0.793 | 0.806 | 0.707 | 0.625 |
| Responsive, crash-free mobile work | 116 | 0.772 | 0.777 | 0.705 | 0.631 |
| Actionable engagement notifications | 40 | 0.856 | 0.861 | 0.797 | 0.745 |

The 398-signal cluster sits **mid-range** (0.806) in a band of 0.772–0.856. If
merging ten clusters had glued unrelated things together, this would be the
loosest cluster of the six. It isn't — it is tighter than two smaller ones.

### 2. It does not split into sub-themes

Sub-clustering the 398 and scoring silhouette (cosine):

| k | silhouette | sizes |
|---|---|---|
| **2** | **0.101** | 237 / 161 |
| 3 | 0.073 | 154 / 122 / 122 |
| 4 | 0.068 | 141 / 123 / 93 / 41 |
| 7 | 0.080 | 97 / 66 / 60 / 49 / 43 / 43 / 40 |

Best is **0.101** — inside the *"weak sub-structure, typical of short-text
corpora"* band the skill describes, well below the **>0.15** that would indicate
genuine sub-themes wrongly merged. There is no clean seam to cut along.

### 3. ⚠️ The pairwise-centroid alarm is a false alarm — and this matters

`cluster-quality`'s health definition says *"no two need centroids above ~0.9
cosine"* and *"anything >0.9 is the same concept wearing two names."* Measured:

| pair | cosine |
|---|---|
| Lossless drafting ↔ Unambiguous multi-site | **0.957** |
| Lossless drafting ↔ Recoverable media uploads | 0.942 |
| Unambiguous multi-site ↔ Actionable notifications | 0.936 |
| Lossless drafting ↔ Responsive crash-free | 0.934 |
| Lossless drafting ↔ Actionable notifications | 0.928 |

**Five pairs breach the stated threshold.** Read literally, the run is broken.

It isn't. Control — random **disjoint** subsets of the corpus at the same six
sizes, which are definitionally *not* the same concept, 12 trials:

| | pairwise centroid cosine |
|---|---|
| random disjoint subsets | mean **0.993**, median 0.994, **min 0.979**, 100% above 0.90 |
| our real needs | 0.928 – **0.957** |
| two random *individual* reviews | mean **0.573**, p95 0.740 |

Every real need pair is **below the random baseline's minimum**. Averaging 100+
short embeddings pulls every centroid toward the corpus mean — individual reviews
sit at 0.573, their averages at 0.99 — so a high absolute cosine between centroids
carries no information. The meaningful statistic is **separation relative to
chance**, and by that measure the needs are healthier than the raw number
suggests, not worse.

This is worth knowing defensively: anyone who computes pairwise centroid cosine —
a judge, a red-teamer, or the skill's own checklist — will see 0.95 and think
"duplicate needs." The answer is the control row above. Raised as `REQ-E-09`,
since the criterion as written would condemn a healthy run.

### 4. The one genuine caveat: not all 398 signals are equally on-point

The k=2 split is weak statistically but its vocabulary is asymmetric:

- **sub1 (n=237)** — `draft, error, app, post, update, blog, article, won, publish`
  → the actual theme: drafts and publishing failing.
- **sub0 (n=161)** — `app, like, add, good, post, just, read, posts, option, edit`
  → reads like general feedback and feature requests, not draft-loss reports.

Silhouette says this is not a clean two-need split, and the need's own aspects
(`post, posts, doesn't, publish, edit`) and negative share (66.6%) are consistent
with one dissatisfaction theme. But **"398 signals" is a cluster size, not a count
of 398 crisp draft-loss reports**, and roughly 40% of them sit in the vaguer half.

So the honest framing is: *"the cluster holds 398 signals; the core draft/publish
failure vocabulary concentrates in about 237 of them, and we can show you that
split."* That is stronger than defending all 398 as equally probative and being
walked through a weak one.

None of this touches the verdict — the 398 quotes all verify exactly
(`docs/EVIDENCE_TRACE_AUDIT.md`) and the MISUNDERSTOOD determination rests on
roadmap coverage, not cluster size.

## Corpus-level health, for completeness

| skill criterion | measured | status |
|---|---|---|
| distinct titles ≈ number of needs | **6 / 6** | ✅ |
| ≥5 distinct top needs for ranking | 6 | ✅ |
| no two centroids >0.9 | 5 pairs breach — but below random baseline | ⚠️ see §3 |
| noise non-zero, not dominant | 1,407 praise signals filtered, 2 clusters dropped unnameable | ✅ |
| titles read as jobs | mixed — titles are categories, `jtbd_statement` carries the job | ⚠️ |

Last row is a pre-existing observation rather than a finding: *"Lossless drafting
and publishing"* is a category by the skill's own test; the job phrasing lives in
`jtbd_statement`. Present the JTBD, not the title, when asked what the need is.

## Limits

- Centroids recomputed from supporting-signal embeddings, not read from the
  clustering step's internal state — so these are *my* centroids of the shipped
  membership, which is the right object for "are the shipped needs distinct" but
  not necessarily identical to what the clusterer used.
- Silhouette via KMeans, not HDBSCAN; the pipeline's own clusterer may partition
  differently. KMeans is the right tool for "does a clean split exist at all".
- One need audited in depth; the other five only for the cohesion and centroid
  tables.
