# Clean-room integration backlog: final 12-hour sprint

This plan converts the latest competitor audit into four collision-safe lanes: one lead and three
members. It prioritizes demonstrable truth over feature count.

## Non-negotiable guardrails

1. Do not copy competitor code, prompts, `CLAUDE.md` text, CSS/HTML, components, raw reviews, issue
   dumps, caches, output JSON, defense prose, scores, weights, thresholds, or screenshots.
2. Both competitor repositories are unlicensed; the shared review dataset reports an unknown
   license. Reimplement only abstract patterns from Firecode's own requirements and tests.
3. Never weaken canonical IDs, exact quote verification, fail-closed behavior, manifest hashing,
   restricted-data boundaries, synthetic/real separation, or uncalibrated-score language.
4. A missing model, verifier, input, release fact, or artifact is a visible failure or
   `REVIEW_REQUIRED`; it can never become a business verdict.
5. Do not choose thresholds, cluster parameters, merges, exclusions, or fallback topics after seeing
   which setting improves the headline list.
6. Do not commit real review text or processed real evidence while redistribution rights remain
   unresolved.
7. Only the lead merges `main`. Members change only owned files, push their own branches, do not
   delete another member's work, and file a contract request for cross-owner changes.

## Four-person ownership

| Person | Branch/lane | Exclusive writes for this sprint | Must not edit |
|---|---|---|---|
| **Lead / architect** | `main` integration | `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, lead-owned tests, verdict/score policy, merge order, release approval | Member-owned implementation before review |
| **Member 1 / need quality** | `block-b` | `src/needs.py`, `src/embedding.py`, need/embedding tests | App, runner, verifier, lead config/gates, general docs |
| **Member 2 / proof and runtime** | `block-d` | `src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `examples/**`, allowed tests, and exact block-d docs listed in root `CLAUDE.md` | Need extraction, lead thresholds/confidence, general docs |
| **Member 3 / labels and narrative** | `block-e` | `eval/*.json` label data, general `docs/**`, `README.md`, `PLAN.md`; no Python | Every `.py` file and another lane's assigned docs |

No competitor-adoption task needs a `block-a` code change. Use the existing ingest command for
all-state data. If new ingest/schema fields become necessary, file `docs/contracts/REQ-block-a-*.md`
and let the lead route it.

## Already complete on current Firecode

Do not rebuild these items:

- canonical evidence IDs and exact quote verification
- verification-gated Streamlit quotes with no full-source fallback
- safe native rendering for external evidence in the proof view
- fail-closed verification and optional critic boundaries
- run manifests with source scope, hashes, backend choices, limitations, code version, requested
  embedding, and observed LLM outcome
- real synthetic-demo regeneration through the pipeline rather than file copying
- explicit synthetic versus restricted-real separation
- uncalibrated evidence-score language when labels are absent
- score arithmetic, original-space cohesion, counterevidence, weakest assumption, and verdict flip
  margin
- corrected clustering config, embedding model resolution, LLM token budget, and backend-sensitivity
  disclosure
- symmetric protection that prevents an LLM adjudicator from creating `MISUNDERSTOOD` after the
  framing gate rejects it
- block-d slide corrections for the current framing mechanism, backend sensitivity, and the rejected
  LLM-produced WordPress verdicts

Competitor reviews justify making these visible and consistency-checked, not replacing them.

## P0: finish before the demo freeze

### P0.1 Pin one release story and reconcile every judge-facing fact

- **Owners:** Member 3 fixes general narrative; Member 2 owns block-d defense/slides files and
  generation/checking; Lead approves.
- **Why now:** three real-run stories coexist: hashing/offline, sentence-transformer deterministic,
  and flash-lite LLM. They produce different need counts and verdicts. AI pre-review rejected two of
  the LLM run's three `MISUNDERSTOOD` results. Block-d repaired its slides, but no single real packet
  is the canonical release. Arsen's defense sheet shows how fast handwritten facts drift.
- **Work:** Lead pins one backend/config/as-of/model outcome and artifact packet. Generate or
  fail-closed check walkthrough, top-gap table, why #1, score arithmetic,
  verdict boundary, counterevidence, weakest assumption, missed-gap response, scope/time limitation,
  and model outcome against the exact frozen manifest and ranked artifact.
