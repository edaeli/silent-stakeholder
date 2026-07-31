# REQ-main-4 — the "backend-invariant MISUNDERSTOOD" note is false

**Raised by:** integration lead (on `main`), from an `artifact-red-team` finding
**Severity:** a judge-facing claim that an audit has already disproved
**Touches:** `config/pipeline.json` (block-c), `docs/SLIDES.md` (block-e)

## The claim

`config/pipeline.json`, `embedding.note`:

> The MISUNDERSTOOD verdict is deliberately backend-invariant: the embedding only
> selects candidates, a lexical coverage rule decides the verdict.

## The disproof

`artifact-red-team` re-ran `src.gaps.detect_gaps` over the shipped
`out/needs.json` and `data/processed/wordpress-open/roadmap.json`, changing only
the embedder to `HashingEmbedder`:

| Gap | sentence-transformers | hashing | symptom coverage |
|---|---|---|---|
| `G3b2cbc5a69d9` | MISUNDERSTOOD | **IGNORED** | 0.517 → 0.460 |
| `Ga0663f7c4dac` | MISUNDERSTOOD | **IGNORED** | 0.536 → 0.424 |
| `G7989a35c4d88` | UNDER-PRIORITIZED | **IGNORED** | — |

All six `matched_roadmap_id` values also change. Both MISUNDERSTOOD verdicts
cross the 0.5 framing gate when the backend changes, so the verdict is **not**
backend-invariant.

The mechanism: `candidate_pool = 10` pre-filters roadmap items **by embedding**
before the lexical rule runs. The lexical rule decides among candidates the
embedding chose, so it inherits the embedding's selection. The note describes the
second stage as if the first did not exist.

## Requested change

1. **`config/pipeline.json`** — remove or correct the invariance sentence.
   Accurate replacement:

   > The embedding selects the candidate pool (`candidate_pool`), and a lexical
   > coverage rule decides the verdict within that pool. Verdicts are therefore
   > backend-sensitive: switching to `hashing` moves both MISUNDERSTOOD verdicts
   > to IGNORED on the WordPress corpus.

2. **`docs/SLIDES.md`** — the "46% vs. 22%" figures at L84 are the *hashing*
   numbers and do not match the shipped sentence-transformers artifacts. Either
   regenerate from the shipped run or state which backend produced them.

## Why this matters more than the wording

"Backend-invariant" is exactly the kind of robustness claim a judge tests, and it
is one line of code to disprove. Better to say the verdict is backend-sensitive
and show the sensitivity table than to assert invariance and be shown the
counterexample live.

Related: the shipped run is now reproducible and pins
`pipeline_config_sha256 = 4ad59dd7…` matching HEAD, with
`embedding.model = BAAI/bge-small-en-v1.5` recorded in the manifest.
