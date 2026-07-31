# Defense drill — results (2026-07-31, block-e pass, updated with a real run)

Per `docs/blocks/BLOCK-E.md` mission step 5 and `.claude/skills/defense-drill`:
run the drill against the *current* state, answer what we can with a real
mechanism, and hand the lead an explicit list of what we still can't answer.
Finding the gaps now is cheap; finding them on stage is not.

**Update on method:** the first pass of this drill couldn't do step 1
("freeze a run") for lack of data/credentials. That's resolved — this pass
ran the real deterministic pipeline locally (`src.ingest` + `src.run analyze
--embedding hashing --mode exploratory_snapshot`, no Gemini needed) against
the real WordPress corpus. Ingestion counts (2,974 signals / 774 roadmap
items) independently match `docs/status/BLOCK-C.md` exactly, on a second
machine — good confirmation the pipeline is deterministic as claimed.
**Nothing from this run is committed** (`data/CLAUDE.md` boundary); the
numbers below are aggregate facts and public roadmap text only, never raw
review quotes.

---

## The four core questions

### 1. "Why is this #1?"

**Answerable now.** Real top-5, ranked:

| Rank | Verdict | Need | Matched roadmap item (public, open, low priority) |
|---|---|---|---|
| 1 | IGNORED | Dependable account and self-hosted access | "Site Picker screen duplicated instance in back stack" |
| 2 | UNDER-PRIORITIZED | Recoverable media uploads | "Slow thumbnail loading time when selecting media..." |
| 3 | IGNORED | Lossless drafting and publishing | "Jetpack Android app cannot upload media or display Media Library..." |
| 4 | UNDER-PRIORITIZED | Flexible mobile formatting and customization | "History: Initial revision is not recorded" |
| 5 | UNDER-PRIORITIZED | Unambiguous multi-site management | "Remote Preview operation and Progress Dialog management" |

"Why #1": *"Dependable account and self-hosted access" ranks first by
opportunity score (13.47, highest of the six) combined with its verdict —
the closest roadmap match (similarity 0.345) sits below τ_low (0.38), so no
item materially covers it: IGNORED. It isn't the most bluntly frequent
complaint category; it wins on unmet-need weight, not volume — the direct
answer to "you just counted complaints."* Confidence is `null` on every gap
(no calibration this sprint, by design) so ranking uses the uncalibrated
evidence score × opportunity, stated as such.

### 2. "Defend this confidence."

**Answerable, and it's a strength, not a weakness:** "We are not claiming a
calibrated probability this sprint. `docs/blocks/BLOCK-E.md`'s explicit
decision: 100+ blind labels costs more time than we have, so every gap ships
an honest **uncalibrated evidence score** — confirmed `null` on every real
gap in this run, not just claimed in docs. We put the saved effort into
100%-adjudicating MISUNDERSTOOD instead." Then decompose: feature vector is
`volume`, `source_diversity`, `consistency`, `method_agreement`,
`self_consistency` → `sigmoid(Σ wᵢ·featureᵢ)` — never a model's verbalized
percentage.

### 3. "Here's a gap you missed — why?"

**Fully answerable now**, with a real example ready to use: there is a real
**6th need, "Reliable more,"** that didn't make the top 5. Live answer:
*"It's rank #6, lowest opportunity score (7.83) of the six, and its symptom
and job text share too much vocabulary to even attempt the MISUNDERSTOOD
framing test — ineligible by construction, not a bug. Here's exactly why it
sits below the cut."* That is the "principled cut beats claimed omniscience"
answer, verified, not hypothetical.

For MISUNDERSTOOD specifically: "At the pre-registered retrieval pool of 10,
MISUNDERSTOOD fires 0 times on the real WordPress corpus — confirmed
independently on a second machine. The closest gap ('Dependable account...')
sits at 46% symptom-term coverage vs. 22% job-term coverage, short of the
50% majority on either side, and its overall similarity is also below τ_low,
so it's IGNORED, not a near-miss MISUNDERSTOOD. We pre-registered pool 10
before measuring, so we're not moving it to manufacture a hit."

### 4. "How do I know you didn't make this up?"

