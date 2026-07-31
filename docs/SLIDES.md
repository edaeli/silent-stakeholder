# The Silent Stakeholder — judge deck

Speaker notes inline. Cadence matches `docs/DEMO_SCRIPT.md` (5-minute walkthrough) plus the
sections a judge panel will specifically probe. Every number below cites a project doc/file. Numbers
attributed to the team's own written briefs (`docs/blocks/BLOCK-C.md`, `docs/blocks/BLOCK-E.md`) are
real measurements from their diagnostic work, not independently re-run on this machine — flagged
where that matters. Nothing here is invented for the deck.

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
  dropped per the ingestion contract (`CLAUDE.md` invariant 4). Only ~3.1% of 769 open issues carry a
  milestone (`docs/blocks/BLOCK-C.md`) — priority signal is genuinely sparse; that's why
  UNDER-PRIORITIZED has a ceiling, not a bug in our counting.
- **Time-scope honesty:** the reviews are historical; a 2026 GitHub snapshot cannot prove a 2016–17
  need was *ignored* today. Every run declares one of `exploratory_snapshot` /
  `historical_archive_check` / `current_opportunity` / `demo_fixture` (`docs/EVALUATION_PROTOCOL.md`).
  We say this before a judge asks it, always as "no matching artifact in the inspected public scope,"
  never "the team ignored this" (`docs/CLAUDE.md` rule 2).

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
   `consistency`, `method_agreement`, `self_consistency` → `sigmoid(Σ wᵢ·featureᵢ)`.

---

## 4. Top-gap walkthrough

No `out/gaps.json` exists on *this* machine (ingestion output isn't redistributed — `CLAUDE.md` data
boundary), so this walkthrough is assembled from the team's own written diagnostic record, not a
live re-run here:

- **Diagnosed baseline** (`docs/blocks/BLOCK-C.md`, over 2,974 signals): **34 gaps — 21 IGNORED / 13
  UNDER-PRIORITIZED / 0 MISUNDERSTOOD.** MISUNDERSTOOD was unreachable *by construction*: `symptom`
  and `jtbd_statement` were embedding to nearly the same vector, so `symptom_sim − latent_sim` was
  never positive — a representation bug, not a threshold to tune.
- **Shipped fix** (`docs/blocks/BLOCK-E.md` ablation, §5 below): reformulating the comparison as
  framing word-coverage with a majority threshold gets MISUNDERSTOOD to fire **1 of 34**,
  hand-confirmed. That specific gap's need/roadmap pair isn't in a file this deck can read (real-run
  output, not committed) — **its 100%-required blind adjudication is still open**, tracked in
  `docs/MISUNDERSTOOD_REVIEW.md`.

Shape of the per-gap walkthrough once the live data is on screen:

> latent JTBD → distinct signal count → exact quotes → closest roadmap match → deterministic verdict
> inputs (`s*`, `symptom_similarity`, `latent_similarity`) → opportunity score → confidence
> (feature-derived, explicitly uncalibrated — §6) → final rank.

Live re-run command (`README.md`):
```
python -m src.run analyze --input-dir data/processed/wordpress-open --out-dir out \
  --embedding hashing --mode exploratory_snapshot --as-of 2026-07-31T00:00:00Z
```

---

## 5. Ablation table — the MISUNDERSTOOD fix, measured

This is the table `docs/blocks/BLOCK-E.md` specifies as the must-ship answer to *"did you just tune
it until it looked good?"* — every row is a real method variant tested against the same 34-gap run,
counting how often MISUNDERSTOOD actually fired:

| Method | Times MISUNDERSTOOD fired | Why |
|---|---|---|
| Original (`symptom_sim − latent_sim`) | 0 of 34 | Structurally impossible — `symptom` and `jtbd_statement` embed to nearly the same vector, so the delta is never positive. |
| Fix the argmax bug, raw cosine | 0 of 34 | Argmax bug fixed, but probe-length bias survives — longer roadmap text still wins the comparison regardless of fit. |
| Row z-normalized cosine | 34 of 34 | Over-corrects — degenerates into firing on *every* gap, which is exactly as useless as never firing. |
| **Framing word-coverage, majority threshold** | **1 of 34 — hand-confirmed** | **Shipped.** Compares which side's framing words the matched roadmap item's text actually covers, not raw embedding distance. |

