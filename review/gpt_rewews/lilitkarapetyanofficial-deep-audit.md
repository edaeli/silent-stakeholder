# Deep audit: `lilitkarapetyanofficial/silent-stakeholder-hackathon`

## Executive verdict

Lilit has the best visual hierarchy of the audited competitors and a successful current Next.js
production build. Its source/date cards, verdict filters, expandable proof cards, stable-looking IDs,
roadmap links, theme support, and separate rationale panels are strong product-design ideas.

The analytical pipeline is not safe to adopt. The audited commit still has a fabricated-evidence
fallback, model-authored confidence and rank, shallow corpus coverage, weak cache identity, no
runtime output schema, no tests/evaluation, and no verified deployment. Firecode should reproduce
the information architecture independently on top of its own verification gate.

## Immutable scope and moving-tip handling

- Repository: [`lilitkarapetyanofficial/silent-stakeholder-hackathon`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon)
- Final audited SHA: [`2d02964a744b35cf2547ca178fd63a5b2ebd0a04`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/2d02964a744b35cf2547ca178fd63a5b2ebd0a04)
- History: four commits, one contributor, TypeScript/Next.js application.
- Data in Git: exactly 500 reviews, 1,000 issues, and two cached Gemini responses.
- Current `npm run build`: passed at `2d02964`; Next reported a static root plus dynamic
  `/api/analyze` and `/api/gaps` routes.
- No tests, test script, CI workflow, software license, run manifest, ingest script, or evaluation
  labels. Dependency audit reported three high-severity findings.

The branch advanced from `bf5ac5e` to `2d02964` during the audit. The new eight-file delta was
included before freezing the report. It improves presentation and supplies IDs for ten low-rated
review snippets, but it does **not** remove the fatal fallback or make ranking/confidence computed.

## What it builds

```text
500 local reviews + 1,000 local issues
  -> greedy lexical/Jaccard preprocessor
  -> one Gemini call for latent need + verdict + confidence + rank order + defense prose
  -> local ID-existence filter (with unsafe synthetic fallback)
  -> filesystem cache and Next.js dashboard
```

