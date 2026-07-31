# Prompt for Claude: integrate competitor lessons without copying

Copy the prompt below into the Claude lead session. It is strict about evidence, ownership, and
token use.

You are the Firecode integration lead. We have less than 12 hours. Inspect the refreshed competitor
intelligence, independently verify its important claims, and integrate only changes that make the
current product more defensible and easier to demonstrate.

## Frozen context

- Firecode comparison base: `b2743df3f4be80a99baf344c12d6a55a02c8edb4`
- Arsen competitor: `812821e60d2a4c4ae1629f888c9de42e78364e8a`
- Lilit competitor: `4f35c01f4732147eb20b35596b348bd5de860aa8`
- Review package:
  - `review/gpt_rewews/README.md`
  - `review/gpt_rewews/arsengspeyan-deep-audit.md`
  - `review/gpt_rewews/lilitkarapetyanofficial-deep-audit.md`
  - `review/gpt_rewews/integration-backlog.md`

Fetch `origin/main` first and state the actual base you use. Treat these SHAs and review conclusions
as inputs to verify, not as authority. If Firecode advanced, make a short delta table before work
assignment. Do not reimplement a fix already on current `main`.

## Legal and integrity boundary

Both competitor repositories have no software license. The review dataset has an unknown
redistribution license. Do **not** copy competitor code, prompts, `CLAUDE.md` content, UI/CSS,
components, output JSON, review text, caches, defense prose, screenshots, weights, thresholds, or
hard-coded answers. Reimplement only abstract techniques from Firecode's own requirements and tests.

Never weaken canonical IDs, exact quote verification, fail-closed behavior, manifest hashes,
restricted-data boundaries, synthetic/real separation, or uncalibrated-score language.

## Operating protocol

1. Load `.claude/skills/parallel-git-protocol/SKILL.md` before any write.
2. Load `firecode-agent-routing` before dispatching work.
3. Respect the current root `CLAUDE.md` ownership table. Only the lead merges `main`.
4. Keep competitor inspection and auditors read-only. Do not give auditors expected answers.
5. Do not create a skill or subagent unless the existing catalog lacks a bounded recurring task.
   The competitor repositories contain no reusable skill/subagent packages.
6. Use compact capsules: base SHA, owner, allowed writes, forbidden writes, exact inputs, output,
   acceptance check, and stop condition. Do not paste complete reviews or artifacts into agents.

Use existing specialists:

- Member 1 / `block-b`: `needs-scientist` + `cluster-quality` + `latent-need-method`
- Member 2 / `block-d`: `demo-ui` + `evidence-contract` + `pipeline-ops`
- Member 3 / `block-e`: `labeling-protocol`; use `defense-drill` only after artifact freeze
- Lead: `gap-verdict-calibration` for gate policy
- Final checks: `release-evidence`, then exactly one independent `artifact-red-team` pass

Do not duplicate a full evidence audit with `evidence-auditor` plus `judge-simulator` when
`artifact-red-team` covers both.

## First output: decision matrix

Before implementation, read the four review files and inspect current Firecode. Return a matrix:

`Idea | Current status | ACCEPT / ADAPT / REJECT / DEFER | Evidence | Owner | Files | Acceptance test | Dependency`

Decide at least these items:

1. Artifact-derived defense and slide facts
2. First-screen filter/support/time disclosure
3. Top-five plus full inventory
4. Canonical rank under filters
5. Direct-support count versus cluster size
6. Supported versus templated JTBD statements
7. Current-snapshot versus historical verdict modes
8. Two-human 30-pair verdict pilot
9. Post-fix PPSSPP generalization check
10. Seeded UMAP/HDBSCAN experiment with explicit noise
11. Content-addressed stage resume and timing
12. Roadmap lifecycle diagnostics
13. Diverse evidence sampling
14. Rank/artifact/model-outcome drift tests
15. Semantic full-inventory challenge mode

Mark these **REJECT** unless independent evidence disproves the audit:

- verdict-derived, model-written, or fixed confidence percentages
- closed milestone -> shipped fix -> `MISUNDERSTOOD`
- model/service failure -> business verdict
- hard-coded topics, cluster IDs, exclusions, or rank prose
- fabricated or existence-only evidence verification
- broad substring issue matching
- positional/colliding IDs and prompt-prefix cache keys
- filtered-array rank
- longest-review-only sampling
- repo-root static serving
- disconnected critic prose without validation status
- manually maintained defense facts
- literal competitor material

## Do not redo completed Firecode work

Verify these on current `main`, then mark them complete if still true:

