# The Silent Stakeholder — judge deck

Speaker notes inline. Cadence matches `docs/DEMO_SCRIPT.md` (5-minute walkthrough) plus the
sections a judge panel will specifically probe. Every number below either comes from a cited
project doc/file or is explicitly marked **TBD — pending real run**; nothing here is invented for
the deck.

---

## 1. Problem

Roadmaps represent the stakeholders who show up: the ones who file tickets, join calls, get a
seat in sprint planning. There is a silent stakeholder who never does that — the user whose real
need only shows up as a second-order pattern across reviews. Counting complaints finds the vocal
stakeholder again. The task is to find the one who never spoke up in roadmap language, and prove
it from data, not vibes.

---

## 2. Scope

- **Product:** WordPress for Android (`org.wordpress.android`, `wordpress-mobile/WordPress-Android`).
  PPSSPP is the scale-robustness appendix (§7).
- **Review corpus:** `sealuzh/app_reviews` — 288,065 reviews / 395 apps, crawled ~2016–2017.
  Locally profiled: **3,200 WordPress Android rows → 2,974 deterministic signals** after collapsing
  226 exact text-and-rating duplicates (source: `README.md`).
- **Roadmap:** GitHub issues + milestones for `wordpress-mobile/WordPress-Android`, pull requests
  dropped per the ingestion contract (`CLAUDE.md` invariant 4).
- **Time-scope honesty:** the reviews are historical; a 2026 GitHub snapshot cannot prove a 2016–17
  need was *ignored* today. Every run declares one of `exploratory_snapshot` /
  `historical_archive_check` / `current_opportunity` / `demo_fixture` (`docs/EVALUATION_PROTOCOL.md`).
  We say this before a judge asks it.

---

## 3. Method (why this beats "counted complaints")

```
signals.json + roadmap.json → needs.json → gaps.json → (verify) → top_gaps.json
```

1. **Cluster → ABSA → second-order LLM lift.** One LLM call per *cluster*, not per review, producing
   `{latent_need, jtbd_statement, kano_class, symptom, supporting_signal_ids}`. Frequency is one
   confidence feature, not the answer.
2. **Deterministic verdict gate.** `s* = max cosine(need, roadmap_item)`. Below `τ_low` → IGNORED.
   Above `τ_high`, compare `symptom_similarity` vs `latent_similarity`: a large gap → MISUNDERSTOOD
   (roadmap addresses the words, misses the job); otherwise UNDER-PRIORITIZED or COVERED. Only the
   ambiguous middle band goes to an LLM adjudicator, and it must cite the roadmap ID + quote.
3. **Anti-hallucination, stacked.** ID-constrained generation → code-side ID-subset check →
   quote-back verification against immutable signal text → adversarial critique pass
   (DEFENSIBLE / WEAK / UNSUPPORTED).
4. **Confidence is feature-derived, never a model's verbalized %.** `volume`, `source_diversity`,
   `consistency`, `method_agreement`, `self_consistency` → `sigmoid(Σ wᵢ·featureᵢ)` → calibrated only
   with held-out human labels.

---

## 4. Top-gap walkthrough

**Status: pending a real run.** No `out/gaps.json` exists on this machine yet — ingestion (M1) and a
real M2/M3 pass haven't been executed here. `CLAUDE.md`'s reconciliation note records that a prior
deterministic WordPress run produced **five framed needs with IGNORED and UNDER-PRIORITIZED
verdicts** (notably *no* MISUNDERSTOOD verdict in that run), but that run's artifacts aren't present
on disk to walk through live, and the checked-in `examples/demo/gaps.json` is a **synthetic fixture**
flagged for regeneration (§6). Until a real run lands, this slide shows the *shape* of the
walkthrough, not real numbers:

> latent JTBD → distinct signal count → exact quotes → closest roadmap match → deterministic verdict
> inputs (`s*`, `symptom_similarity`, `latent_similarity`) → opportunity score → confidence
> (calibrated or explicitly uncalibrated) → final rank.

Live re-run command once real output exists (`README.md`):
```
python -m src.run analyze --input-dir data/processed/wordpress-open --out-dir out \
  --embedding hashing --mode exploratory_snapshot --as-of 2026-07-31T00:00:00Z
```

---

## 5. Ablation table

