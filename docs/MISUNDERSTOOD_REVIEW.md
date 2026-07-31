# Hand-check: every MISUNDERSTOOD result

Per `docs/blocks/BLOCK-E.md`, adjudicating 100% of shipped MISUNDERSTOOD
verdicts is the **must-ship** deliverable (bulk calibration is the
nice-to-have). One blind question per row, asked without seeing the model's
reasoning:

> "Does this issue address what the user is trying to DO, or only what they
> reported happening?" -> `job` / `symptom_only` / `neither`

## Status (2026-07-31, updated): one real, earned MISUNDERSTOOD, hand-checked

Block-d regenerated `examples/demo/{signals,roadmap,needs,gaps,top_gaps}.json`
by running the actual pipeline (`examples/regenerate_demo.py` -> `src.run
analyze`) over synthetic ExamplePress inputs -- this is no longer hand-typed
JSON, every field is code-produced and schema-valid (commit
`3830175`). That run shipped **one real MISUNDERSTOOD verdict**, hand-checked
below. This is the first MISUNDERSTOOD result that both (a) exists in a file
this review can actually read and (b) was verifiably produced by the pipeline
rather than typed in. The must-ship is satisfied for real, not vacuously, for
this corpus.

Separately, the **real WordPress corpus's own MISUNDERSTOOD status** (0 fires
at the shipping retrieval pool of 10 signals/774 roadmap items;
`docs/status/BLOCK-C.md`) is a different, still-open item -- see "WordPress
corpus" below. Don't conflate the two: one is the synthetic demo fixture
(shareable, already committed), the other is the real product corpus (not
committed, license-restricted).

## WordPress, sentence-transformers backend — 2 MISUNDERSTOOD, **both survive review**

> AI pre-review by block-d. Does **not** satisfy the two-reviewer protocol.

`out/wordpress-st` — 2,974 signals / 774 roadmap items, offline (no LLM),
`--embedding sentence-transformers` (`BAAI/bge-small-en-v1.5`), pool 10.

This is the backend `REQ-main-4` says the shipped artifacts used. Every earlier
block-d run used `hashing`, which is why they reported zero. **Same corpus, same
code, same thresholds — only the embedder differs:**

| backend | needs | verdict split |
|---|---|---|
| `hashing` | 5 | 2 IGNORED / 3 U-P / **0 MISUNDERSTOOD** |
| `sentence-transformers` | 6 | 0 IGNORED / 4 U-P / **2 MISUNDERSTOOD** |

Both fire deterministically from the framing gate (`misunderstood: true`,
`adjudication` unset), both are `DEFENSIBLE`, neither is borderline on the
similarity gate.

### `Ge8ce84f342e3` — "Lossless drafting and publishing" — **agree, strongest result we have**

Matched item `Raf3b5d01ed4e`: *"Perceived content loss when users mistakenly
overwrite published posts…"*

- symptom coverage **0.536** (`save`, `chang`)
- job coverage **0.143**, missing `preserve`, `transition`, `acros`
- **398 verified quotes**

Blind question — *does this address what the user is trying to DO, or only what
they reported?* Answer: **symptom_only, and unusually cleanly.** The roadmap
frames it as *perceived* loss caused by users *mistakenly overwriting* — a
UX-perception and user-error framing. The need is preserving edits **across
drafting, syncing and publishing transitions** — a data-integrity job. The
roadmap is fixing how loss is *perceived*; users need it not to *happen*. That is
the definition of the verdict, and 398 verified quotes stand behind it.

### `G3775ca1ab59e` — "Dependable account and self-hosted access" — agree, but thin

Matched item `R6943f50bc142`: *"Login: passwordless users can't use Magic Links
to associate social accounts."*

- symptom coverage **0.517** (`sign`, `connect`)
- job coverage **0.469**, missing only `authoriz`, `authentication`
- 139 verified quotes