- clustering config names MiniBatchKMeans, the backend actually used
- backend-invariance overclaim is retracted
- sentence-transformer null-model bug is fixed
- LLM output-token budget reaches the provider call
- generic unnameable offline titles are dropped
- score breakdown, cohesion, counterevidence, weakest assumption, and flip margin are emitted
- unlabeled confidence is called an uncalibrated evidence score, not a probability
- the UI loads `verification.json`, hides missing/failed spans, and never falls back to full text
- external evidence is rendered through safe native components
- `python -m src.run demo` regenerates through the real pipeline rather than copying fixtures
- the manifest records code version, requested embedding, and observed LLM calls/failures
- the adjudicator cannot create `MISUNDERSTOOD` after the deterministic framing gate rejects it
- block-d slides describe the current framing mechanism and disclose that two of three LLM-produced
  WordPress `MISUNDERSTOOD` results failed AI pre-review

## Current Firecode blockers to verify first

The latest audit reports these exact gaps. Confirm each against the latest base:

1. Three incompatible real-run stories coexist: hashing/offline, sentence-transformer deterministic,
   and flash-lite LLM. Pin one release backend/config/artifact/narrative.
2. A WordPress-specific domain filter runs before Gemini, so off-domain clusters can be dropped
   before model extraction. PPSSPP still produces 14/15 junk needs.
3. The adjudicator-created `MISUNDERSTOOD` bug is fixed, but generic words such as
   `cannot/find/option/button` can still make the deterministic framing gate match unrelated items.
4. Dropped praise/unnameable counts and 30.6% cited-signal coverage are absent from the judge surface.
5. JTBD templates claim jobs with zero measured support in cited signals.
6. Open-only scope makes 770/774 roadmap records low priority, weakening `UNDER-PRIORITIZED`.
7. Reviews end in 2017 while 98.6% of roadmap items were created later.
8. A gap's `n=389` includes only 42 signals that mention the displayed lost-work symptom.
9. A `Reliable ` title filter lives in `src/run.py` outside config/surface disclosure.
10. No human labels exist. The 30-pair worklist is a pilot, not calibration, and its committed answer
    key can contaminate annotators.
11. Demo `code_version` names a commit before regeneration code existed, and a cache-only LLM run can
    be mislabeled `requested_but_no_calls`.
12. UI work remains: no always-visible full inventory or app test; challenge mode is lexical;
    diagnostic fields are hidden; one artifact state reaches unsafe HTML; missing manifest can hide
    demo provenance.
13. No deployment configuration, URL, or previously assigned deployment owner exists.
14. `REQ-main-5` confirms the checked-in demo's inference-contract hash is stale after the latest
    `src/gaps.py` change. The final artifact/deployment/gate packet is not frozen.

Also record the competitor corrections:

- Arsen's latest commit is docs-only. Its milestone logic, score, merges, stale defense, and missing
  tests/license are unchanged.
- Lilit removed its hard-coded detector, but the committed output still contains that removed path's
  fixed answers. Its new critic is unwired, fabricated evidence remains, and the latest clean build
  fails because a required `counterArgument` field is missing in one fallback object.

## Four-person assignment

There are four people total: one lead and three members. Do not create a fifth implementation lane.

### Lead / architect (`main` only)

