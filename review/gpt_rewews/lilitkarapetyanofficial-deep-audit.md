# Deep audit: `lilitkarapetyanofficial/silent-stakeholder-hackathon`

## Executive verdict

At [`4f35c01`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/4f35c01f4732147eb20b35596b348bd5de860aa8),
Lilit has the best competitor information hierarchy and a useful precomputed-demo concept. The
latest commit removes the previous hard-coded local detector and adds an adversarial critic file.
Removing the fallback is a genuine correction.

The current product is still not trustworthy or release-ready. The new critic is disconnected, the
production build fails, the fabricated-evidence fallback remains, IDs collide, ranks drift, and the
committed output still contains the removed fallback's exact scores and prose. The live detector
asks Gemini to author confidence, verdict, and rank. There are no tests, continuous integration,
deployment proof, or software/data license.

Firecode should reproduce the presentation and licensed-fixture patterns independently. It should
not copy source, prompts, components, styles, data, output, wording, scores, or critic logic.

## Immutable scope and moving-tip history

- Repository: [`lilitkarapetyanofficial/silent-stakeholder-hackathon`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon)
- Original audited SHA: [`2d02964`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/2d02964a744b35cf2547ca178fd63a5b2ebd0a04)
- Intermediate SHA: [`ffceeca`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/ffceecaa03839ec9228fab7179760305caa58f1d)
- Final audited SHA: [`4f35c01`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/4f35c01f4732147eb20b35596b348bd5de860aa8)
- Total delta: seven commits after the original snapshot; 35 tracked files and 11 commits at the
  final tip
- Missing at the final tip: tests/test script, lint script, workflow, release, deployment config,
  runtime output schema, software license, and reusable Claude/Codex skills or subagents

Fresh final-SHA checks:

- `npm ci`: passed and reported three high-severity dependency findings
- `npm run build`: **failed** during TypeScript checking
- failure: the fabricated-evidence branch creates a `VerifiedGap` without the newly required
  `counterArgument` property

The earlier `ffceeca` build passed. The build failure is a regression introduced by the latest
critic change, not a historical result.

## Current pipeline

```text
3,200 transformed reviews + 1,000 issue records
  -> local keyword/Jaccard preprocessor
  -> Gemini prompt over selected summaries
  -> ID-existence lookup with a fabricated-evidence escape hatch
  -> cached output JSON
  -> Next.js dashboard and API routes
```

The previous no-key detector used WordPress-specific keyword buckets and fixed scores/ranks. The
latest commit deletes it, so detector failure now propagates to the orchestrator's failed state.
That is safer than silently presenting a hard-coded result.