- **Acceptance:**
  - every rank, verdict, count, issue state, score, backend, and model statement resolves from the
    selected artifact
  - artifact hash, producer commit, and as-of time appear in the packet
  - stale or contradictory prose fails the check
  - no "shipped" claim exists without release evidence and temporal ordering
  - no uncalibrated score is called a probability
  - no restricted quote enters public docs
- the packet never combines counts or verdicts from different real runs
- **Lead gate:** BLOCK any slide or defense fact that cannot be reproduced from the release packet.

### P0.2 Disclose filters, coverage, and time at the first screen

- **Owners:** Member 2 renders and records runtime fields; Lead owns any config-policy change;
  Member 3 writes the concise explanation.
- **Starting point:** proof quotes are now verification-gated. Preserve that fix.
- **Work:** Show run mode, evidence and roadmap windows, source counts, dropped praise signals,
  unnameable clusters, percentage of signals cited by any need, requested/observed model path,
  embedding, calibration status, and current-snapshot versus historical interpretation. Keep
  canonical rank and add a compact full-inventory view below the headline set.
- **Acceptance:**
  - the measured 1,407 praise drops, three unnameable drops, and 30.6% cited coverage are visible for
    the measured run, or current regenerated values replace them
  - filters never alter counts silently
  - filtered views preserve serialized canonical rank
  - missing verification still hides quotes
  - synthetic/private mode and temporal interpretation remain prominent
  - malicious source Markdown/HTML cannot create active unsafe content
  - keyboard, mobile, contrast, links, error states, and fresh-browser checks pass
- **Lead gate:** BLOCK if a judge can mistake filtered support for full-corpus support.

### P0.3 Make need and support claims match their evidence

- **Owner:** Member 1 for need fields; Member 2 for runner/filter disclosure; Lead reviews semantics.
- **Why now:** current JTBD statements come from an eight-domain template. Measured examples contain
  zero cited signals supporting the displayed job phrase. One gap cites 389 signals while only 42
  mention the claimed lost-work symptom.
- **Work:** Move product-specific rejection after optional extraction so an off-domain cluster can
  reach Gemini. Apply rejection before the `max_needs` cap, persist dropped cluster IDs/aspects/
  reasons, and never add PPSSPP words to `_OFFLINE_DOMAINS`. Separate cluster membership, direct
  symptom support, and inferred job. Remove or label a JTBD statement when its cited evidence does
  not support it. Emit direct-support count/IDs and total cluster count separately. Treat the
  `Reliable ` title rejection as an explicit measured filter; Member 2 must not hide it in
  `src/run.py`, and the Lead must approve any config change.
- **Acceptance:**
  - every displayed `n` states whether it means cluster membership or direct claim support
  - each JTBD has measurable cited support or an explicit hypothesis label
  - no fixed domain phrase is presented as corpus inference when support is zero
  - tests cover mixed-topic clusters, unsupported jobs, direct-support subsets, and generic titles
  - a fake-extractor/off-domain test proves rejected vocabulary does not bypass the model path
  - filter counts and configuration/contract identity enter the manifest
- **Lead gate:** BLOCK a need card whose main claim is contradicted by its own support count.

### P0.4 Repair or narrow roadmap verdict semantics

- **Owners:** Lead decides policy/wording; Member 2 runs existing pipeline paths and presents scope;
  Member 3 updates limitations.
- **Why now:** the open-only run marks 770 of 774 roadmap records low priority. Closed and shipped
  work is invisible, so `UNDER-PRIORITIZED` carries little information. Reviews end in 2017 while
  98.6% of roadmap records were created later.
- **Work:** If a GitHub token is available, run the existing exhaustive all-state ingest at a pinned
  as-of time and regenerate. Distinguish current public coverage from historical response. If the
  all-state result cannot be acquired, narrow the presented verdict language instead of implying
  priority or historical neglect. Preserve the new rule that blocks adjudicator-created
  `MISUNDERSTOOD`. Repair or explicitly disclose the remaining deterministic false positive where
  generic terms such as `cannot/find/option/button` satisfy the symptom-majority gate for an
  unrelated roadmap item. Prefer a domain-bearing-term requirement tested on held-out controls over
  a stoplist tuned to current headlines.
- **Acceptance:**
  - roadmap state distribution and time relation are printed
  - open-only mode cannot claim shipped history or team priority
  - current-snapshot and historical questions have different labels/limitations
  - `COVERED` positive controls and gate sensitivity are demonstrated
  - no public issue state becomes a claim about private intent
  - unrelated generic-UI vocabulary cannot create `MISUNDERSTOOD` on the reviewed regression case