The preprocessor forms seed-centered clusters from keyword Jaccard overlap. It summarizes state,
labels, milestones, and highly commented issues. Gemini then sees 15 cluster representatives, ten
low-rated reviews with IDs, 20 issue summaries, and up to 100 bare open-issue numbers
([prompt inputs](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/latent-need-detector.ts#L10-L52)).
The model writes three to five gaps. The verifier resolves cited IDs against source maps and the UI
renders the result.

## Strong ideas to adopt independently

### 1. First-screen scope clarity

The product, review source, roadmap source, date range, review count, and issue count are visible
before the user opens a result. Firecode should add the exact manifest SHA/snapshot, demo-versus-real
badge, and public-scope limitation to this pattern.

### 2. Progressive evidence disclosure

The latest gap card separates:

- verdict and fixed rank;
- why ranked;
- why that verdict applies;
- why the statement is a latent need rather than a surface complaint;
- review evidence with rating, date, and thumbs-up;
- linked issues with state badges.

The hierarchy is excellent for judges
([GapCard](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/components/GapCard.tsx#L55-L137)).
Firecode should populate these panels from verified structured fields and deterministic arithmetic,
not model-written percentages or unverified prose.

### 3. Safe rendering primitive

Normal React text interpolation escapes source strings by default. That is safer than Firecode's
current external-text `unsafe_allow_html` and Arsen's `innerHTML`. Firecode need not copy React or
this code; it should copy the security property by using native Streamlit text/components or explicit
escaping.

### 4. Useful state and filter UX

Theme toggle, verdict chips, concise loading/error state, and a one-page flow are strong demo
patterns. Pipeline-stage progress from the earlier design is also useful if the final state cannot
say complete after a required verification stage fails.

## Critical correctness weaknesses

### 1. The verifier can fabricate evidence

The normal path resolves review IDs and displays stored source content rather than a model quote.
That is good. But if no gap survives, the fallback recreates up to three gaps from model-provided
quotes, substitutes missing IDs, fixes every rating to 3, every thumb count to 5, every date to
`unknown`, and invents issue titles/state
([fallback](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/evidence-verifier.ts#L64-L96)).

This directly defeats “no evidence, no gap.” Firecode must remain fail-closed: an unsupported item is
rejected or marked `REVIEW_REQUIRED`; it is never made presentable.

### 2. Normal verification proves existence, not support

The normal path checks that an ID maps to a real record, then substitutes that record's text
([lookup](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/evidence-verifier.ts#L15-L43)).
It does not verify the model's alleged quote, the span, or that the record supports the claimed latent
need/verdict. A valid ID attached to the wrong claim still passes.

### 3. Confidence and rank remain model opinions

The prompt requires Gemini to write an integer 0-100 confidence, its justification, verdict, and
ranking rationale ([prompt](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/latent-need-detector.ts#L74-L109)).
The verifier only clamps the number; the UI displays it as a percentage
([percentage UI](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/components/GapCard.tsx#L31-L46)).
No code computes evidence strength or sorts by it, and filtering reassigns display rank from the
filtered array index ([rank reset](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/app/page.tsx#L142-L150)).

### 4. The model does not semantically inspect the claimed corpus

Only a small digest reaches Gemini: 15 representatives, ten low-rated review snippets, 20
high-comment issue summaries, and 100 issue numbers without titles or bodies. The `issues` argument
is unused by the reasoning function. Therefore “500 reviews against 1,000 issues” describes local
file size, not semantic coverage. The model cannot determine whether a bare issue number addresses a
need.

### 5. Clustering is lexical, greedy, and order-dependent

Keyword Jaccard with a hard-coded 0.3 threshold cannot reliably connect paraphrases such as lost
progress and missing saves. The first unused review claims neighbors and there is no reassignment;
singletons are dropped. Reordering inputs can change clusters
([preprocessor](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/preprocessor.ts#L31-L87)).

### 6. Model output has no runtime schema gate

TypeScript generics do not validate runtime JSON. The client greedily extracts the first broad JSON
object/array match and parses it without a schema library
([parser](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/gemini-client.ts#L107-L114)).
Wrong types, missing fields, extra structures, invalid enums, and unsafe cardinality can reach later
stages.

### 7. Cache identity is unsafe

The cache key is a weak 32-bit accumulator over the model plus only the first 200 prompt characters
([cache](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/gemini-client.ts#L16-L25)).
Those characters are mostly fixed instructions, so different corpora can share a key for an hour.
A fallback-model response is also stored under a key computed for the primary model.

### 8. Error and completion semantics are unsafe

Detector failure fails the run, but verifier failure can leave pipeline status `completed` with no
gaps ([orchestrator](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/orchestrator.ts#L36-L69)).
The analyze endpoint serializes the full failed pipeline state; a local request without a key returned
a large response containing preprocessed review content
([route](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/app/api/analyze/route.ts#L12-L18)).
The endpoint has no authentication or rate limiting, so a deployment could expose data and consume
model quota.

## Data, provenance, and licensing

- The tracked reviews span 2025-06-05 through 2026-07-30; tracked issues include 180 open and 820
  closed records.
- There is no ingest/reproduction script, snapshot timestamp, data hash manifest, or redistribution
  statement.
- The latest UI labels reviews as `sealuzh/app_reviews`, but the repository does not include evidence
  connecting that label to the committed recent files
  ([source card](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/components/ProductDashboard.tsx#L29-L36)).
- Raw reviews, issue bodies, and two model caches are committed. No credential-pattern hits were
  found, but there is no software LICENSE or data-provenance license.

Useful future idea: independently obtain a lawful, reproducible recent-review source and analyze
developer replies as an acknowledgment/satisfaction signal. Do not reuse the committed corpus.

## Build and deployment truth

- A clean production build succeeds at `2d02964`.
- The output contains dynamic API routes; current `next.config.ts` has neither static export nor a
  GitHub Pages base path ([config](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/next.config.ts#L1-L9)).
- No workflow exists on the audited `main` tree and no workflow run is associated with `2d02964`.
- Historical Pages deployments belong to older commits; the expected GitHub Pages URL returned a
  GitHub 404 during the audit. There is no verified live deployment of the current app.

## Clean-room decision

**Adopt independently:** source/scope summary, verdict filters, expandable proof cards, direct issue
links, safe text rendering, fixed full-list rank, and separate verdict/rank/latent-need panels.

**Adapt:** recent lawful data ingest; developer-reply diagnostics; issue state/label/milestone
aggregates; computed independence/consistency/recency features; retry/cache UX with cryptographic
full-content identities and atomic writes.

**Reject:** literal code/prompts/data/caches/styles; Jaccard clustering; prompt-only ranking;
model-authored verdict/confidence; fabricated fallback evidence; regex-only JSON validation;
same-model self-judging; unauthenticated analysis endpoint; filesystem persistence on serverless
hosting; and the current GitHub Pages approach.
