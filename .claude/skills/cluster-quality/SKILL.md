---
name: cluster-quality
description: Diagnosing and fixing degenerate clustering and duplicate/generic latent needs — the "34 needs, 4 distinct titles" failure. Load before changing embeddings, clustering parameters, cluster labelling, or need dedup. Triggers: "cluster", "duplicate needs", "generic title", "HDBSCAN", "embedding", "silhouette", "noise", "min_cluster_size", "dedup", "needs.json".
---

# Cluster quality

The symptom that matters here: **many clusters, few distinct needs.** The last
real run produced 34 needs carrying only ~4 distinct titles. A judge who opens
`needs.json` sees the repetition before they read a word of your method.

## Diagnose before you tune

Print these four numbers first. Changing parameters without them is guesswork.

| Metric | What a bad value tells you |
|---|---|
| Cluster count and **size distribution** | One giant cluster + many tiny ones = `min_cluster_size` wrong for the corpus |
| **Noise fraction** (HDBSCAN label `-1`) | ~0% means noise is being force-assigned; >60% means the space has no density structure |
| **Distinct titles / total needs** | The headline defect. Near 1.0 is healthy; 4/34 is broken |
| **Pairwise centroid cosine** between needs, **vs a random-partition baseline** | Real need pairs must sit *below* the baseline. See the warning directly below — an absolute cutoff here is not usable |

### ⚠️ Never use an absolute centroid-cosine cutoff — always compare to chance

This skill previously said *"anything >0.9 is the same concept wearing two
names."* **That criterion is not usable**, and Block E's control experiment
(`REQ-E-09`, `docs/CLUSTER_COHESION_AUDIT.md`) is why: averaging many short
embeddings pulls every centroid toward the corpus mean, so **groups that are
definitionally unrelated also score high**. An absolute cutoff cannot separate
"duplicate need" from "any two large groups of short reviews."

Worse, it made the checklist self-contradictory: the prescribed cure for >0.9 is
*merge clusters*, which would have destroyed the "≥5 distinct needs" criterion a
few lines below.

**Do this instead.** Build the null distribution, then compare:

1. Partition the corpus into **random disjoint groups of the same sizes** as your
   real needs — groups that are, by construction, not shared concepts.
2. Compute pairwise centroid cosine within that random partition. Repeat ~12×.
3. Real need pairs must sit **below** that baseline. Below chance = separated
   more than chance. At or above it = genuinely indistinguishable.

**Numbers are embedder-dependent — always recompute the baseline for the
embedder you actually shipped.** Measured on the current corpus (6 needs, 15
pairs, `HashingEmbedder`, the shipped backend):

| | pairwise centroid cosine |
|---|---|
| random disjoint partitions, same sizes | mean-of-minima **0.653** |
| **our real needs** | **0.264 – 0.822, mean 0.447** |
| pairs exceeding the old 0.9 cutoff | **0 of 15** |

So on the shipped configuration the run is comfortably separated and the old
cutoff is not breached at all. `REQ-E-09` reports 0.928–0.957 with 5/15
breaching — those figures do **not** reproduce under `HashingEmbedder` with
either average-of-embeddings or embedding-of-concatenation, so they were almost
certainly measured under `sentence-transformers`, whose vectors occupy a much
narrower cone. **Do not quote the 0.957 figure against a hashing run**, and
state the embedder next to any cosine you report.

Prefer measures that do not average the signal away: nearest-neighbour or medoid
distance between clusters, or c-TF-IDF vocabulary overlap. All stay informative
on short text where centroid cosine compresses.

## The two failure modes, which need different fixes

Do not confuse them — they look identical in the output and have opposite cures.

**1. Over-fragmentation.** Genuinely one concept split across many clusters.
*Fix:* merge by centroid cosine similarity before ranking. Raise
`min_cluster_size`.

**2. Under-specified labelling.** Genuinely distinct clusters that receive the
same title, because the title is generated from too little cluster-specific
signal. *Fix:* is in the labelling step, not the clustering. Feed the title
generator the cluster's distinguishing terms — c-TF-IDF terms that are high in
*this* cluster and low elsewhere — not just its most frequent words.

If two clusters keep separate identities but get the same name, you have #2, and
raising `min_cluster_size` will not help.

## Embeddings

Feature hashing cannot produce semantic clusters — it matches surface tokens, so
"can't upload" and "media fails to attach" land far apart. Use a real sentence
embedder (`BAAI/bge-small-en-v1.5`) for quality, and keep the deterministic
fallback working so offline tests and the demo still run.

Reviews here are 1–2 sentences. Short text is genuinely harder to cluster: there
is less signal per document, so cosine similarities compress into a narrow band.
Expect to tune thresholds lower than blog-post defaults, and tune them **on your
own data**, not from a default you read somewhere.

## Noise stays noise

Never force-assign a point to its nearest cluster to make the numbers look
tidier. HDBSCAN's willingness to say "this belongs nowhere" is exactly what stops
you from manufacturing themes out of unrelated reviews — and manufactured themes
are the thing that will not survive a judge reading the evidence trace.

## Titles are jobs, not categories

"Recoverable media uploads" is a category. *"Finish a media upload on an
unreliable connection without losing the post"* is a job. The test: if the title
could be pasted into a bug tracker unchanged, it is a complaint — reframe it.

## Definition of healthy

- distinct titles ≈ number of needs
- need-pair centroid cosine sits **below the random-partition baseline** for the
  embedder you shipped (never an absolute cutoff — see the warning above)
- noise fraction is non-zero but not dominant
- ≥5 distinct top needs available for ranking
- every title reads as a job a person is trying to get done