- **Lead gate:** BLOCK `UNDER-PRIORITIZED` as a strong conclusion while 99.5% of candidates satisfy
  the same low-priority rule.

### P0.5 Run a clean two-human verdict pilot

- **Owners:** Member 3 prepares the annotation packet; Lead analyzes/adjudicates.
- **Starting point:** the existing 30-pair worklist is a pilot, not calibration. Probability claims
  require at least 100 adjudicated pairs. The committed answer key sits beside the worklist and can
  contaminate anyone who opens the repository directory.
- **Work:** Export only the worklist and instructions into an isolated annotation packet that omits
  the answer key. Record who prepared/held the key. Two humans label independently before
  reconciliation. Preserve originals, agreement, disagreements, and adjudication. Use results for
  verdict error analysis and gate sensitivity, not a reliability curve.
- **Acceptance:**
  - annotators attest they did not inspect the key or headline identity
  - both original label files and rubric version remain preserved
  - agreement and confusion/error analysis are reported
  - covered and absent controls are present
  - the UI remains uncalibrated at 30 labels
  - if the pilot cannot support a gate change, defaults remain and the limitation stays visible
- **Lead gate:** BLOCK any calibration/probability claim from the 30-pair pilot.

### P0.6 Recheck out-of-domain need quality

- **Owner:** Member 1
- **Competitor lesson:** Arsen shows recognizable PPSSPP themes, while Firecode's earlier deterministic
  PPSSPP run produced 14/15 junk `Reliable <word>` titles. Current Firecode drops unnameable clusters,
  which prevents fabrication but may reduce recall.
- **Work:** Rerun the latest unchanged need path on the same lawful PPSSPP appendix. Measure
  retained/dropped clusters, namedness, direct support, cohesion, duplicate themes, stability, and
  runtime. Test the LLM path separately if credentials are available. Do not add PPSSPP keywords to
  the WordPress domain table.
- **Acceptance:**
  - no generic token title appears as a need
  - retention, drop counts, and failure reasons are explicit
  - at least two corpora are compared without corpus-specific patches
  - tests cover unnameable, tiny, noisy, and out-of-domain clusters
  - the report may conclude "not ready"; it cannot manufacture a scale win
- **Lead gate:** No generalization claim without the fresh post-fix result.

### P0.7 Freeze, deploy, and gate one release

- **Owner:** Member 2 runs/deploys; Lead approves; Member 3 freezes matching narrative.
- **Work:** After all accepted merges, regenerate the licensed synthetic release and private real
  packet with pinned `--as-of`. Keep deterministic and LLM paths separate. Record observed model
  calls, cache hits, code/config/contract/input hashes, filters, counts, and limitations. Fix the
  current provenance defect where the demo names a producer commit that predates the regeneration
  code. Treat cache-only model runs as cache-backed, not `requested_but_no_calls`. Complete the UI's
  own skill contract: always-visible full inventory, diagnostic fields, safe state rendering,
  no-manifest fail-closed mode, and an app test. Deploy the exact reviewed commit and retain an
  offline backup. Close `REQ-main-5` by regenerating after the lead's latest `src/gaps.py` change;
  never weaken the stale-artifact check to make the old fixture pass.
- **Acceptance:**
  - the committed synthetic artifact producer commit matches the final release commit
  - every top gap passes quote verification and rank arithmetic reproduction
  - synthetic and private real artifacts cannot be confused
  - no restricted review text is staged or publicly served
  - public URL opens in a clean browser and shows matching commit/artifact identity
  - no `.git`, environment, raw corpus, private artifact, or filesystem path is served
  - tests, Ruff, compilation, deterministic regeneration, UI smoke tests, and link checks pass
  - `release-evidence` passes on the explicit artifact directory
  - one independent `artifact-red-team` pass returns GO
- **Lead gate:** Any change to ranking, evidence, schema, score language, scope, or UI invalidates old
  screenshots and both gate results.

## P1: only after every P0 gate is green

### P1.1 Density-clustering comparison

