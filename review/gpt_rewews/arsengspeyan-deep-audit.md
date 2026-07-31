# Deep audit: `arsengspeyan/Silent-Stakeholder`

## Executive verdict

Arsen is the strongest technical competitor in a quick demo. It has a real semantic density
pipeline, a large PPSSPP story, a complete ranked artifact, visible score arithmetic, and useful
stage controls. It is also a prototype rather than a defensible evaluation system: no tests, no
source snapshot, no quote verification, no manifest, unsafe cache identities, hard-coded result
edits, misleading confidence language, and no software license.

Firecode should clean-room adapt the density-clustering method, original-space cohesion metric,
stage UX, and arithmetic presentation. It should reject the scoring formula, roadmap rules, cache
design, hard-coded edits, and viewer implementation.

## Immutable scope

- Repository: [`arsengspeyan/Silent-Stakeholder`](https://github.com/arsengspeyan/Silent-Stakeholder)
- Audited SHA: [`33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e)
- Tree: `c672bb7efda172460e6d0a7ced73b846ce514c6a`
- Scope: all 16 tracked files, all 10 commits, committed `gaps.json`, viewer, repository metadata,
  compilation/lint/test discovery, CLI boundary behavior, and safe local HTTP exposure checks.
- Repository state: public; two contributors; no license, tags, releases, issues, pull requests,
  workflows, dependency lock, or protected release path.

The public repository has no software license. All recommendations are technique-level clean-room
designs; no source, prompts, styles, or artifact data should be copied.

## What it builds

The pipeline targets PPSSPP and follows this flow:

1. Load reviews from `sealuzh/app_reviews` and ingest PPSSPP issues/milestones, dropping pull
   requests ([ingest](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/ingest.py#L41-L68),
   [GitHub path](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/ingest.py#L123-L180)).
2. Encode substantive reviews with `all-MiniLM-L6-v2`, reduce 384 dimensions to 10 with seeded
   UMAP, and cluster with HDBSCAN ([configuration](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L24-L47),
   [execution](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L94-L145)).
3. Send the 20 longest examples in each cluster to Claude for a short label, latent need, and
   summary ([labeling](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/label.py#L55-L107)).
4. Embed issue text, retrieve five candidate issues, apply state/staleness rules, and ask Claude to
   choose `MISUNDERSTOOD` versus addressed on the ambiguous branch
   ([matching](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/match.py#L204-L292)).
5. Compute a three-term score, apply two manual merge groups plus one exclusion, rank, and emit
   `gaps.json` ([score and overrides](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/score.py#L24-L82)).
6. Present results in a self-contained HTML viewer. A subprocess runner supports `--refresh`,
   `--from`, and per-stage elapsed time ([runner](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/pipeline.py#L22-L90)).

The committed artifact contains 19 ranked gaps and five headline gaps. Internal checks found its
rank order, counts, displayed arithmetic, and headline prefix self-consistent. This verifies the
serialized artifact, not the truth of its source evidence or the calibration of its score. Claims
such as 9,771 reviews, 4,004 issues, 70 milestones, 23 clusters, and 27-second cached runtime cannot
be fully reproduced from the committed repository because its source snapshot and caches are absent.

## Strong ideas to adopt independently

### 1. Real density clustering with explicit noise

This is Arsen's clearest advantage. UMAP makes neighborhood density more usable than raw 384-D
space, HDBSCAN avoids forcing every review into a theme, and the implementation preserves the `-1`
noise population ([cluster assignment](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L120-L145)).

Firecode should implement its already-declared density path and compare it with the current
MiniBatchKMeans baseline across multiple seeds and minimum-cluster settings. Report cluster count,
noise share, membership probability/outlier score, top-k overlap, and evidence coverage. Do not
switch defaults merely because one run looks better.

### 2. Measure cohesion in original embedding space

Arsen computes cluster tightness from pairwise cosine similarity on original embeddings rather than
UMAP coordinates ([tightness](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L150-L167)).
That is the right diagnostic separation: dimensionality reduction helps cluster discovery, while the
original representation measures semantic coherence.

### 3. Resumable and observable stages

`--from`, refresh control, stage boundaries, and timings make failure recovery and a live demo easy
to explain. Firecode should add the ergonomics but require every resumed input to match a complete
content/config/model/prompt/schema manifest. An invalid stage name must fail, not silently skip all
work as Arsen's current runner does.

### 4. Visible arithmetic

The viewer shows each component and the score equation
([viewer](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/viewer/index.html#L263-L278)).
Firecode's score is more principled but harder to read. The UI should expose feature value x weight,
the evidence-score subtotal, the priority proxy, final rank score, constant-feature diagnostics, and
“not a probability” inline.

### 5. Narrow model role

Keeping clustering, retrieval, and arithmetic in code while using a model for language and an
explicitly ambiguous semantic branch is directionally good. Firecode should retain its stricter
schema, source-ID restrictions, quote verification, and downgrade-only critic around that role.

## Critical weaknesses

### 1. The confidence claim is not calibrated

The score is `0.35 * relative volume + 0.20 * tightness + 0.45 * gap clarity`; gap clarity is a
lookup derived from the verdict itself ([formula](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/score.py#L24-L44)).
There is no labeled validation set, out-of-sample evaluation, ECE, Brier score, reliability curve,
or uncertainty interval. Calling the result a percentage or “calibrated” materially overstates it.
Nearly half the number restates the conclusion it is supposed to support.

### 2. Roadmap semantics conflate activity with product truth

All issues are treated as roadmap evidence. Closed items are never active, so a shipped/fixed issue
can make a need look under-prioritized; an open item is mostly judged by update recency. One active
candidate among an unthresholded top five opens the model-verdict branch
([state rules](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/match.py#L102-L131)).
If the model call fails, the failure is converted into a business verdict instead of
`REVIEW_REQUIRED` ([fallback](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/match.py#L250-L273)).

### 3. The published evidence is not independently resolvable

`data/` is ignored, so the exact review text, issue snapshot, cluster memberships, embedding caches,
and model outputs are unavailable ([ignore rules](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/.gitignore#L1-L4)).
`gaps.json` exposes opaque review IDs rather than verified spans or source locators
([artifact evidence](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/gaps.json#L32-L50)).
No manifest records dataset revision, retrieval time, input hash, model revision, prompt hash, code
SHA, or output schema.

### 4. Evidence and cluster IDs are not durable

Review IDs are assigned by enumeration after sorting. Inserting an earlier record renumbers all later
records. HDBSCAN numeric labels are also promoted directly to cluster IDs
([cluster IDs](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L172-L199)).
That makes caches and citations drift between snapshots.

### 5. Caches can mix incompatible runs

Embedding files are reused because a filename exists, without validating input content/order, model
revision, dimensions, code version, or schema
([embedding cache](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/cluster.py#L65-L89)).
Label caches use only the unstable cluster ID
([label cache](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/label.py#L182-L213)).

### 6. Top results were edited for one run

Two merge groups and one exclusion are literal cluster IDs. They were added after duplicate themes
appeared in the headline result ([manual rules](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/score.py#L46-L79)).
Changing data or clustering makes those IDs meaningless. Merged tightness also averages only
within-cluster cohesion and does not test separation between the merged groups.

### 7. Sampling is biased and model I/O is weakly constrained

The 20 longest reviews favor verbosity and duplicates rather than medoids, severity, recency, or
diversity. Source text is inserted into prompts without strong injection boundaries. JSON checks
verify a few fields but not a full runtime schema or all enum/type/cardinality constraints
([validation](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/label.py#L112-L153)).

### 8. Documentation contradicts the executable system

README says the LLM is used only for labeling and scoring uses severity and recency, while matching
also uses Claude and the score contains neither severity nor recency
([README](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/README.md#L18-L30)).
The same README still describes major stages as unimplemented despite the committed pipeline.

### 9. The viewer is unsafe

Generated/source fields are interpolated into `innerHTML` without escaping, allowing DOM injection
([rendering](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/viewer/index.html#L322-L368)).
The documented viewer command serves the repository root
([Makefile](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/Makefile#L11-L14)); a safe local probe exposed `/.git/HEAD` and `.env.example` as HTTP 200.

### 10. There is no engineering or evaluation gate

There are no tests, CI workflows, schemas, pinned/locked dependencies, Python version, gold set,
ablation, quote verifier, or release manifest. Syntax compilation passed; Ruff found three issues;
pytest found no tests. A full credentialed run could not be reproduced from the repository.

## Clean-room decision

**Adopt independently:** UMAP/HDBSCAN option, noise/outlier reporting, original-space cohesion,
validated stage resume/timing, and visible score arithmetic.

**Adapt:** diverse exemplar sampling; roadmap lifecycle diagnostics; a sanitized evidence report;
typed operator override ledger if manual adjudication is necessary; content-addressed cache manifests.

**Reject:** the exact score formula, verdict-to-confidence map, sequential evidence IDs, cluster-ID
caches, closed-means-under-prioritized rule, failure-to-verdict fallback, hard-coded merges/exclusion,
longest-only sampling, root HTTP server, unsafe HTML, and all literal unlicensed material.
