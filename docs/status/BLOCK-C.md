# BLOCK C — status (lead)

## Now
Framing-coverage MISUNDERSTOOD gate: **implemented, tested, on `main`.** Next:
re-measure after Block B's need-text enrichment; keep the merge train running.

## Done
- Replaced the structurally-unreachable `symptom_sim − latent_sim > δ` rule
  (delta negative on 34/34 real gaps) with disjoint, equal-size, IDF-weighted
  **framing probes** + one-sided majority coverage. Verdict sits ahead of the
  low gate, carries its own exact-substring roadmap quote, and the LLM
  adjudicator can never override it.
- Fixed the `latent_similarity = similarity` alias — now the JTBD sentence
  alone vs the same matched item.
- `tune_thresholds` no longer grid-searches the MISUNDERSTOOD constant:
  `framing_coverage = 0.5` is a majority, deliberately untuned.
- Tests: fire-and-cite, **flip** (adding a job-covering item turns the verdict
  off), **swap** (asymmetry, not magnitude), ineligibility of inseparable
  framings, verdict order, probe determinism. 82/82 green offline, ruff clean.

## Numbers others depend on — CORRECTS the "1 of 34" in older docs
Real corpus (2,974 signals / 774 roadmap items, `--as-of 2026-08-01`), current
6-need output:

| retrieval pool | MISUNDERSTOOD fires |
|---|---|
| 5 | 0 |
| **10 — pre-registered default, SHIPPING** | **0** · runner-up "Dependable account…" sym 0.46 vs job 0.22 |
| 25 | 1 ("Lossless drafting…" sym 0.536) |
| 50 | 2 |

**Default stays 10.** It predates these measurements; moving it after seeing
what flips would fit the constant to the answer. Demo line: *"implemented,
proven reachable and discriminating by tests; at the pre-registered retrieval
depth nothing crosses the majority yet — here is the runner-up at 0.46 and
exactly which terms are missing."* Pool sensitivity is reported openly, not
hidden.

**Block E note:** the "1 of 34" figure in the brief/deck was the design-phase
prototype on the old 34-need corpus. Current measured truth is the table above
— use it for the ablation slide's final row, and note the prototype figure as
the design-phase measurement it was. Your 100%-adjudication must-ship is
currently satisfied vacuously (nothing ships as MISUNDERSTOOD); adjudicate the
runner-up anyway as the "why it missed the majority" exhibit.

## ⚠️ Honesty constraint for the deck → Block E, and the demo → Block D

The regenerated `examples/demo/` fixture now shows **all three verdicts,
including one MISUNDERSTOOD**, produced by the real engine over an *engineered
synthetic* corpus. The **real WordPress corpus still fires zero MISUNDERSTOOD**
at the pre-registered pool of 10.

Both facts are fine. Conflating them is not. The deck and the live demo must
never let a judge infer the real run produced a MISUNDERSTOOD. Say it plainly:
*"the mechanism is proven end-to-end on a corpus built to exercise it; on the
real 2016–17 WordPress snapshot nothing crosses the majority — here is the
runner-up at 0.46 and the two terms it is missing (`sign`, `cannot`)."*
That is a stronger answer than a fabricated fire, and it is checkable.

## Decision issued → Block D (priority shape)

**The `PriorityMetadata` mapping is canonical; `gaps.py` will not accept
string priorities.** `src/schema.py` already defines the shape, and coercing a
bare string would hide exactly the schema drift your fixture audit caught.
What changed on `main` for you: `priority_is_low` now fails **loud and
actionable** on a string priority (ValueError naming the item, the canonical
shape, and the fix) instead of an opaque TypeError from a helper. Regenerate
the fixture with mapping-form priorities and the engine will take it —
and per your own note, add the `Gap.model_validate` test over
`examples/demo/top_gaps.json` when you do, or it drifts again.

## Blocked / need from others
- **Block B**: richer, more contrastive `symptom`/`jtbd_statement` text raises
  K (now 4–6) and coverage at any pool — the legitimate lever. "Reliable more"
  is auto-ineligible (K=0) but should die at the source.
- **Repo owner**: Block E needs the real artifacts (`gaps.json`, `needs.json`,
  `roadmap.json`) to grow the worklist from 9 to 30 pairs — they contain
  verbatim review text, so **file-transfer them directly; never commit them**.
