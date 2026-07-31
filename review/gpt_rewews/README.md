# Competitor intelligence refresh

This folder is the clean-room decision package for the two competitor repositories shared by the
team. It records what changed, what is useful, what must not be copied, and what Claude should ask
each Firecode owner to do next.

## Frozen comparison

| Project | Immutable snapshot | State inspected |
|---|---|---|
| Firecode | [`b2743df`](https://github.com/GEV44/silent-stakeholder/commit/b2743df3f4be80a99baf344c12d6a55a02c8edb4) | Current source, tests, contracts, synthetic demo, evaluation status, and reviewed real-run findings |
| Arsen | [`812821e`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/812821e60d2a4c4ae1629f888c9de42e78364e8a) | All 17 tracked files, 14 commits, current output/viewer/defense, source, and latest explanation |
| Lilit | [`4f35c01`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/4f35c01f4732147eb20b35596b348bd5de860aa8) | All 35 tracked files, 11 commits, 3,200-review input, committed output, UI, pipeline, and new critic |

The remote branch tips were fetched twice and frozen on **2026-07-31**. Claims below apply to these
exact commits, not to moving branch names.

## Executive decision

Firecode has the strongest evidence spine: canonical IDs, quote-back verification, fail-closed
filtering, manifest hashes, honest uncalibrated-score language, tests, counterevidence, score
breakdowns, weakest-assumption fields, and verdict flip margins. Neither competitor matches that
combination.

The competitors show how to make the stronger system easier to understand:

- **Arsen:** compact static viewer, top-five plus full inventory, visible score arithmetic,
  density-clustering diagnostics, stage timing/resume, and a short judge-facing explanation
- **Lilit:** strong scope cards, verdict filters, progressive evidence disclosure, issue links,
  loading/error states, and a precomputed result that opens without waiting for analysis

The winning clean-room combination is:

> Firecode's verification and reproducibility + Arsen's operator transparency + Lilit's information
> hierarchy.

This package is a design and testing reference, not a source-code library. Neither competitor
repository contains a software license. Do not copy code, prompts, styling, data, caches, output
JSON, or prose.

## What changed during this audit

### Arsen: four commits after the original snapshot

Three commits added review text, milestone-aware verdict logic, a defense sheet, and two viewer
redesigns. The final commit, `812821e`, changed only `EXPLANATION.md`. The implementation and output
did not change.

Useful additions:

- clearer review cards and issue links
- top-five plus full ranked inventory
- stage-by-stage explanation with an explicit model boundary
- visible score arithmetic and a judge-question structure

The analytical and artifact risks remain:

- any top-five issue in a non-open milestone can force `MISUNDERSTOOD`
- a closed milestone is called a shipped fix without release evidence or review-after-release
  ordering
- displayed reviews are from 2016-2017, while cited supposed fixes include issues created years
  later
- an LLM failure becomes `UNDER-PRIORITIZED` instead of `REVIEW_REQUIRED`
- 45% of "confidence" comes from the verdict it is supposed to defend
- hard-coded cluster merges and exclusions remain
- the two largest merged headline gaps contain no sample review cards
- the latest explanation and `DEFENSE.md` disagree with each other and with `gaps.json`

Use the viewer, explanation, and defense **structure** as inspiration. Reject the verdict and
confidence logic.

### Lilit: seven commits after the original snapshot

The first six commits expanded the corpus to 3,200 rows, documented its source/time range, committed
an output, and added a WordPress-specific no-key fallback. The final commit, `4f35c01`, removed that
hard-coded detector and added an adversarial critic file.

Removing the hard-coded detector is a real correction. The final state still fails release checks:

- the committed output still contains the previous fallback's exact fixed scores and rank prose, so
  it is stale relative to current generation code
- the current detector again asks Gemini to author confidence, verdict, and ranking
- the new critic is not called anywhere; normal verification stores an empty counterargument
- the new required `counterArgument` field was omitted from one verifier fallback, so a clean
  `npm run build` fails TypeScript checking at the latest SHA
- the fabricated-evidence verifier fallback remains
- the artifact has four gaps with no canonical rank; gap four still says "Ranked #5"
- 3,200 rows produce only 2,959 distinct review IDs, so map lookup can collapse records
- broad semantic and temporal problems remain in the committed evidence
- raw review text and output evidence remain committed without a documented redistribution license

Use the scope cards, proof-card hierarchy, and cached **licensed synthetic fixture** pattern. Do not
use the model-written scores/ranks, unwired critic, stale output, or evidence fallback.

### Skills, agents, and repository instructions

Neither competitor's tracked tree or history contains `SKILL.md`, `.claude/skills`,
`.claude/agents`, `AGENTS.md`, or GitHub workflow assets. Lilit's `lib/agents/*` files are application
pipeline modules, not reusable Claude subagents. Both repositories have a `CLAUDE.md`, but those
files conflict with current code and artifacts; they are neither reliable contracts nor licensed
assets. Firecode's existing specialists already cover clustering, evidence, UI, pipeline operation,
labeling, release gating, and adversarial review.

## Clean-room decision table

| Decision | Technique | Firecode action |
|---|---|---|
| **Already adopted** | Verification-gated proof UI | Current `main` loads matching verification records, hides unverified quotes, and avoids raw source fallback. Preserve and browser-test it. |
| **Already adopted** | Real synthetic regeneration | `python -m src.run demo` now runs the pipeline instead of copying stale files; the manifest records requested/observed model outcome and code version. Regenerate once more at the final merge. |
| **Do now** | Artifact-derived defense and slides | Generate/check judge answers and tables from the frozen manifest and ranked JSON so prose cannot drift. |
| **Do now** | Scope and filter disclosure | Put dropped praise/unnameable counts, cited-signal coverage, temporal mode, and roadmap scope in the manifest and UI. |
| **Do now** | Top-five plus full inventory | Keep the headline concise while allowing judges to inspect below-cut results and measured misses. |
| **Do now** | Supported evidence counts | Separate total cluster size from the subset that directly supports the displayed claim. |
| **Adapt carefully** | Roadmap lifecycle diagnostics | Record closed reason, milestone, linked pull request, merge, release, and time ordering. Never infer "shipped" from a closed milestone alone. |
| **Experiment** | Seeded UMAP/HDBSCAN with explicit noise | Compare with MiniBatchKMeans across seeds and corpora before changing the default. |
| **Experiment** | Content-addressed stage resume | Resume only when input, config, model, prompt, schema, code, and as-of hashes match. |
| **Reject** | Verdict-derived or model-written confidence | Keep score calculation separate; do not call it probability without independent labels. |
| **Reject** | Hard-coded topics, merges, exclusions, or rank prose | A result tailored after seeing one corpus is not a reusable method. |
| **Reject** | Fabricated or existence-only evidence | Missing support must remove/block a gap, never create a presentable substitute. |
| **Reject** | Literal competitor material | Both repositories are unlicensed; data redistribution is also unresolved. |

## Firecode corrections already completed

Do not spend the remaining time redoing these:

- The large-corpus clustering config now names MiniBatchKMeans, the backend actually used.
- The false backend-invariance claim was retracted.
- The sentence-transformer null-model failure was fixed.
- The LLM output-token budget reaches the provider call.
- Generic offline titles that name no product need are dropped.
- Every gap exposes score arithmetic, cohesion, counterevidence, weakest assumption, and verdict
  flip margin.
- Unlabeled output is an uncalibrated evidence score, not a probability.
- The Streamlit evidence view loads `verification.json`, hides failed/missing spans, and no longer
  falls back to full review text.
- Synthetic demo regeneration runs the actual pipeline and records code/config/contract hashes.
- The run manifest records the requested embedding plus observed LLM call outcome.
- The LLM adjudicator can no longer create `MISUNDERSTOOD` after the deterministic framing gate
  rejects it.
- Block-d slides now describe the current framing mechanism, retract backend invariance, and disclose
  that two of three LLM-produced WordPress `MISUNDERSTOOD` results failed AI pre-review.

## Highest-risk work still open on current Firecode

1. **Three incompatible real-run stories remain.** Hashing/offline reports 3 IGNORED and 3
   UNDER-PRIORITIZED; the documented sentence-transformer run reports 2 MISUNDERSTOOD and 3
   UNDER-PRIORITIZED in its top five; a flash-lite LLM run produced 3 MISUNDERSTOOD, but pre-review
   rejected two and only weakly accepted one. None is human-adjudicated. The lead must pin one
   backend/config/artifact/narrative.
2. **The product-specific filter runs before Gemini.** Off-domain clusters can be dropped before the
   model sees them. The earlier statement that the LLM path bypasses the WordPress table is false,
   and PPSSPP still yields 14/15 junk needs.
3. **One `MISUNDERSTOOD` false-positive path remains.** The new lead fix blocks an adjudicator from
   overriding a negative framing result, but generic words such as `cannot/find/option/button` can
   still make the deterministic framing gate match unrelated issues.
4. **Filters and coverage are hidden at the judge surface.** The measured run dropped 1,407 praise
   signals and three unnameable clusters; only 30.6% of signals support any need.
5. **JTBD prose overreaches its evidence.** Current statements come from an eight-domain template;
   measured phrases in two examples match 0 cited signals.
6. **`UNDER-PRIORITIZED` is nearly degenerate.** In the open-only snapshot, 770 of 774 roadmap
   records qualify as low priority. Closed/shipped work is absent.
7. **The time contract is frequently misstated.** Reviews end in 2017 and 98.6% of roadmap records were
   created later. Results are current-snapshot coverage checks, not historical judgments.
8. **Displayed `n` can overstate direct support.** One gap cites 389 signals, but only 42 mention the
   claimed lost-work symptom.
9. **No human evaluation exists.** The 30-pair worklist is only a pilot; calibration requires at
   least 100 adjudicated pairs. Its answer key is committed beside the worklist, so annotators need
   an isolated packet to avoid contamination.
10. **Manifest provenance has two defects.** The demo records producer commit `bfb5613`, before its
    regeneration implementation first appeared, and a cache-only LLM run can be mislabeled
    `requested_but_no_calls`.
11. **The UI still hides useful existing fields.** There is no always-visible full inventory or app
    test; challenge mode is lexical; score breakdown, weakest assumption, filter counts, and verdict
    stability are not rendered; one artifact-derived state still reaches unsafe HTML.
12. **The final release is not frozen or deployed.** `REQ-main-5` confirms the checked-in demo's
    inference-contract hash is stale after the latest `src/gaps.py` fix. There is no hosting
    configuration/URL/owner, real restricted packets remain private, and the latest gates predate
    the newest fixes.

## Recommended 12-hour order

1. Pin one canonical backend/configuration and one matching release story.
2. Move product-specific rejection after extraction; persist dropped-cluster reasons; rerun PPSSPP.
3. Repair or disclose the remaining generic-vocabulary `MISUNDERSTOOD` false positive.
4. Disclose filters, direct support, temporal mode, and roadmap scope in the manifest/UI.
5. Remove or hypothesis-label unsupported JTBD prose.
6. Run the existing all-state roadmap path with a token, or narrow the verdict claim if that scope
   cannot be acquired.
7. Give two humans an isolated copy of the 30-pair pilot. Report agreement/error analysis, not
   calibration.
8. Fix manifest producer/cache-only accounting and expose existing diagnostic fields.
9. Regenerate the synthetic fixture and private real packet at the final merged commit.
10. Deploy that commit, smoke-test it, then run `release-evidence` followed by one independent
   `artifact-red-team` pass.
11. Run HDBSCAN and stage-resume experiments only if every release blocker is green.

## Files in this package

- [`arsengspeyan-deep-audit.md`](arsengspeyan-deep-audit.md): latest Arsen method, artifact,
  presentation, security, and clean-room assessment
- [`lilitkarapetyanofficial-deep-audit.md`](lilitkarapetyanofficial-deep-audit.md): latest Lilit
  data, detector/critic, output, build, UI, and correctness assessment
- [`integration-backlog.md`](integration-backlog.md): four-person, ownership-safe execution plan
- [`CLAUDE_INTEGRATION_PROMPT.md`](CLAUDE_INTEGRATION_PROMPT.md): ready-to-use prompt for the Claude
  integration lead

## Method and limits

The review used immutable Git history, complete tracked trees, static source inspection, artifact
invariant checks, fresh clean builds, targeted local execution, and parallel independent auditors.
Credentialed competitor model calls were not run. A successful build shows that a project compiles;
it does not validate evidence, ranking, verdicts, or deployment. No competitor material was copied
into Firecode.
