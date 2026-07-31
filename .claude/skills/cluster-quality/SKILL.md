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
| **Pairwise centroid cosine** between needs | Anything >0.9 is the same concept wearing two names |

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
- no two need centroids above ~0.9 cosine
- noise fraction is non-zero but not dominant
- ≥5 distinct top needs available for ranking
- every title reads as a job a person is trying to get done
