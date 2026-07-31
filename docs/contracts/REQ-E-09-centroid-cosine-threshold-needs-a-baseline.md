# REQ-E-09 — the ">0.9 centroid cosine" health criterion would condemn a healthy run

**Raised by:** Block E · **To:** lead (`.claude/skills/cluster-quality/SKILL.md`)
**Severity:** medium — no code is wrong; the *checklist* is, and it points the wrong way
**Evidence:** `docs/CLUSTER_COHESION_AUDIT.md` §3

## The criterion as written

`cluster-quality` lists, under diagnostics:

> | **Pairwise centroid cosine** between needs | Anything >0.9 is the same concept wearing two names |

and under "Definition of healthy":

> - no two need centroids above ~0.9 cosine

## Measured on the real run — it fails, and the failure is meaningless

Five of fifteen need pairs breach it, max **0.957**. Read literally, the shipped
run has duplicate needs and should be re-tuned.

Control, 12 trials, random **disjoint** subsets of the corpus at the same six need
sizes — groups that are definitionally *not* the same concept:

| | pairwise centroid cosine |
|---|---|
| **random disjoint subsets** | mean **0.993**, median 0.994, **min 0.979** — **100%** above 0.90 |
| **our real needs** | 0.928 – 0.957 |
| two random **individual** reviews | mean **0.573**, p95 0.740 |

Every real pair sits **below the random baseline's minimum**. The threshold is not
merely too tight — it is unreachable: on this corpus *no* partition into
100+-member groups can satisfy it, including a deliberately meaningless one.

## Why

Averaging many short embeddings pulls each centroid toward the corpus mean.
Individual reviews sit at 0.573 mutual cosine; their 100+-member averages sit at
0.99. The skill already notes this pressure — *"short text is genuinely harder to
cluster… cosine similarities compress into a narrow band"* — and then applies an
absolute threshold anyway, to *averaged* vectors where the compression is
strongest.

## Why it matters beyond tidiness

1. **It would send someone tuning a healthy run.** The prescribed cure for >0.9 is
   "merge by centroid cosine" and "raise `min_cluster_size`" — i.e. merge six
   genuinely distinct needs into fewer, destroying the ≥5-distinct-needs criterion
   two lines below it. The checklist contradicts itself on this corpus.
2. **It is a live red-team vector.** Anyone who runs this check — a judge, the
   `artifact-red-team` agent, a competitor reviewing us — gets 0.957 and a
   documented rule saying that means duplicates. Without the baseline row we have
   no answer. With it, the answer is one table.

## Requested

Replace the absolute threshold with a **relative** one:

> **Pairwise centroid cosine, compared against random disjoint subsets of the same
> sizes.** Absolute values are uninformative for averaged short-text centroids —
> random unrelated groups of 100+ reviews reach 0.99 on this corpus. Compute the
> random baseline, then check that real need pairs sit *below* it. If real pairs
> are at or above the random floor, the needs are not distinguishable; if they are
> below it, they are separated more than chance.

Two supporting suggestions:

- **Prefer a distinctness measure that does not average away the signal** —
  nearest-neighbour or medoid distance between clusters, or c-TF-IDF vocabulary
  overlap, both of which stay informative on short text. Vocabulary overlap is
  already used elsewhere in this project (the framing probes), so it is familiar.
- **Record the baseline in the run**, so the comparison is available from the
  artifact rather than requiring this audit to be repeated. One extra pass over
  embeddings already in memory.

## Not a defect in the code

`src/needs.py` is not doing anything wrong here, and nothing shipped needs
changing on account of this. The merge that produced the 398-signal need is
independently defensible: mid-range cohesion (0.806 in a 0.772–0.856 band) and no
clean sub-split (best silhouette 0.101, below the skill's own 0.15 bar). This is a
documentation fix in `.claude/`, which is outside block-e's lane.


---

## Also for block-d — the defender needs this answer, not just the fix

Whatever happens to the skill text, someone has to be able to answer this **live**.
The prepared answer is now in `docs/DEFENSE_DRILL_RESULTS.md`'s trap table (block-e's
file). `docs/DEFENSE_PLAYBOOK.md` is block-d's and does not mention it.

This attack is unusually dangerous because **it quotes our own documentation back at
us**: the challenger does not need to know clustering, only to read
`cluster-quality`'s "anything >0.9 is the same concept wearing two names" and then
compute one number. Without the random-baseline control it looks like we shipped six
needs that are really two or three.

The whole answer is three rows — real pairs 0.928–0.957, random disjoint subsets
0.993, individual reviews 0.573 — and the observation that averaging short
embeddings makes the absolute figure meaningless. Worth having in the playbook in
whatever form block-d prefers.