- Own `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, lead-owned tests, policy decisions,
  branch review, merge order, and release approval.
- Pin one canonical release backend/configuration and prevent mixed-run narratives.
- Decide whether verdict wording or thresholds change using preserved human labels and controls.
- Repair or disclose the generic-vocabulary framing false positive without tuning a stoplist to the
  desired current headlines.
- Fix manifest producer identity and cache-only LLM accounting in the owner-safe lane or route an
  exact contract request.
- Require all-state roadmap evidence or narrow the open-only claim.
- Do not merge a competitor-inspired feature without acceptance evidence.

### Member 1 / need quality (`block-b`)

- Write only `src/needs.py`, `src/embedding.py`, and owned tests.
- Separate cluster membership from direct support for the displayed symptom/job.
- Move product-specific rejection after optional extraction and before `max_needs`; persist rejected
  cluster IDs, aspects, and reasons.
- Add a fake-extractor/off-domain test proving off-domain clusters reach the model.
- Remove or hypothesis-label JTBD statements with no cited support.
- Emit direct-support IDs/count separately from total cluster count.
- Rerun the latest need path on PPSSPP and report retention, drops, namedness, support, cohesion,
  duplicates, stability, and runtime.
- Do not add PPSSPP keywords or dataset-specific merge/exclusion constants.
- Treat HDBSCAN as a later experiment. If time permits, compare multiple seeds/corpora and report
  noise, retention, stability, runtime, and top-k overlap before any default change.

### Member 2 / proof and runtime (`block-d`)

- Write only the root `CLAUDE.md` block-d paths.
- Preserve the current verification-gated evidence fix and add regression/browser tests.
- Show filters, cited coverage, temporal mode, roadmap scope, requested/observed model outcome, and
  artifact identity at the first screen.
- Preserve canonical rank and add a compact full-inventory view.
- Display existing score breakdown, weakest assumption, filter/rejection counts, and verdict
  stability instead of inventing new diagnostics.
- Add app regression tests, remove the remaining artifact-derived unsafe HTML interpolation, and
  fail closed when `top_gaps.json` exists without a matching manifest.
- Generate or fail-closed check defense/slide facts from the frozen artifact.
- Use the existing all-state ingest result if available; do not edit block-a files.
- Move the `Reliable ` rejection out of hidden behavior only through an owner-safe Lead config
  request; meanwhile disclose it in the manifest/UI.
- After all merges, regenerate one exact synthetic release and one private real packet with pinned
  `--as-of`; explicitly close `REQ-main-5`, then deploy and smoke-test the exact commit.

### Member 3 / labels and narrative (`block-e`)

- Write only `eval/*.json` label data and general docs/README/PLAN allowed by root `CLAUDE.md`; no
  Python.
- Reconcile all general prose with the frozen artifact and observed model outcome.
- Create an isolated annotation packet containing only worklist and instructions. Do not expose the
  committed answer key to annotators.
- Have two humans label the 30-pair pilot independently before reconciliation.
- Preserve original labels, rubric, agreement, disagreements, adjudication, and error analysis.
- Never call 30 labels calibration; the current calibration minimum is 100 adjudicated pairs.
- Keep restricted evidence private and state scope/time/license limitations first.

If a task needs an unowned/frozen file, create the correct `docs/contracts/REQ-*.md` request and
continue in lane. Do not cross ownership.

## Acceptance gates

Before declaring the release ready, require all checks:

1. Every displayed quote is an exact verified span from the frozen record.
2. Every source ID is unique; collisions fail before analysis.
3. Every roadmap title/state/date/link comes from the frozen roadmap artifact.
4. No lifecycle statement says "shipped" without merge/release proof and temporal ordering.
5. A failed model/verifier/input produces failure or `REVIEW_REQUIRED`, never a stronger verdict.
6. Canonical rank is stored and unchanged by filters.
7. Each displayed support count distinguishes cluster membership from direct claim support.
8. JTBD claims have measurable cited support or an explicit hypothesis label.
9. Filter/drop/coverage values are visible and match the manifest.
10. The generic-vocabulary regression cannot create an unrelated `MISUNDERSTOOD`.
11. Defense and slides match the exact artifact hash and fail on stale data.
12. Synthetic and restricted-real modes cannot be confused.
13. Manifest producer commit contains the producing code; cache-only LLM use has an accurate status.
14. No restricted review text or competitor material is staged.
15. Fresh tests, Ruff, compilation, deterministic regeneration, browser smoke checks, and manifest
    arithmetic pass.
16. Public deployment shows the reviewed commit/artifact hash and exposes no repository, secret,
    raw-data, private-artifact, or filesystem path.
17. `release-evidence` passes against the explicit frozen directory.
18. One fresh independent `artifact-red-team` run returns GO. Any later evidence/rank/schema/scope/UI
    change invalidates both gate results.

## Required release bundle

Deliver:

- exact run manifest
- canonical top gaps and full inventory
- matching verification artifact
- licensed synthetic public fixture
- private real packet location/instructions without committed evidence
- generated/checked slide and defense facts
- filter/drop/direct-support coverage report
- isolated two-human pilot labels plus agreement/error analysis, or an explicit incomplete status
- current-snapshot/all-state roadmap scope decision
- post-fix PPSSPP generalization report
- canonical-backend decision and three-run reconciliation
- manifest producer/cache-accounting check
- clean-browser screenshots and deployment smoke result
- PASS/GO outputs tied to the same commit and artifact hash

## Stop conditions

Stop and report a blocker instead of improvising if:

- the active branch does not own a required file
- a competitor idea requires literal copying
- a dataset/license decision is missing
- evidence cannot be verified
- artifact and manifest identities differ
- human labels are insufficient for the proposed claim
- a model/backend silently falls back
- a deployment serves a different commit/artifact
- optional polish would displace an unfinished P0 gate

Lead with the decision matrix, then dispatch only disjoint P0 work. Integrate one owner branch at a
time. The goal is not to contain more features than competitors; it is to make every shown claim
easier to prove and harder to contradict.

Also read `review/animika.md` as an existing internal review. Independently verify its rejection-log,
alternative-explanation, and roadmap-disconfirmation ideas; they directly address Firecode's
current false positives. Disclose two-source corroboration as missing because the real corpus has one
signal source. Defer `review/srbuhi.md`'s arbitrary-app resolver until after the hackathon.
