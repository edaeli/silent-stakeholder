# REQ-D-07 — the deck and the P0.1 pin name different release packets

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead — only P0.1 can resolve this
**Severity:** demo-blocking. Two different headline results are live simultaneously.

## The conflict

| Source | Commit | Backend | Shape |
|---|---|---|---|
| `docs/status/BLOCK-C.md` P0.1 | `2929b7b` (Gevorg) | `HashingEmbedder`, LLM `disabled` | **5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED / 0 MISUNDERSTOOD** |
| `docs/SLIDES.md` §4 "✅ CURRENT" | `3073851` (Khoren) | `sentence-transformers`, `out/wp-current` | **6 needs · 5 UNDER-PRIORITIZED / 1 MISUNDERSTOOD** |

Both are judge-facing. They cannot both be the shipped result.

P0.1 is the document that claims pinning authority, and it currently forbids the
deck's own headline in two places:

> rule 1 — *"The sentence-transformers story may be mentioned only as a
> sensitivity note, never as the shipped result."*
>
> rule 4 — *"If the Gemini key or filled labels arrive before freeze, the lead
> re-pins **explicitly**; nobody silently swaps the packet."*

So either P0.1 is stale and needs an explicit re-pin, or §4 overreaches. **Block-d
cannot tell which**, and it is not block-d's call.

## What block-d can and cannot verify

- The **2/3/0 hashing shape is independently reproduced.** Block-d ran the exact
  pinned configuration against merged `main` at `149ee85` — 5 gaps, 2/3/0, and
  the deck's superseded top-5 table plus all five closest-roadmap matches agree
  line by line.
- The **6-need sentence-transformers shape cannot be verified at all.**
  `out/wp-current` does not exist outside the machine that produced it, so its
  counts, its `#19018`/`#10292`/`#5166` issue references and its
  evidence/opportunity ranges are unchecked from here.

A separate block-d sentence-transformers run on the same corpus produced **6
needs · 0 IGNORED / 4 U-P / 2 MISUNDERSTOOD** — a *third* shape. That run is
recorded only as sensitivity (`docs/MISUNDERSTOOD_REVIEW.md`), never as a result,
per rule 1. Its existence means "sentence-transformers" alone does not identify a
packet; the exact config, corpus and commit have to be pinned with it.

## Asked for

1. **Pick one packet and re-pin P0.1 explicitly**, whichever way it goes. If the
   sentence-transformers run wins, P0.1's table, rule 1 and the "do not quote"
   note all need updating in the same commit.
2. **Publish the winning artifact's manifest hashes**, so any teammate can verify
   the shape rather than trusting a table. Right now only the hashing packet is
   reproducible off the lead's machine.
3. Until then, `docs/SLIDES.md` carries a blocking banner: present neither shape.

## Keep, regardless of outcome

`3073851`'s ranking correction is right and is the sharpest honesty in the deck:

> `rank_score = evidence_score × opportunity_score`, and opportunity has ~43× the
> spread (5.83 vs 0.135). **Opportunity determines the order; evidence never
> overrides it.** So do not say "ranked by strength of evidence."

Block-d's *Why this rank* tab reaches the same conclusion mechanically and will
demonstrate it live on whichever packet is pinned — in the hashing packet, #5
carries a higher priority proxy than #4 and still ranks lower. Whoever wrote that
correction found the same thing by hand; it should survive the re-pin.