- **Owner:** Member 1; Lead changes config only after evidence.
- Implement an independent optional seeded UMAP/HDBSCAN backend through Firecode's embedder contract.
- Preserve noise/outlier values and original-space cohesion.
- Compare with MiniBatchKMeans on WordPress, PPSSPP, synthetic edge cases, multiple seeds, and a
  preregistered parameter neighborhood.
- Report cluster/noise sizes, retention, stability, cohesion, runtime, top-k overlap, and verified
  support quality. Do not optimize the displayed top five.

### P1.2 Content-addressed stage resume and timing

- **Owner:** Member 2
- Add stage time and cache-hit/miss status only when resumed output validates input, ordering, config,
  model/embedder, prompt/contract, schema, code, and as-of hashes.
- Missing prerequisites or invalid stage names fail loudly. Model failure never becomes a verdict.

### P1.3 Roadmap lifecycle truth

- **Lead:** verdict policy; **Member 2:** presentation. File an ingest contract request if new fields
  are required.
- Represent open, closed-fixed, closed-not-planned, duplicate, linked pull request, merged, released,
  milestone/project membership, and unknown separately.
- Require semantic scope match and temporal ordering before saying a need persisted after shipment.

### P1.4 Diverse evidence sampling

- **Owner:** Member 1
- Select medoid, severe, recent, supported, and semantically diverse examples plus a counterexample.
  Reject longest-text-only sampling. Record which IDs reached a model and verify returned IDs/spans.

### P1.5 Semantic full-inventory challenge mode

- **Owner:** Member 2
- Search the full inventory with the same versioned retrieval contract, not ad-hoc token overlap.
  Show canonical rank, nearest need, roadmap evidence, score inputs, and measured recall miss. Never
  improvise a result for a judge suggestion.

### P1.6 Software and data provenance

- **Owner:** Member 3 proposes; Lead decides.
- Add a software license, lock/SBOM evidence, source revisions, retrieval times, dataset-use
  decision, model/prompt versions, and release manifest. Software licensing never grants review-data
  redistribution rights.

## Explicit rejects from competitor review

- No verdict-derived, model-written, or fixed "confidence" percentage.
- No closed-milestone-equals-shipped shortcut.
- No LLM/service failure converted into `UNDER-PRIORITIZED`.
- No hard-coded product topics, cluster IDs, exclusions, or rank sentences.
- No fabricated evidence, generic issue metadata, or existence-only verification.
- No positional/colliding IDs or prompt-prefix cache key.
- No filtered-array rank.
- No longest-only evidence sampling.
- No repo-root HTTP server.
- No disconnected critic that adds prose without changing validation status.
- No handwritten defense table that can drift from the artifact.
- No competitor data, output, code, prompts, components, styles, or prose.

## Skill and agent routing

The competitor repositories contain no Claude/Codex skill packages or subagent definitions. Their
`CLAUDE.md` files are stale guidance, not importable assets. Firecode already has the necessary
specialists; duplicate agents would increase context and collision cost.

| Need | Existing skill/agent |
|---|---|
| Branch and ownership safety | `parallel-git-protocol` |
| Smallest safe specialist | `firecode-agent-routing` |
| Need quality / clustering | `needs-scientist` with `cluster-quality` and `latent-need-method` |
| Proof UI | `demo-ui` and `evidence-contract` |
| Pipeline freeze | `pipeline-ops` |
| Human verdict pilot | `labeling-protocol`; Lead uses `gap-verdict-calibration` for policy |
| Defense rehearsal | `defense-drill` after artifacts freeze |
| Release gate | `release-evidence` |
| Final independent attack | one `artifact-red-team` pass |

Do not run `evidence-auditor` and `judge-simulator` over the same full artifact when
`artifact-red-team` covers both. Do not create a new agent unless a bounded recurring task is absent
from this catalog.

## Merge order

1. Lead freezes the latest base SHA and artifact contract.
2. Member 1 handles P0.3 and P0.6 while Member 2 handles P0.1/P0.2 and Member 3 starts P0.5.
3. Lead decides P0.4 scope and policy using the all-state result or narrower wording.
4. Lead reviews each branch for ownership and acceptance evidence, then integrates one at a time.
5. Member 2 regenerates and deploys the final artifact; Member 3 freezes matching narrative.
6. Run the release gate, then one independent red-team pass. Fix blockers by owner and rerun both.
7. Start P1 only if the release remains green and time remains.

The product wins by proving every displayed claim quickly. A larger feature list with stale or
unsupported evidence would make it weaker.