The README documents `sealuzh/app_reviews`, WordPress package scope, 3,200 records, and a review
window from February 2016 to May 2017
([source section](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/README.md#L30-L43)).
The local file has 3,200 rows. Because transformed records omit `package_name` and source revision,
the package filter cannot be independently reconstructed from the committed artifact alone.

## Strong ideas to reproduce independently

### 1. First-screen scope clarity

The dashboard communicates product, review count, issue count, date range, source, and verdict
totals. Firecode should show the same categories plus dataset/version hash, retrieval time, roadmap
as-of time, license decision, run mode, code/config hash, filters, cited-signal coverage, and whether
the evidence is a licensed synthetic fixture or restricted real packet.

### 2. Progressive proof cards

Each card separates the need, confidence explanation, verdict reason, why-ranked prose, review
evidence, issue evidence, and defense text. Firecode should preserve that hierarchy while rendering
its own computed and verified fields. Filters must not change canonical rank.

### 3. Safe React text rendering

Most external evidence reaches React text nodes rather than raw HTML. Firecode's current Streamlit
view now follows the same safety principle for verified evidence. Keep browser tests that prove
malicious source text cannot become active markup.

### 4. Precomputed demo artifact

A precomputed result makes the product inspectable without waiting for credentials. Firecode should
continue to regenerate its licensed synthetic fixture through the real pipeline and bind it to an
exact manifest. Restricted real evidence must stay private.

### 5. Adversarial counterevidence as a product field

The new `critic.ts` shows that counterarguments are useful in a judge-facing product. Firecode
already has the stronger implementation pattern: verified counterevidence, weakest assumption,
verdict flip margin, release gate, and independent artifact red team. Expose those fields instead of
adding another unsupported model opinion.

### 6. Rank and artifact drift tests

During this audit, the artifact changed from five gaps to four, all evidence IDs changed, and current
code stopped matching the committed output. Firecode should snapshot topics, canonical ranks,
verdicts, evidence sets, model outcome, and top-k overlap whenever code or inputs change.

## Critical correctness findings

### 1. The latest production build is broken

The type contract now requires `counterArgument`, but the verifier's fabricated-evidence branch does
not populate it
([contract](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/types.ts#L62-L78),
[failing construction](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/evidence-verifier.ts#L65-L95)).
A clean build stops at this error. The current `CLAUDE.md` still says the build should pass.

### 2. The new critic is dead code

[`critic.ts`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/critic.ts#L9-L77)
defines `runCritic`, but the orchestrator does not import or call it
([orchestrator](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/orchestrator.ts#L1-L69)).
No UI component renders `counterArgument`, and the committed artifact has no such field. The normal
verifier path sets an empty string.

Even if wired, the critic sees only supporting complaint reviews and matched issues. It cannot find
contradictory reviews that are absent from its prompt. Its failure message is prose rather than a
typed status. Firecode should not copy this implementation.

### 3. The source fallback was removed, but its artifact remains

At `ffceeca`, the no-key fallback emitted fixed topics, values 88/82/78/75/70, and fixed rank
sentences from 15 selected low-rated reviews
([historical fallback](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/ffceecaa03839ec9228fab7179760305caa58f1d/lib/agents/latent-need-detector.ts#L5-L197)).
At `4f35c01`, current generation requires Gemini
([current detector](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/latent-need-detector.ts#L101-L114)).

`output/analysis.json` changed only timestamps. Its topics, fixed values, verdicts, explanations,
evidence, and contradictory rank prose remain identical to the removed fallback. The committed
artifact therefore does not prove the current pipeline produced those results.

### 4. Live confidence, verdict, and rank remain model opinions

The current Gemini prompt asks for an integer confidence, verdict, confidence justification, and
ranking explanation. There are no independent labels, computed feature contract, held-out
predictions, calibration metrics, or rank arithmetic. The UI displays percentage bars anyway.
Firecode should continue to call unlabeled numbers uncalibrated evidence scores and keep narrative
explanations separate from ranking.

### 5. The verifier can still fabricate evidence

If every gap lacks a resolvable review ID, the verifier rebuilds up to three gaps from model-provided
quotes. It invents `score: 3`, `thumbsUp: 5`, `date: "unknown"`, generic issue titles, states, labels,
and URLs
([fallback](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/lib/agents/evidence-verifier.ts#L65-L95)).

Missing evidence must remove the gap or fail the run. It must never create a more presentable
substitute.

### 6. Normal verification proves existence, not support

The normal path performs map lookup and republishes source records. It does not prove that a quote
span supports the inferred need, that an issue addresses the claimed scope, or that state/time
supports the verdict. The committed editing gap links unrelated SQLite/main-thread issues
([artifact](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/output/analysis.json#L129-L186)).

### 7. Review IDs do not identify unique records

The 3,200 rows produce 2,959 distinct IDs. Seventy-two duplicate-ID groups account for 241 extra
rows, and every duplicate group differs in rating, date, or another field. Map construction keeps
one record per ID, so a displayed ID does not uniquely identify immutable evidence. All engagement
counts are zero, making engagement sorting tie/order-dependent.

Firecode should retain content/provenance-aware stable IDs and collision-fail before analysis.

### 8. Rank is absent and changes in the UI

The artifact has four gaps and no canonical `rank`. Gap four says "Ranked #5"
([artifact mismatch](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/output/analysis.json#L189-L239)).
The UI passes `i + 1` from the filtered array
([render loop](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/4f35c01f4732147eb20b35596b348bd5de860aa8/app/page.tsx#L142-L150)),
so filtering renumbers it again. Rank must be computed once, serialized, and preserved.

### 9. Reviews and roadmap lack a temporal contract

Reviews span 2016-2017, while cited issues include 2025-2026 records. The model receives no full time
distribution or review-to-issue-to-release ordering policy. A later issue cannot establish what the
roadmap ignored or misunderstood during the review period. Current coverage, historical response,
and persistence after release require different evidence.

### 10. Gemini sees a shallow projection

The model receives summaries of at most 15 greedy Jaccard clusters, ten selected low-rated reviews,
20 discussed issues, and only the first 100 open issue numbers. Advertising 3,200 input rows does
not mean Gemini semantically inspected every review or full roadmap.

### 11. Cache and completion semantics remain unsafe

The Gemini cache hashes only the first 200 prompt characters, which are effectively constant across
datasets; a fallback-model response can live under the primary model key. The orchestrator can mark
the run completed when evidence verification failed. Runtime analysis overwrites a tracked artifact,
which is unsafe for concurrent or read-only deployments.

### 12. Reuse rights and release evidence are missing

The repository has no `LICENSE`. The referenced review dataset reports an unknown license; paper
attribution is not a redistribution grant. The tree commits transformed reviews and verbatim output
without a provenance/license manifest. There are no tests, workflows, releases, or deployment proof.

## Clean-room decision

**Adopt independently now:**

- scope/source/filter cards
- progressive proof-card hierarchy and verdict filters
- native safe text rendering
- an immediately visible, licensed synthetic demo artifact
- rank/artifact/model-outcome drift tests
- visible, cited counterevidence from Firecode's existing verification contract

**Adapt carefully:**

- a typed gap contract populated from computed and verified fields
- a deterministic offline baseline only if product-neutral, measured, and separately identified
- identifier lookup strengthened with collision checks, exact spans, semantic support, issue state,
  and temporal eligibility

**Reject:**

- model-written confidence, verdict, and rank
- the removed hard-coded detector and its stale output
- the disconnected critic implementation
- fabricated evidence fallback
- existence-only verification
- filtered-array rank
- prefix-only cache identity
- committed competitor data/output and all literal unlicensed material

## Firecode-specific acceptance tests for any adaptation

1. Every source ID is unique or collision-fails before analysis.
2. Every shown quote is an exact verified span from the correct frozen record.
3. Every roadmap title/state/date comes from the frozen roadmap artifact.
4. Temporal eligibility is explicit for every verdict.
5. Canonical rank survives filters, reloads, and serialization.
6. Critic output cites independently retrieved counterevidence and has a typed success/failure
   status; failure cannot strengthen a gap.
7. Offline and model paths have separate manifest identities and cannot silently substitute.
8. Missing verifier output fails or enters `REVIEW_REQUIRED`.
9. A committed demo artifact is licensed, synthetic, and bound to code/config/input hashes.
10. Clean install, build, tests, dependency audit, and browser checks pass at the exact release SHA.