**Answerable as a mechanism, and now spot-checkable:** ID-constrained
generation → code-side ID-subset check → quote-back verification against
immutable signal text → adversarial critique pass. `out/verification.json`
exists in this run and every gap in `out/gaps.json` carries
`critique: DEFENSIBLE`. We still won't paste a verbatim review quote here
(licensing boundary — `docs/CLAUDE.md` rule 3), but the mechanism is real
and its output is inspectable by whoever holds the run.

---

## Trap table, answered against current state

| Trap | Our current answer |
|---|---|
| "You just counted complaints" | Real answer now available: rank #1 ("Dependable account...") wins on opportunity score, not complaint volume; rank #6 ("Reliable more") shows the cut mechanism explicitly. |
| "3,200 reviews is small" | 3,200 WordPress rows → 2,974 deterministic signals after dedup — independently reproduced this pass. Still no calibration curve to show (not attempting calibration this sprint, stated up front). |
| "Reviews are 2016–17, roadmap is current" | Pre-empted honestly: "historical-to-archive analysis." **Now answerable**: all 6 matched roadmap items are `state=open` — 0 closed. A decade later, WordPress still hasn't shipped or closed anything against these six themes. |
| "Your LLM hallucinates" | Four stacked defenses, and `out/verification.json` + `critique: DEFENSIBLE` on every gap exist in a real run this pass. |
| "Sarcasm/duplicates/contradictions" | `consistency` feature (`cons`) is present and populated on every real gap (0.87-0.9 range observed) — designed so surviving contradiction raises confidence, not hides it. |
| "This is just semantic search" | Strongest pre-empt, unchanged: the framing-coverage gate is symmetric and deterministic (`metadata.framing`), and raw-cosine/z-normalized-cosine were tried and rejected as degenerate before shipping it. |

---

## Block-E-specific questions to expect

- **"Why is MISUNDERSTOOD 0 on WordPress?"** → Tested and reachable
  (flip/swap tests pass in `tests/test_gaps.py`), confirmed 0/6 on this real
  run independently, closest gap is IGNORED not a near-miss MISUNDERSTOOD
  once you check its actual similarity gate.
- **"You said 100% MISUNDERSTOOD adjudication — show me."** → True two ways
  now: vacuously true on WordPress (0 ship), and genuinely true on the demo
  corpus (1 ships, hand-checked and agreed with — `docs/MISUNDERSTOOD_REVIEW.md`).
- **"30 labels — show me."** → Done. `eval/labeling_worklist.json` has the
  real 30-pair target, generated from this run's `out/{gaps,needs,roadmap}.json`.
  Not yet labeled by two humans (that's the next step, not a data problem).
- **"What does the demo actually show?"** → Fixed: block-d regenerated it
  from real pipeline code (commit `3830175`), regression-tested so it can't
  drift back.
- **"Did you run this on PPSSPP?"** → Yes, and be ready for the honest
  follow-up: 14 of 15 needs came back as "Reliable `<word>`" junk (93%),
  the exact praise-cluster bug block-b fixed on WordPress, not generalized.
  **Don't present PPSSPP as a scale win.** The correct answer is "we ran it,
  found a real generalization gap, and we're not hiding it" —
  `docs/SLIDES.md` §7.

---

## Unanswered questions still open

Much shorter list now:

1. **The 30-pair worklist isn't labeled yet.** Data exists; the two-human
   independent-labeling step (`docs/LABELING_INSTRUCTIONS.md`) still needs
   doing before the demo.
2. **PPSSPP's junk-need regression needs an owner.** Run, and it surfaced a
   real bug (14/15 needs junk) rather than validating scale. Someone
   (block-b, or the lead) needs to decide: fix it before the demo, or drop
   the PPSSPP appendix from the deck entirely rather than present a broken
   result.
3. **No live fabrication-test walkthrough has been rehearsed on stage** —
   the mechanism and a real `out/verification.json` both exist now, but
   nobody has practiced opening one and reading it live under time pressure.
4. **This run used the deterministic/no-LLM path** (`--embedding hashing`,
   no `--llm`). The Gemini-adjudicated ambiguous-band path and self-consistency
   feature haven't been exercised on real data by block-e — worth confirming
   whoever runs the credentialed version gets a consistent verdict split.