The argument holds — a narrow Magic-Links/social-account bug against a need about
opening *every authorized site* without repeated auth failures. But **job coverage
is 0.469 against a 0.5 cutoff**: a 0.031 margin from failing the one-sided
majority test and becoming "no clear framing". Present it second, and say the
margin out loud.

> **`verdict_stability` does not capture this.** Both rows report `stable`,
> because that field measures distance to the `low` *similarity* gate. A
> MISUNDERSTOOD's real fragility is its **coverage margin against
> `framing_coverage`**, which is not reported anywhere. Filed as `REQ-D-04`.

### ⚠️ Do not simply adopt the backend that produces MISUNDERSTOOD

`config/pipeline.json` declares `hashing` the shipped default;
`REQ-main-4` says the shipped artifacts used sentence-transformers. That
contradiction is unresolved and **lead-owned**.

Choosing sentence-transformers *now, having seen that it yields two
MISUNDERSTOOD and hashing yields none*, is precisely the move
`review/gpt_rewews/integration-backlog.md` prohibits: *"Do not choose a
threshold, merge, or exclusion after seeing which value creates a nicer result."*

The defensible presentation is the **sensitivity table above**, with a stated
pre-registered default — not a quiet switch to the flattering backend.

## WordPress `--llm` run, 2026-07-31 — 3 MISUNDERSTOOD, **2 rejected on review**

> **This is an AI pre-review by block-d, not an adjudicated human label.** It does
> not satisfy the two-independent-reviewer protocol and must not be copied into
> `eval/` as a label. Its purpose is to stop two defective verdicts reaching a
> slide, and to hand the human reviewers a much shorter job.

Source: `out/wordpress-llm/gaps.json` (2,974 signals / 774 roadmap items,
`gemini-3.5-flash-lite`, pool 10). Not committed — license-restricted.

**Re-measured at `fd0b699` with `SC_SAMPLES=3`** (self-consistency restored from
1). The count fell from 3 to 2:

| gap | framing gate | symptom cov | job cov | verdict source | review | `SC=3` |
|---|---|---|---|---|---|---|
| `G21f9ee01d91b` | fired | 0.540 | 0.230 | deterministic | **weakly agree** | still present |
| `G4be04c00c022` | fired | 0.603 | 0.141 | deterministic | **reject** | **gone** |
| `G4208b45c1d4e` | **did not fire** | 0.182 | 0.000 | **LLM adjudicator** | **reject** | **still present, identical** |

Two things that tells us. Raising self-consistency removed the
generic-vocabulary false positive, so the extra samples are doing real work.
It did **not** touch the adjudicator one — that verdict never came from the
sampled extraction path, so sampling cannot fix it (`REQ-D-03`).

**Current honest count: 2 MISUNDERSTOOD, 1 defensible, 1 known false positive.**

### `G4208b45c1d4e` — reject. The deterministic gate said no.

Need: *comprehensive formatting and editing controls on mobile.*
Matched roadmap item `R6b208465f308`: *"Me: Provide access to previous profile
images"* — undoing a profile-photo change.

These are unrelated features. The framing record says so itself:
`"misunderstood": false`, `"rationale": "symptom coverage 18% (1/6 terms), job
coverage 0% (0/6); no one-sided majority at the 50% cutoff"`. The verdict came
from `metadata.adjudication: "llm"`, i.e. the ambiguous-band adjudicator
overrode a negative deterministic result.

The adjudicator's own rationale defeats its own verdict: *"The roadmap item
focuses narrowly on profile image management … whereas the latent need is about
comprehensive inline content editing."* Two unrelated things is the definition of
**IGNORED**. MISUNDERSTOOD means the roadmap addresses the reported symptom but
misses the job — it requires the item to be *about* the need.

`verdict_stability` already flags it: `borderline: true`, `flips_to: IGNORED`,
`margin_to_flip: 0.0298` (similarity 0.410 against an unfitted `low` of 0.38).

