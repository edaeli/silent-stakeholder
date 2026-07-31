# lilitkarapetyanofficial/silent-stakeholder-hackathon

**Threat: MEDIUM-HIGH** — our exact app and our exact LLM, with the best UI in the
field and the weakest method.

- Target: **WordPress for Android** — the same product we chose
- Stack: Next.js 15, React 19, Tailwind 4, TypeScript; **Gemini** (`gemini-3.5-flash` → `gemini-2.0-flash` fallback)
- 3 commits, 1 contributor, 1,456 LOC TypeScript, **zero tests**
- Sample: "500+ reviews and 1,000+ issues"

## Approach

A three-agent pipeline behind a polished web dashboard:

1. **Preprocessor** — clusters reviews by Jaccard similarity over extracted
   keywords, summarizes issues. Local, no API calls.
2. **LatentNeedDetector** — one Gemini call cross-referencing user signals
   against roadmap activity, returning gaps with verdicts.
3. **EvidenceVerifier** — resolves cited IDs against real data, drops what does
   not exist.

Same three verdicts as everyone. They also generate a `defenseExplanation` field
per gap, explicitly for live judge Q&A — good instinct.

**This is the direct collision.** Same app, same model. A judge may put us
side by side, which makes their weaknesses our opportunity and vice versa.

## What is good

### Evidence handling is better than it first appears — **take this**

`evidence-verifier.ts` builds `reviewMap`/`issueMap`, resolves every cited ID,
and filters what does not resolve. A gap with zero verifiable reviews is removed
outright with a logged reason — a real "no evidence, no gap" rule.

The genuinely clever part: it **re-fetches review text from the source record**
(`r.content.slice(0, 300)`) rather than trusting a model-supplied quote. Quote
fabrication becomes structurally impossible, because the model's quote is never
displayed — only the stored text for the ID it cited.

That is a different route to the same guarantee our fuzzy quote-matching gives,
and it is cheaper. Worth understanding even though our approach also catches
*right ID, wrong claim*, which theirs does not.

### Graceful degradation

`orchestrator.ts` wraps each stage in `.catch()`, so a failed stage degrades the
run rather than killing it.

### Presentation

Best-looking surface in the field: theme toggle, stat bar, filter bar, gap cards,
dedicated components. If judging weights demo polish, this scores.

## What is bad

### 1. Gemini writes the confidence number — fatal

`lib/agents/latent-need-detector.ts:82` seeds the shape:

```json
"confidence": 85,
"confidenceExplanation": "Why this confidence score: evidence volume, consistency ..."
```

and line 101 instructs: *"confidence MUST be an integer from 0-100 (not decimal)."*

`evidence-verifier.ts:50` then only clamps it:

```ts
confidence: Math.min(100, Math.max(0, gap.confidence))
```

with line 69 multiplying a degraded case by `0.8`.

**This is a model's verbalized percentage presented as a confidence score.** It
is the single most attackable line in any of the three repos, it is what our
invariant 5 exists to prevent, and — because we share their app and model — it is
the cleanest contrast we can draw. An LLM's stated "85%" has no relationship to
an 85% empirical hit rate.

### 2. Cache key hashes only the first 200 characters

`gemini-client.ts:16`:

```ts
const str = model + prompt.slice(0, 200);
let hash = 0;
for (...) { hash = ((hash << 5) - hash) + char; hash |= 0; }
return `gemini_${Math.abs(hash).toString(36)}`;
```

Two problems compounding:

- Only the **first 200 chars** of the prompt are hashed. Prompts almost always
  open with a long fixed instruction block, so different clusters will very
  plausibly share a 200-char prefix and **collide onto the same cache entry** —
  returning another cluster's analysis.
- The hash is a 32-bit djb2 variant, not a cryptographic digest, so collisions
  are cheap even when inputs differ inside the window.

Only two cache files are committed (`.cache/gemini/`), so this may not have bitten
them yet. It will at scale, and it is silent when it does.

### 3. Clustering is Jaccard over keywords — weakest in the field

`preprocessor.ts:31` — set-overlap on stopword-filtered tokens, then a greedy
single pass with a `used` set: first review claims its neighbours, no
reassignment, no second look.

- **Purely lexical.** No embeddings. "Can't upload" and "media fails to attach"
  share no tokens and will never cluster — which is precisely the *latent* need
  the brief asks for.
- **Order-dependent.** Cluster membership depends on review order, so the output
  is not reproducible across shuffled input.
- O(n²) pairwise, which also caps their workable sample size.

### 4. They committed the raw corpus

`data/raw/reviews.json` (174K) and `data/raw/issues.json` (858K) are in git,
along with cached Gemini responses. We deliberately do not ship the corpus
because its redistribution licence is unresolved. If provenance comes up, we have
a documented position and they have a liability.

### 5. Smallest sample

"500+ reviews" against our 3,200 WordPress reviews and arsengspeyan's 9,771. Any
claim about *latent, cross-user patterns* is weaker at that size.

### 6. Zero tests, and a model-ID question

Nothing verifies any behaviour. Separately, the primary model in the fallback
chain is `gemini-3.5-flash`; worth confirming whether that ID resolves or whether
every call silently falls through to `gemini-2.0-flash`.

## Attack lines

1. "Where does the 85% come from?" — it is Gemini's own number, clamped.
2. "Two clusters whose prompts share an opening paragraph — do they get the same
   cached answer?"
3. "Jaccard on keywords cannot connect 'lost my progress' to 'saves disappeared'.
   How do you find a *latent* need with lexical overlap?"
4. "What is the licence on the review data you committed?"

## What to take

- **Re-fetch evidence text from the source record** instead of rendering
  model-supplied quotes.
- **Per-gap `defenseExplanation`** written for live Q&A.
- **Per-stage `.catch()`** so one failure degrades rather than kills the run.
- Their UI bar is the one to clear on presentation.
