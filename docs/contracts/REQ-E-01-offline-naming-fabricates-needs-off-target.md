# REQ-E-01 — the junk-title fix traded visible garbage for silent fabrication

**Raised by:** Block E · **To:** Block B (`src/needs.py`) + lead · **Severity: high**
**Supersedes the framing in:** REQ-C-02 ("optional" fix) — this is no longer optional

## What changed

`79b2bdf` ("Stop inventing titles for clusters that name no product need") made
two changes: only a recognised domain noun may name a need, and clusters
touching no domain are dropped. On WordPress that is a clean win (verified
below). **On PPSSPP it converts an obvious failure into a dangerous one.**

## Measured, PPSSPP corpus (8,316 signals, real run, `--embedding sentence-transformers`)

| | before (hashing, pre-fix behaviour) | after (real embedder + `79b2bdf`) |
|---|---|---|
| needs | 15 | 2 |
| junk `Reliable <word>` titles | 14 | 0 |
| clusters dropped as unnameable | — | 28 |
| verdicts | 15 IGNORED | 2 UNDER-PRIORITIZED |

The junk titles are gone. What replaced them is worse.

## The defect

PPSSPP need #1, as shipped by the offline path:

```
latent_need : "Lossless drafting and publishing"
jtbd        : "...users need to preserve edits across drafting, syncing,
               and publishing transitions."
symptom     : "Draft or page changes fail to save, sync, or publish reliably."
metadata    : inference="offline", aspects=["game","games","play"],
              support_count=40
```

PPSSPP is a **PlayStation Portable emulator**. It has no drafts, no publishing
and no syncing. The cluster's own extracted aspects are `game`, `games`,
`play`, and its 40 supporting reviews are about ROM/game files failing to load
or download (paraphrased — not quoted here, corpus is licence-restricted).

So the offline namer took a cluster of game-loading complaints and asserted a
WordPress content-publishing need over it, **with a valid, verifiable evidence
trace attached**. Every ID resolves. Every quote checks out. The need statement
is still fabricated.

That is the exact failure the evidence contract exists to prevent, arriving
through the one door it does not guard: the contract verifies that cited
evidence is *real*, not that the need *derived from* it is faithful to it.

## Replicated on an MIT-licensed corpus — 4 of 4 needs fabricated

The PPSSPP evidence above is real but cannot be quoted freely (that corpus's
licence is unresolved). So the same hypothesis was re-tested on
`Kerassy/trustpilot-reviews-123k` — **MIT-licensed**, therefore publishable —
now cached at `data/raw/licensed/` (gitignored).

600 complaints (≤2 stars) sampled across **22 categories / 468 companies** of
retail and services: clothing, restaurants, travel, utilities. Nothing in this
corpus is software, let alone a publishing tool. `infer_needs` produced 4 needs,
7 clusters dropped as unnameable, and **every single need is WordPress
vocabulary**:

| cluster's own extracted aspects | need title the namer asserted |
|---|---|
| `customer, service, delivery, they, your, order` (63 reviews) | **"Dependable account and self-hosted access"** |
| `they, company, money` (40) | **"Recoverable media uploads"** |
| `order, received, experience, they, there, your` (31) | **"Actionable engagement notifications"** |
| `they, them, emails, time, which` (28) | **"Lossless drafting and publishing"** |

With JTBDs to match — the delivery/customer-service cluster was given *"users
need to open every authorized site without repeated authentication failures"*
and the symptom *"Users cannot reliably sign in or connect self-hosted sites."*

There is no site, no authentication, no self-hosting and no publishing anywhere
in a corpus of complaints about late parcels. **4 of 4 = a 100% fabrication
rate**, versus 1 of 2 on PPSSPP. Note also what the aspects are: `they`, `your`,
`them`, `which` — generic English pronouns. The namer had *nothing*
domain-bearing to work with and still asserted a confident, fluent product need
over 63 citations.

This is the strongest available evidence for this defect, and the only version of
it we may quote publicly. It also disposes of the "PPSSPP is a niche gaming
corpus" objection: the behaviour is not specific to emulators, it is what the
namer does to **any** corpus outside its lookup table.

Reproduce: `data/raw/licensed/trustpilot_reviews_mit.parquet`, sample ≤2-star
reviews, `infer_needs(config=NeedConfig(cluster_similarity=0.26,
min_cluster_size=3, llm_samples=1))`. Probe script is in block-e's scratchpad
(block-e may not commit `.py`); it is ~60 lines and follows the same pattern as
the repo's own `verify_junk_needs_fix.py`.

## Why this is more dangerous than `Reliable hai`

`Reliable hai` is self-evidently broken — a judge reads it and knows the
labeller failed. `Lossless drafting and publishing`, with a fluent JTBD and 40
verified citations, reads as authoritative and is wrong. A judge who spots it
does not conclude "the offline fallback is product-tuned"; they conclude the
system invents findings and dresses them in evidence. Visible junk costs
credibility once. Plausible fabrication costs the rigor half of the score.

REQ-C-02 ranked the naming fix as *"if time (should)"* on the strength of "the
LLM path has no such prior." That reasoning holds for the LLM path and does not
rescue the offline path, which is what ships in the demo, in CI, and in every
credential-free run a judge might ask to see.

## Requested fix

1. **Must:** a cluster whose aspects match no domain must **not** receive a
   domain-derived name. `unnameable_clusters_dropped` already exists and works —
   these two PPSSPP clusters should have been dropped by the same rule that
   dropped the other 28, or named from their own distinctive terms. Right now
   `domain` is absent from the surviving needs' metadata while the *title* is
   domain-derived, so the drop rule and the naming path disagree about whether a
   domain matched.
2. **Should:** REQ-C-02 item 2 (derive fallback names from cluster-distinctive
   c-TF-IDF terms) — this would have produced usable PPSSPP titles instead of
   either garbage or fabrication.
3. **Must not:** add PPSSPP keywords to `_OFFLINE_DOMAINS` (unchanged from
   REQ-C-02 — hand-curating a second corpus is the competitor defect we are
   criticising).

## Regression test worth adding (block-b's lane)

Assert that a need's title/JTBD vocabulary intersects its own cluster's aspects.
`aspects=["game","games","play"]` → `"Lossless drafting and publishing"` should
fail. This is checkable without a second corpus and would have caught it.

## WordPress is unaffected — the fix works there

Same run, WordPress corpus, real embedder: 6 needs, 6 distinct titles, **0 junk**
(the `Reliable more` title that Block E flagged earlier is gone). Do not revert
`79b2bdf`; it is correct on-target. The problem is only what it does off-target.