**Design question this raises (for the lead):** the code guarantees the LLM
adjudicator can never *override* a framing-backed MISUNDERSTOOD. Nothing stops it
*creating* one the framing gate rejected. That asymmetry looks unintended.

### `G4be04c00c022` — reject. The gate fired on generic vocabulary.

Need: *a 'read more' break in the mobile editor.*
Matched roadmap item: `R6b208465f308` again — *previous profile images.*

Also unrelated. But this one is more troubling, because the deterministic gate
**did** fire at 0.603. The symptom probe's matched terms were
`['cannot', 'find', 'option', 'button']` — generic UI-complaint words that appear
in a large share of bug reports. They carry a symptom probe past the 50% majority
without the two texts sharing any subject matter.

The job probe (`laptop, organize, clean, break, insert`) matched nothing, so the
one-sided-majority test passed on a coincidence of generic vocabulary.

**This is a real limitation of the framing method, not a data problem.** The IDF
weighting is computed over the roadmap corpus, where `cannot`/`find`/`option` are
common enough to be weak but evidently not weak enough. Worth a stoplist or a
requirement that at least one matched term be domain-bearing.

### `G21f9ee01d91b` — weakly agree, but do not lead with it.

Need: *reliable media integration — upload images and set featured media from
mobile without errors or delays.*
Matched roadmap item `Rddeea0917754`: *"Jetpack Android app cannot upload media or
display Media Library after logging in to some WordPress sites."*

Here the two texts genuinely share a subject: media upload failure. The argument
holds in shape — the roadmap tracks one specific Jetpack login-related upload bug,
while the need is general upload reliability including featured media, with the
job terms `desktop / accurate / delay` absent from every candidate.

Caveat: the symptom coverage is again carried by generic negation words
(`cannot`, `fail`). The verdict is *right for defensible reasons* but the
*measurement* supporting it is the same weak signal that produced the two false
positives. Present it only with that caveat stated.

### What the human reviewers still need to do

1. Independently label all three blind, per `docs/LABELING_INSTRUCTIONS.md`,
   without reading this section.
2. Freeze raw agreement before discussing.
3. Only then compare against this pre-review.

If the human labels agree, the honest headline is **one weak MISUNDERSTOOD on
WordPress, not three**.

## Gap `Ga2525612f63f`: "Recoverable media uploads" -- agree with MISUNDERSTOOD

- **Need (`N7f915d83a416`):** "Recoverable media uploads" -- upload media in
  the background and recover individual failures without restarting.
- **Symptom:** users reporting stalled/frozen uploads and losing an entire
  batch when one image fails.
- **Matched roadmap item (`R000001`):** "Warn the author when a media upload
  fails or stalls" -- quoted text: *"Show an error banner when uploads fail
  or stall and block the publishing workflow."* Priority: not low (assigned
  to a dated release milestone, score 0.55) -- this item is actively planned,
  not backlog.
- **Shipped verdict:** MISUNDERSTOOD.
- **Blind question answer:** **symptom_only.** The roadmap item tells the
  user an upload failed and blocks the workflow until they deal with it. It
  does not upload in the background, and it does not let a single failed
  image be retried without restarting the whole batch -- the two things the
  job statement actually asks for. If anything, "block the publishing
  workflow" cuts against the job (continue writing while it uploads).
- **Hand-check: agree.** This is a clean, well-evidenced MISUNDERSTOOD, not a
  borderline call.

