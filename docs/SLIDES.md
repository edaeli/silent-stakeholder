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
- **Shipped fix** (`docs/status/BLOCK-C.md`, superseding an earlier "1 of 34" design-phase prototype
  number): reformulating the comparison as disjoint, IDF-weighted framing probes + one-sided majority
  coverage. On the *real WordPress* corpus (2,974 signals / 774 roadmap items, 6-need output) at the
  **pre-registered, shipping retrieval pool of 10: MISUNDERSTOOD fires 0 times.** The runner-up
  ("Dependable account…") sits at symptom similarity 0.46 vs. job similarity 0.22 — close, but under
  the majority; still pending its full text to adjudicate properly. Full pool-sensitivity table in §5.
- **Real, verified illustration (demo corpus, not WordPress):** block-d's `src.run analyze` run over
  synthetic ExamplePress data shipped one genuine MISUNDERSTOOD verdict — "Recoverable media uploads"
  matched to a roadmap item that only warns about a failed upload (100% symptom-term coverage, 0%
  job-term coverage, both measured the same way). Hand-checked and agreed with in
  `docs/MISUNDERSTOOD_REVIEW.md` — this is what "walk me through a MISUNDERSTOOD gap" should point to
  on stage, clearly labeled as the demo corpus, not WordPress.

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

Two ablations, both real, both openly reported. The first is the representation fix (why the branch
is reachable at all); the second is retrieval-pool sensitivity on the *current* corpus (why nothing
ships as MISUNDERSTOOD today, and exactly how close it comes).

**a) Representation — why MISUNDERSTOOD was unreachable, and what fixed it**
(design-phase measurement, old 34-gap corpus, `docs/blocks/BLOCK-E.md`):

| Method | Times MISUNDERSTOOD fired | Why |
|---|---|---|
| Original (`symptom_sim − latent_sim`) | 0 of 34 | Structurally impossible — `symptom` and `jtbd_statement` embed to nearly the same vector, so the delta is never positive. |
| Fix the argmax bug, raw cosine | 0 of 34 | Argmax bug fixed, but probe-length bias survives — longer roadmap text still wins the comparison regardless of fit. |
| Row z-normalized cosine | 34 of 34 | Over-corrects — degenerates into firing on *every* gap, which is exactly as useless as never firing. |
| Framing word-coverage, majority threshold | shipped (see table b) | Compares which side's framing words the matched roadmap item's text actually covers, not raw embedding distance. |

**b) Retrieval-pool sensitivity — current measured truth**
(current corpus: 2,974 signals / 774 roadmap items, 6-need output, `docs/status/BLOCK-C.md`; this
table **supersedes** the "1 of 34" prototype number that appeared in an earlier draft of this deck):

| Retrieval pool | MISUNDERSTOOD fires |
|---|---|
| 5 | 0 |
| **10 — pre-registered default, SHIPPING** | **0** — runner-up "Dependable account…" symptom 0.46 vs. job 0.22 |
| 25 | 1 ("Lossless drafting…" symptom 0.536) |
| 50 | 2 |

Table (a) is the direct rebuttal to "you tuned a knob until MISUNDERSTOOD lit up" — two plausible
fixes were tried and rejected because they were still degenerate, and the shipped approach changed
the *representation*, not a threshold. Table (b) is the direct rebuttal to "did you just widen the
pool until it fired" — the pool size was pre-registered *before* these measurements, and moving it
now would be exactly that. Line to use on stage: *"implemented, proven reachable and discriminating
by tests; at the pre-registered retrieval depth nothing crosses the majority yet — here is the
runner-up at 0.46 and exactly which terms are missing."*

**Source:** `docs/status/BLOCK-C.md` (integration lead), correcting `docs/blocks/BLOCK-E.md`'s
earlier design-phase number. Not independently re-derived on this machine — re-verify against a live
run before the actual defense if time allows (`python -m src.run analyze ...` as in §4, then inspect
`symptom_similarity`/`latent_similarity` per gap in the output).

---

## 6. Known limitations (say these before asked)

- **We are not pursuing calibration.** `docs/blocks/BLOCK-E.md`'s explicit call: 100+ blind labels
  costs more time than this sprint has. We ship an honest **uncalibrated evidence score** everywhere
  — artifact and UI both say so — and put the effort into 100%-adjudicating MISUNDERSTOOD instead.
  That is a genuine rigor position, not a shortcut: "we did not claim calibration we did not earn."
- **On the real WordPress corpus, nothing ships as MISUNDERSTOOD at the current retrieval depth.**
  At the pre-registered pool of 10, MISUNDERSTOOD fires 0 times there. Don't overstate this as "the
  branch doesn't work": tests prove it fires and discriminates (flip/swap cases), the WordPress
  runner-up sits at 0.46 vs. 0.22 (one clear step from the majority, still pending its full text to
  adjudicate), and — separately — the demo corpus already shipped a real, hand-checked MISUNDERSTOOD
  verdict (§4) proving the mechanism works end to end on genuine pipeline output.
- **Demo fixture bug: fixed.** `examples/demo/gaps.json` used to assert a MISUNDERSTOOD verdict on
  rows whose fields didn't even match the real `Gap` schema — found while hand-checking
  (`docs/MISUNDERSTOOD_REVIEW.md`), independently confirmed and extended by block-d (three more
  crash-level bugs), and fixed by regenerating the fixture from the real pipeline
  (`examples/regenerate_demo.py`), with regression tests added so it can't drift back silently.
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
- Design-phase representation ablation (34 gaps, 21/13/0 split, table 5a): `docs/blocks/BLOCK-E.md`.
- Current retrieval-pool-sensitivity table (5b, 2,974 signals / 774 roadmap items, supersedes the
  "1 of 34" prototype figure): `docs/status/BLOCK-C.md`, dated 2026-07-31.
- Ablation/evaluation metric definitions: `docs/EVALUATION_PROTOCOL.md`.
- MISUNDERSTOOD hand-check + runner-up exhibit: `docs/MISUNDERSTOOD_REVIEW.md`,
  `eval/demo_fixture_misunderstood_review.json`.
- Calibration policy: `docs/blocks/BLOCK-C.md` ("Calibration policy — fixed, do not change it"),
  `docs/blocks/BLOCK-E.md` mission.
- Verdict tree / confidence mechanics: `.claude/skills/gap-verdict-calibration/SKILL.md`, `PLAN.md` §3.
