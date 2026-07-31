# lilitkarapetyanofficial/silent-stakeholder-hackathon

**Threat: LOW — downgraded from MEDIUM-HIGH.** Same app and LLM as us, best UI in
the field, but as of 19:39 their published deliverable is **hardcoded**.

- Target: **WordPress for Android** — the same product we chose
- Stack: Next.js 15, React 19, Tailwind 4, TypeScript; Gemini
- 10 commits (3 → 10 since the 17:40 snapshot), 1 contributor, ~1,700 LOC
- **Zero tests**

## Update — 2026-07-31 22:35

Four more commits, all carrying the same message as the previous five. Two changes:

- **`analyzeLocally()` is gone.** The hardcoded five-gap fallback has been deleted from
  `latent-need-detector.ts`. Real improvement — the output is no longer produced by a table of
  constants.
- **Confidence is still written by Gemini.** The prompt still seeds `"confidence": 85` and instructs
  *"confidence MUST be an integer from 0-100"*; `evidence-verifier.ts:64` names the variable
  `llmConf`. So they removed the hardcoded fallback and returned to the original defect rather than
  fixing it.

**Unresolved oddity:** `output/analysis.json` was last committed at 21:35, *after* the fallback was
removed, yet still carries `[88, 82, 78, 70]` — the exact confidence set that was previously
hardcoded. Either the artifact was not regenerated after the code change, or Gemini reproduced the
old numbers to the point. Worth them explaining; a judge who diffs the history will find it.

*(Correction to my earlier pass: I reported the literals as removed based on a `confidence: [0-9]`
grep, which missed the quoted `"confidence": 85` form inside the prompt template. The number is
still the model's.)*

## Update — 2026-07-31 19:39

Seven commits between 18:47 and 19:39, five carrying the identical message
*"Fix gap output format, dataset compliance, ranking logic"*. Two changes matter.

### 1. The committed output is produced by a hardcoded fallback

`lib/agents/latent-need-detector.ts` now contains `analyzeLocally()` — five
pre-written gaps with literal confidence values:

```ts
line  48: topic: "seamless-auth-handshake",      line  50: confidence: 88,
line  83: topic: "reliable-content-creation",    line  85: confidence: 82,
line 117: topic: "intuitive-content-editing",    line 119: confidence: 78,
line 149: topic: "seamless-media-handling",      line 151: confidence: 75,
line 173: topic: "general-reliability-trust",    line 175: confidence: 70,
```

Their tracked `output/analysis.json` contains exactly four of those five topics
with exactly those confidence numbers:

```
observed in analysis.json : [88, 82, 78, 70]
hardcoded in source       : [88, 82, 78, 75, 70]
output topics ⊆ source topics : True
```

The media gap (75) simply did not fire its keyword gate. **Everything else in the
published artifact is a literal in TypeScript source** — the `hiddenNeed` prose,
the confidence, `verdictReason`, `defenseExplanation`, and `rankingReasoning`.

What is actually computed at runtime is thin:

- keyword matching over review text
  (`r.content.includes("login") || includes("password") || includes("auth")`)
- a count gate (`if (loginReviews.length >= 2)`)
- a verdict flip between two **pre-written** alternatives depending on whether a
  keyword-matched issue exists
- review counts interpolated into pre-written justification strings

Some hardcoded claims assert things the code never checks. This ships in the
artifact as analysis:

> *"Issue #N exists but focuses on 2FA text clarity, not the underlying session
> handoff."*

Nothing reads that issue's body. The sentence is a constant, and the issue number
is whatever the keyword filter matched first.

`runLatentNeedDetector` still calls Gemini first (line 308) and falls back on
failure (line 310, *"Gemini API unavailable, using local analysis fallback"*). So
the pipeline *can* run on Gemini — but the output they committed and will demo
did not.

**Net effect:** they traded "the LLM writes the confidence number" for "the
developer writes the confidence number." The second is more stable and less
defensible. Neither is derived from evidence.

### 2. "Dataset compliance" did not remove the corpus

The README now cites `sealuzh/app_reviews` instead of scraped Play Store data,
which is a genuine correctness fix — it is the dataset the brief specifies.

But `data/raw/reviews.json` is **still committed and grew by ~29,000 lines**.
They did not remove the corpus from git; they enlarged it. Our licence position
is unchanged and still differentiating.

## What is still good

- **Evidence resolution is real.** `evidence-verifier.ts` maps every cited ID
  against `reviewMap`/`issueMap`, drops what does not resolve, and removes any
  gap left with zero verifiable reviews. A commit message claims *"All 12
  evidence review IDs verified against data/raw/reviews.json."*
- **Re-fetches review text from the source record** rather than rendering a
  model-supplied quote — fabrication is impossible by construction. Still the one
  technique here worth taking.
- **Best UI in the field.** Theme toggle, stat bar, filter bar, gap cards.
- **Per-gap `defenseExplanation` and `rankingReasoning`** written for live Q&A —
  good instinct, undermined by being constants.
- **Graceful degradation** — per-stage `.catch()` in the orchestrator.

## What is bad

1. **The deliverable is hardcoded** (above). The single biggest finding in this
   review round.
2. **Confidence is a literal.** `confidence: 88` in source. Not model-derived,
   not feature-derived, not calibrated — just typed.
3. **Clustering is Jaccard over keywords** (`preprocessor.ts:31`), greedy and
   order-dependent. Purely lexical, so "lost my progress" and "saves disappeared"
   never group — the exact latent inference the brief asks for. In the shipped
   path, clustering barely matters anyway, since the gaps are pre-written.
4. **Cache key hashes a 200-char prompt prefix** (`gemini-client.ts:16`) through a
   32-bit djb2. Prompts sharing an instruction preamble collide onto one entry and
   silently return another cluster's answer.
5. **Raw corpus committed**, now larger.
6. **Zero tests.**
7. **Five identical commit messages** for different changes — the history does not
   explain itself.

## Attack lines

1. "Your top gap has confidence 88. Where does 88 come from?" — line 50 of
   `latent-need-detector.ts`.
2. "Run it on a different app and show me the gaps." — the topics are constants;
   only the keyword counts move.
3. "Your artifact says issue #N is about 2FA text clarity. Which code reads that
   issue's body?"
4. "What is the licence on the review corpus you committed?"

## What to take

- **Re-fetch evidence text from the source record** instead of rendering
  model-supplied quotes.
- **Per-gap defense text generated with the gap** — sound idea, worth doing from
  real features rather than constants.
- Their UI remains the bar to clear on presentation.
