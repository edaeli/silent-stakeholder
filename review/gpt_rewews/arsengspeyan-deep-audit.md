# Deep audit: `arsengspeyan/Silent-Stakeholder`

## Executive verdict

At [`812821e`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/812821e60d2a4c4ae1629f888c9de42e78364e8a),
Arsen has the strongest competitor clustering story and the clearest compact static viewer. The
latest defense sheet is also a useful presentation pattern. It is still a prototype, not a reliable
evaluation system: verdicts overclaim roadmap lifecycle evidence, confidence is circular and
uncalibrated, top results contain hand-authored merge/exclusion rules, artifacts and defense prose
already disagree, and there are no tests, schemas, CI, dependency lock, or license.

Firecode should independently reproduce the good operator and presentation ideas. It should not
copy the source, output, text, styles, weights, thresholds, overrides, or data.

## Immutable scope

- Repository: [`arsengspeyan/Silent-Stakeholder`](https://github.com/arsengspeyan/Silent-Stakeholder)
- Original audited SHA: [`33b5991`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e)
- Intermediate audited SHA: [`357c467`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/357c467dc72dcab8e324fd14ca2641a9a25d00ab)
- Final audited SHA: [`812821e`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/812821e60d2a4c4ae1629f888c9de42e78364e8a)
- New commits: milestone verdicts/review text/defense sheet, two viewer redesigns, then a docs-only
  explanation update
- Current tree: 17 tracked files, 14 commits, no tag, release, test, CI workflow, lockfile, or
  software license
- Execution limit: no credentialed Anthropic/data download run was performed; committed artifact
  invariants and non-network source paths were inspected directly

The public repository has no license. Public visibility is not permission to reuse copyrighted
code, prompts, prose, styles, or output. Recommendations below are technique-level clean-room ideas.

## Current pipeline

1. Pull PPSSPP reviews and GitHub issues/milestones; drop pull requests.
2. Embed reviews with MiniLM, reduce with seeded UMAP, cluster with HDBSCAN, and retain a noise
   population.
3. Give selected cluster reviews to Claude to name a latent need.
4. Embed the need and issues, inspect the five nearest issues, apply roadmap-state rules, and use
   Claude only for one ambiguous branch.
5. Score, apply hard-coded cluster exclusions/merges, choose five headlines, and write `gaps.json`.
6. Serve a static viewer and use a hand-written `DEFENSE.md` for live questions.

The repository claims 9,771 reviews, 4,004 issues, 70 milestones, 23 clusters, 19 published gaps,
and 22% HDBSCAN noise. Those are repository/artifact claims, not an independently reproduced full
run.

## Latest docs-only delta

The final commit changes only `EXPLANATION.md`; implementation, output, viewer, defense, and
requirements have identical blobs to `357c467`. The new explanation is useful as a presentation
pattern because it walks through matching, score arithmetic, merges, output, and file inventory
([latest explanation](https://github.com/arsengspeyan/Silent-Stakeholder/blob/812821e60d2a4c4ae1629f888c9de42e78364e8a/EXPLANATION.md#L198-L327)).

It also repeats the unsupported closed-milestone-equals-shipped claim and documents the hard-coded
merges as if reproducibility made them generalizable. The README still says the pipeline is not
implemented and names score inputs that current code does not use. The latest explanation and the
stale defense table now form a direct documentation contradiction. Firecode should generate or
machine-check stage explanations and defense facts from frozen artifacts.

## Strong ideas to reproduce independently

### 1. Density clustering with explicit noise

The MiniLM -> UMAP -> HDBSCAN path is a genuine methodological advantage over forcing every signal
into a MiniBatchKMeans theme. It exposes material that does not form a dense need instead of
manufacturing a label for every point. Firecode should compare this as an optional backend, with
seed stability, noise share, cluster-size distribution, recall, runtime, and top-k overlap. It must
not become the default merely because one run looks cleaner.

Relevant implementation:
[`cluster.py`](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/cluster.py#L94-L167).

### 2. Cohesion measured in original embedding space

UMAP is a clustering aid, not the right space for an evidence-quality claim. Arsen computes
tightness from the original normalized embeddings. Firecode already adopted an original-space
cohesion feature; retain its limitation: cohesion measures semantic compactness, not whether the
need or verdict is true.

### 3. Observable staged operation

`--refresh`, stage restart, cache messages, and elapsed-time output make a pipeline operable
and explain. Firecode should add this only with content-addressed validity covering inputs, order,
config, embedder/model revision, prompt/contract, schema, code, and as-of time. A stage name without
validated prerequisites must fail loudly.

Relevant implementation:
[`pipeline.py`](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/pipeline.py#L22-L90).

### 4. Compact proof presentation

The latest viewer shows headline gaps, a full below-cut inventory, verdict colors, score components,
review/issue counts, issue links, and review cards. It now escapes most displayed text before
placing it into `innerHTML`, which is materially safer than the previous version
([viewer rendering](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/viewer/index.html#L407-L530)).

Firecode should reproduce the information hierarchy with native safe rendering and its stronger
verified fields: exact quote span, source/date/scope, roadmap lifecycle, score arithmetic,
counterevidence, weakest assumption, and verdict flip margin.

### 5. A short defense artifact

The question-oriented structure in
[`DEFENSE.md`](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/DEFENSE.md)
is useful: walkthrough, why #1, why the score is not higher, verdict distinction, latent need versus
complaint, missed-gap response, formula, and quick numbers. Firecode should generate or validate
this packet from frozen artifacts so every number, rank, scope, and issue state is current.

## Critical correctness findings

### 1. A closed milestone is treated as proof of shipment and persistence

The new rule marks an issue as being in a "closed milestone" whenever its milestone title is not in
the current open-title set. If **any** of the five nearest issues meets that condition, the gap is
automatically `MISUNDERSTOOD`
([rule](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/match.py#L129-L145),
[decision branch](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/match.py#L240-L305)).

That does not prove the claim in its rationale:

- a closed milestone is not necessarily a released build;
- the relevant issue may not have been fixed by the milestone closure;
- a review may predate the closure or release;
- one narrower top-five neighbor can override a better semantic match;
- the current open-title set is not historical lifecycle evidence.

The temporal failure is concrete: the 85 displayed review samples span 2016-10-23 through
2017-05-01, while cited supposed fixes include issues created in 2020-2026. Issue #15469, used by the
black-screen defense, was created in 2022. Those samples cannot prove complaints persisted after
that fix.

Firecode may record milestone/PR/release states as diagnostics, but `MISUNDERSTOOD` requires explicit
semantic mismatch plus supported temporal/release facts.

### 2. System failure still becomes a business verdict

If the ambiguous Claude call fails, the code defaults to `UNDER-PRIORITIZED` with a rationale saying
the model call failed. An unavailable model is not evidence of product priority. The result must be
`REVIEW_REQUIRED`, a failed stage, or a deterministic verdict backed by independent fields.

### 3. "Confidence" restates the conclusion

The score is 35% volume, 20% tightness, and 45% a fixed lookup from the assigned verdict
([weights and map](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/score.py#L30-L48),
[formula](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/score.py#L118-L132)).
The module calls the result calibrated, but there are no independent labels, held-out predictions,
Brier/ECE evidence, or reliability plot. Because nearly half the score is derived from the verdict,
the number partly restates the answer it is supposed to defend.

Keep the visible arithmetic idea. Reject the formula and probability-like percentage language.

### 4. The headline result is curated in code

`EXCLUDED_CLUSTERS` removes `c_19`, and `MERGE_GROUPS` combines exact cluster IDs selected from this
run
([manual rules](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/score.py#L39-L80)).
Those IDs can change after new input, seeds, or clustering. The merges also select the largest
member's need text and the verdict with the greatest hard-coded "gap clarity," rather than rerunning
the inference and evidence contract on the union.

Firecode should use a typed, audited human override ledger only when necessary: before/after stable
IDs, author, reason, evidence, timestamp, input hash, and scope. No hidden dataset-specific constants.

### 5. The two largest headline gaps have no sample review cards

Merged entries union review IDs and issue numbers but do not attach `sample_reviews`
([merge output](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/src/score.py#L153-L235)).
The viewer therefore shows no review text for headline #1 (513 reviews) or #2 (309 reviews), even
though review cards were the headline evidence improvement. IDs alone are not judge-ready proof.

### 6. The defense sheet has already drifted from `gaps.json`

The committed artifact's current #5 is **Game file acquisition**, 207 reviews, 71.4%,
`MISUNDERSTOOD`; black screen is actually #11 at 63.9%. The defense quick table instead says
**Black screen rendering**, 94 reviews, 72.9%, and its prose first labels that item
`UNDER-PRIORITIZED` and then calls the verdict
`MISUNDERSTOOD`
([defense section](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/DEFENSE.md#L58-L65),
[quick table](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/DEFENSE.md#L124-L135)).

It also describes issue #18761 as active/open, while the current artifact records it as closed.
This is direct evidence that manually maintained defense prose is unsafe after result changes.

### 7. Evidence provenance remains incomplete

The latest `gaps.json` now contains sample review text for unmerged gaps, but raw source inputs,
model responses, and most intermediate artifacts are ignored. There is no input revision/license
manifest tying the output to an exact source snapshot, no quote-back verifier, and no independent
support check. Longest-review sampling is still biased toward verbosity rather than representative,
severe, recent, supported, and diverse evidence.

The new committed review text also introduces redistribution/privacy risk without a documented data
license decision.

### 8. IDs and caches are not content-safe

Review IDs are position-derived after sorting; inserting an earlier record can renumber later
evidence. Cluster and model caches do not cover the complete input/execution contract. A successful
cache hit therefore does not prove that the artifact belongs to the current corpus, code, model,
prompt, or schema.

### 9. Viewer safety improved, but the serving boundary remains unsafe

The escape helper covers `&`, `<`, and `>` for most displayed strings, but there is no runtime
schema, controlled numeric fields are interpolated directly, and issue values enter links without
strict validation. More importantly, `make viewer` serves the repository root with Python's basic
HTTP server
([Makefile](https://github.com/arsengspeyan/Silent-Stakeholder/blob/357c467dc72dcab8e324fd14ca2641a9a25d00ab/Makefile#L11-L14)).
That can expose `.git`, environment files, caches, or other repository content to the local network.

### 10. No engineering or evaluation gate

The current tree has no test files, test script, CI workflow, runtime JSON schema, evaluation set,
software license, dependency lock, or release manifest. Compilation or a visually plausible
artifact would not validate the method.

## Clean-room decision

**Adopt independently now:**

- top-five plus full-inventory presentation;
- visible score components beside an explicitly uncalibrated score;
- proof cards and issue links;
- artifact-derived defense questions and quick facts.

**Experiment after release blockers:**

- seeded UMAP/HDBSCAN with noise and original-space cohesion;
- validated stage resume, timing, and cache status;
- diverse medoid/severity/recency evidence sampling.

**Reject:**

- closed milestone -> shipped -> `MISUNDERSTOOD` inference;
- LLM failure -> business verdict;
- verdict-derived confidence and percentage language;
- exact cluster merges/exclusions;
- positional IDs and incomplete cache keys;
- longest-only sampling;
- root-directory HTTP serving;
- literal unlicensed code, prompts, prose, styles, data, or artifacts.

## Firecode-specific acceptance tests for any adaptation

1. No lifecycle claim says "shipped" without a release/merge fact and temporal ordering.
2. A model/service failure cannot increase confidence or produce a presentable verdict.
3. Every displayed quote resolves to the exact frozen signal and passes verification.
4. Filters and headline/full-list views preserve canonical rank.
5. Defense numbers are generated or checked against the exact artifact hash shown in the UI.
6. Optional HDBSCAN reports noise, stability, cohesion, retention, runtime, and top-k overlap across
   at least two corpora and multiple seeds before any default change.
7. Missing or restricted evidence produces an explicit limitation, never an invented substitute.
