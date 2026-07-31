---
name: competitor-intel
description: What the rival hackathon entries do better, what they get dangerously wrong, and the clean-room rules for adopting a technique without copying an implementation. Load before adding a feature "because a competitor has it", when deciding what to build next with limited time, or when writing the differentiator lines for the defense. Triggers: "competitor", "rival", "what should we build", "are we behind", "differentiator", "what do they have", "adopt", "steal", "review folder".
---

# Competitor intel

Three rival entries were audited in `review/`. That work is done — do not re-read
the competitor repos, read the catalogue.

- `review/TECHNIQUES.md` — the take / avoid / where-we-win tables
- `review/gpt_rewews/integration-backlog.md` — the adoption backlog, already
  split by owner and priority, with lead gates
- `review/{arsengspeyan,lilit,nshany,animika,srbuhi}.md` — per-entry teardowns

## Clean-room rule, non-negotiable

Adopt **techniques**, never artifacts. Do not copy competitor code, prompts, raw
reviews, issue dumps, model caches, styles, or assets. Do not treat a
competitor's committed output as ground truth for our evaluation. Every adoption
goes through our own ownership contract, tests, and lead review.

## Where we already win — say these, they are unique

1. **Confidence is feature-derived and honestly labelled uncalibrated.** Two
   rivals let a model write the number; a third calls a weighted sum
   "calibrated". We are the only entry whose artifact admits what its number is
   not. **The admission is the differentiator — not calibration we have not
   performed.**
2. **Four stacked evidence defenses** — enum-constrained decoding, code-side
   revalidation, quote verification against immutable source, adversarial
   critique. The best rival has one and a half.
3. **Algorithmic need merging** (cosine + union-find, order-independent) versus a
   hand-written constant.
4. **Licence discipline** — a synthetic fixture and an ingest recipe, not the
   corpus. One rival committed the licensed reviews.
5. **A real offline test suite including a fabrication test.** Two rivals have
   zero tests.

## Where we are behind — check before claiming a lead

- **Embedding quality on the demo path.** Their ST+UMAP+HDBSCAN beats
  `HashingEmbedder`. We have the real embedder — demo it, never the fallback.
- **Legibility of confidence.** Ours is more defensible but less immediately
  readable than a printed arithmetic line. Partly addressed by the per-gap score
  expander in `app.py`.
- **Loop closure.** One rival files real tickets; we emit a report.

## The anti-patterns to refuse, even under time pressure

Each of these is something a rival shipped and a judge may ask why we did not:

- **A model writing the confidence number.** Verbalized percentages have no
  relationship to an empirical hit rate. This is invariant 5.
- **A model assigning severity or rank.** Priority must be reproducible.
- **Hardcoded merge groups** curated by hand — they die on a re-cluster.
- **Calling a weighted formula "calibrated"** with no labels, reliability curve,
  ECE or Brier.
- **Confidence derived from the verdict** — the number then restates the verdict
  instead of testing it.
- **Cache keys over a prompt prefix or a cluster ID** — both serve stale or wrong
  answers silently. Key on a hash of the full input.
- **Lexical/greedy clustering** — cannot connect "lost my progress" to "saves
  disappeared", which is the exact inference the brief asks for.

If a teammate proposes one of these to close a gap fast, the cost is the rigor
score, which is half the marks.

## Deciding what to build next

Work the backlog order in `integration-backlog.md`, not the most impressive-looking
feature. Its P0 items are the ones judges can test immediately:

1. Label the existing 30-pair worklist and fit the load-bearing threshold
   (`low = 0.38` is unfitted; `COVERED` is currently unreachable).
2. Make configured density clustering real.
3. Put verified proof on the first screen.
4. Turn the reproduced real run into an adjudicated judge packet.
5. Deploy the exact reviewed commit.

Anything in P1/P2 before the P0 evidence spine is green is the wrong trade.