Why it's defensible, from the gap's own `metadata.framing` block (deterministic,
inspectable, not a model's assertion):

- **Symptom coverage: 100%** (5 of 5 IDF-distinctive symptom terms --
  `block`, `fail`, `stall`, `workflow`, `publish` -- are covered by R000001's
  text).
- **Job coverage: 0%** (0 of 5 distinctive job terms -- `background`,
  `failure`, `individual`, `recover`, `restart` -- appear in any candidate).
- Same measure, same 50% cutoff, applied symmetrically to both sides -- this
  is exactly the "why it's not just semantic search" argument from the
  defense-drill trap table.

Evidence check: 6 quotes cited (`S000001`, `S000003`-`S000007`), all
independently verified (`metadata.verification.valid: true`,
`valid_quote_count: 6`). Sample quotes: *"Every photo upload stalls halfway
and I must start the whole gallery upload again"*; *"If one picture in a
gallery upload fails, the entire batch of images is lost."* Both plainly
support the job statement (recover one failure without restarting) and are
distinct from what R000001 actually promises (a warning, not a recovery).

This gap is recorded in `eval/demo_fixture_misunderstood_review.json` in the
labels-schema shape.

## WordPress corpus (real product data): resolved -- 0 MISUNDERSTOOD, confirmed

Ran the real pipeline locally (own venv, `src.ingest` + `src.run analyze
--embedding hashing --mode exploratory_snapshot`, no Gemini credentials
needed) against the actual WordPress corpus. Ingestion independently
matches `docs/status/BLOCK-C.md` exactly (2,974 signals / 774 roadmap
items), and the verdict result matches too: **0 of 6 real gaps are
MISUNDERSTOOD.** Nothing from this run is committed (`data/CLAUDE.md`
boundary) -- what follows is aggregate facts and public roadmap text only.

The near-miss ("Dependable account and self-hosted access") now has its
full picture:

- **Symptom coverage 46%** (2 of 4 IDF-distinctive terms), **job coverage
  22%** (1 of 4) -- matches the lead's `0.46`/`0.22` numbers exactly.
- **But its actual verdict is IGNORED, not a MISUNDERSTOOD near-miss.**
  Its overall similarity to the closest roadmap match ("Site Picker screen
  duplicated instance in back stack") is 0.345, below `τ_low` (0.38) --
  the gate routes it to IGNORED before the framing-coverage comparison is
  even the deciding factor. The 46%/22% split is real and diagnostic (it's
  computed either way), but it doesn't make this gap "one step from firing"
  in the strict verdict-tree sense; it's a genuinely weak match on the
  merits, not primarily a threshold near-miss.
- Since there is no MISUNDERSTOOD verdict on WordPress to adjudicate
  (0 of 6), the 100%-adjudication must-ship is satisfied vacuously for this
  corpus, same conclusion as before -- but now confirmed by a real run
  rather than reported second-hand. Keep using the ExamplePress gap above
  as the real, verified MISUNDERSTOOD illustration on stage, and be precise
  that it's the demo corpus, not WordPress, since WordPress itself has none
  to show.

## Historical: the old hand-typed fixture (superseded, kept for the record)

Before block-d's regeneration, `examples/demo/gaps.json` was hand-authored
JSON containing two MISUNDERSTOOD claims that used fields absent from the
real `Gap` model (`symptom`, `confidence`, `confidence_kind`,
`supporting_signal_ids`, `confidence_features`) -- the pipeline could not
have produced them. That finding (independently confirmed by block-d with
three additional crash-level bugs: bad `priority` shape, `jtbd` vs.
`jtbd_statement` field drift, and 7 schema-validation errors per gap) is what
drove the regeneration. The file no longer exists in that form; this section
is kept only so the earlier finding stays traceable, not as an active
exhibit.

## What this means for the live defense

- **Lead with the ExamplePress gap above** for "walk me through a
  MISUNDERSTOOD verdict" -- it's real, verified, code-produced, and the
  100%/0% coverage split is a clean, inspectable number.
- For the real WordPress corpus specifically, be precise: MISUNDERSTOOD
  hasn't fired yet at the shipping depth; the branch is tested and reachable
  (this gap proves it fires and discriminates on real pipeline code), and the
  WordPress runner-up is one step short -- still pending its full text for a
  proper adjudication.
- The schema-mismatch finding on the old fixture is now historical -- don't
  bring it up as a current bug, block-d already fixed it and added regression
  tests (`tests/test_run.py`) so it can't silently drift back.