Rows 1–3 are the direct rebuttal to "you tuned a knob until MISUNDERSTOOD lit up" — they show two
plausible fixes that were tried and rejected because they were still degenerate, and the shipped
approach changed the *representation*, not a threshold. Row 4 is the one gap whose blind adjudication
is still open (§4, `docs/MISUNDERSTOOD_REVIEW.md`).

**Source:** `docs/blocks/BLOCK-E.md`, written by the integration lead alongside the `src/gaps.py`
fix (`docs/blocks/BLOCK-C.md`). Not independently re-derived on this machine — re-verify against a
live run before the actual defense if time allows (`python -m src.run analyze ...` as in §4, then
inspect `symptom_similarity`/`latent_similarity` per gap in the output).

---

## 6. Known limitations (say these before asked)

- **We are not pursuing calibration.** `docs/blocks/BLOCK-E.md`'s explicit call: 100+ blind labels
  costs more time than this sprint has. We ship an honest **uncalibrated evidence score** everywhere
  — artifact and UI both say so — and put the effort into 100%-adjudicating MISUNDERSTOOD instead.
  That is a genuine rigor position, not a shortcut: "we did not claim calibration we did not earn."
- **The must-ship has one open item.** Two MISUNDERSTOOD rows are hand-checked
  (`docs/MISUNDERSTOOD_REVIEW.md`), but both are from the synthetic demo fixture, not the real run.
  The real run's 1-of-34 MISUNDERSTOOD gap is still blocked on getting its need/roadmap pair handed
  to block-e — say this plainly if asked "have you adjudicated every MISUNDERSTOOD verdict."
- **Demo fixture bug (in progress, block-d):** `examples/demo/gaps.json` currently asserts a
  MISUNDERSTOOD verdict on rows whose fields don't even match the real `Gap` schema
  (`src/schema.py`) — independently confirmed while hand-checking (`docs/MISUNDERSTOOD_REVIEW.md`).
  Being fixed by regenerating the demo from a real pipeline run, not by hand-editing the fixture.
- **Historical review vintage.** 2016–2017 reviews vs. a 2026 roadmap snapshot. Framed as
  historical-to-archive analysis, not present-day market research (`docs/DEFENSE_PLAYBOOK.md`).

---

## 7. Appendix — does it scale? (PPSSPP)

Same pipeline, same thresholds, same weights, run unchanged on `hrydgard/ppsspp`
(`org.ppsspp.ppsspp`, ~9,771 reviews, 1,358 open issues) — no per-app retuning. If it holds up
there without new calibration, that's the generalization argument, not a second training target.
Confidence on this run stays explicitly uncalibrated, same as WordPress.

---

## Sources for every number on this deck

- Review/signal counts, priority-label sparsity: `README.md`, `docs/blocks/BLOCK-C.md`.
- Diagnosed-baseline and ablation numbers (34 gaps, 21/13/0 split, the 4-row MISUNDERSTOOD ablation):
  `docs/blocks/BLOCK-C.md`, `docs/blocks/BLOCK-E.md` — team's written record, not re-run here.
- Ablation/evaluation metric definitions: `docs/EVALUATION_PROTOCOL.md`.
- MISUNDERSTOOD hand-check + open blocker: `docs/MISUNDERSTOOD_REVIEW.md`,
  `eval/demo_fixture_misunderstood_review.json`.
- Calibration policy: `docs/blocks/BLOCK-C.md` ("Calibration policy — fixed, do not change it"),
  `docs/blocks/BLOCK-E.md` mission.
- Verdict tree / confidence mechanics: `.claude/skills/gap-verdict-calibration/SKILL.md`, `PLAN.md` §3.