What each stage actually buys, isolated. Every row states the mechanism that produces it — no cell
here is a guess. **All outcome cells are TBD pending a real WordPress run**; per
`docs/EVALUATION_PROTOCOL.md` / `eval/CLAUDE.md`, we do not print a number we haven't earned, and
that discipline applies to this table too.

| # | Configuration | How to produce it | Evidence trace validity | Verdict macro F1 | ECE | Brier | Precision@5 |
|---|---|---|---|---|---|---|---|
| 0 | **Full pipeline** (cluster + ABSA + JTBD/Kano LLM lift, verify+quote-check, feature-derived + calibrated confidence) | `src.run analyze` default config | TBD | TBD | TBD | TBD | TBD |
| 1 | **− JTBD/Kano reframe** (rank by raw cluster complaint frequency instead of latent need + opportunity score) | Skip stage 1c in `needs.py`; rank on `volume` alone | TBD | TBD | n/a | n/a | TBD |
| 2 | **− verify/quote-check** (skip ID validation + quote-back) | Run `rank.py` directly on `gaps.json`, bypass `verify.py` | TBD (expect a measurable drop) | n/a | n/a | n/a | TBD |
| 3 | **− calibration** (raw `sigmoid` feature score reported instead of Platt/isotonic-mapped probability) | Omit `--labels eval/dev_labels.json` | n/a | n/a | TBD (expect worse than row 0) | TBD (expect worse) | TBD |
| 4 | **− self-consistency** (single LLM sample instead of N=3–5 independent calls for the `self_consistency` feature) | Set self-consistency sample count to 1 in `config/pipeline.json` | n/a | n/a | TBD | TBD | TBD |

Row 1 is the direct answer to "you just counted complaints" — it should visibly under-rank needs
that only look important by volume. Row 2 is the direct answer to "could the LLM hallucinate this"
— it isolates what the verify stage catches. Rows 3–4 are the direct answer to "defend this
confidence number."

**Owner note (block-c / gap-calibrator):** this table is ready to fill in the moment
`eval/dev_labels.json` clears the labeling-protocol thresholds and a real `out/gaps.json` exists —
wire it to `docs/EVALUATION_PROTOCOL.md`'s metric definitions directly, don't redefine them here.

---

## 6. Known limitations (say these before asked)

- **Demo fixture bug (in progress, block-d):** `examples/demo/gaps.json` currently asserts a
  MISUNDERSTOOD verdict on rows whose fields don't even match the real `Gap` schema
  (`src/schema.py`) — the current code could not have produced that row. See
  `eval/MISUNDERSTOOD_REVIEW.md` for the hand-check. Being fixed by regenerating the demo from a
  real pipeline run, not by hand-editing the fixture.
- **No real run on this machine yet.** Sections 4–5 above are the *shape* of the argument, not
  populated numbers. `out/` and `data/processed/` are empty except `.gitkeep`
  (data redistribution boundary — see `CLAUDE.md`).
- **Historical review vintage.** 2016–2017 reviews vs. a 2026 roadmap snapshot. Framed as
  historical-to-archive analysis, not present-day market research (`docs/DEFENSE_PLAYBOOK.md`).
- **Calibration honesty gate.** Below the labeling-protocol threshold (100 labels), confidence is
  reported as an **uncalibrated evidence score**, stated in the artifact and the UI, not just this
  deck.

---

## 7. Appendix — does it scale? (PPSSPP)

Same pipeline, same thresholds, same weights, run unchanged on `hrydgard/ppsspp`
(`org.ppsspp.ppsspp`, ~9,771 reviews, 1,358 open issues) — no per-app retuning. If it holds up
there without new calibration, that's the generalization argument, not a second training target.
Confidence on this run stays explicitly uncalibrated unless PPSSPP gets its own labeled dev set.

---

## Sources for every number on this deck

- Review/signal counts: `README.md` ("Real WordPress run" section).
- Deterministic-run claim (5 needs, IGNORED/UNDER-PRIORITIZED, no MISUNDERSTOOD): `CLAUDE.md`
  Codex reconciliation note, 2026-07-31.
- Ablation metric definitions: `docs/EVALUATION_PROTOCOL.md`.
- MISUNDERSTOOD hand-check: `eval/MISUNDERSTOOD_REVIEW.md`,
  `eval/demo_fixture_misunderstood_review.json`.
- Verdict tree / confidence mechanics: `.claude/skills/gap-verdict-calibration/SKILL.md`, `PLAN.md` §3.
