# Defense drill — results (2026-07-31, block-e pass)

Per `docs/blocks/BLOCK-E.md` mission step 5 and `.claude/skills/defense-drill`:
run the drill against the *current* state, answer what we can with a real
mechanism, and hand the lead an explicit list of what we can't answer yet.
Finding the gaps now is cheap; finding them on stage is not.

**Caveat on method:** the drill protocol's step 1 is "freeze a run: `python -m
src.run all`." This machine has no dataset, no GitHub token, and no Gemini
credentials, so that step isn't possible from here. Everything below is
rehearsed against the numbers already on record in `docs/status/BLOCK-C.md`
and `docs/SLIDES.md` — not a fresh live run. Re-run this drill for real once
someone with the data can execute step 1.

---

## The four core questions

### 1. "Why is this #1?"

**We cannot answer this yet.** We do not have `out/top_gaps.json` or any
ranked list from the current 6-need corpus — only two individual data points
(the MISUNDERSTOOD runner-up "Dependable account..." at symptom 0.46/job
0.22, and "Lossless drafting..." as the need that crosses the majority at
retrieval pool 25). We know `score = calibrated_confidence × opportunity/20`
is the formula (`PLAN.md` §3), but not a single computed score for the
current corpus. **This is the single biggest hole in the current defense** —
see the unanswered-questions list below.

### 2. "Defend this confidence."

**Answerable, and it's a strength, not a weakness:** "We are not claiming a
calibrated probability this sprint. `docs/blocks/BLOCK-E.md`'s explicit
decision: 100+ blind labels costs more time than we have, so every gap ships
an honest **uncalibrated evidence score**, stated in the artifact and the UI.
We put the saved effort into 100%-adjudicating MISUNDERSTOOD instead." Then
decompose: feature vector is `volume`, `source_diversity`, `consistency`,
`method_agreement`, `self_consistency` → `sigmoid(Σ wᵢ·featureᵢ)`
(`.claude/skills/gap-verdict-calibration`) — never a model's verbalized
percentage, feature-derived regardless of calibration status.

### 3. "Here's a gap you missed — why?"

**Partially answerable.** We can answer for MISUNDERSTOOD specifically: "At
the pre-registered retrieval pool of 10, MISUNDERSTOOD fires 0 times. Widen
the pool to 25 and one gap crosses ('Lossless drafting...'); widen to 50 and
two do. We pre-registered pool 10 before measuring this, so moving it now
would be exactly the 'tuned it until it looked good' failure a judge is
listening for — we're not moving it." For any gap *outside* the
MISUNDERSTOOD question, **we cannot re-run live from this machine** and don't
have the full ranked list to point to a specific rank/score. Say so plainly;
don't improvise evidence.

### 4. "How do I know you didn't make this up?"

**Answerable as a mechanism, not yet as a live demo.** The four stacked
defenses are real and testable in principle (ID-constrained generation →
code-side ID-subset check → quote-back verification against immutable signal
text → adversarial critique pass), and `docs/status/BLOCK-C.md` reports
82/82 tests green offline, ruff clean, including flip/swap tests that prove
the MISUNDERSTOOD branch discriminates rather than being silently broken.
**We cannot open a specific signal ID and read its verbatim quote from this
machine** — no `out/verification.json`, no signals data. Cite the mechanism
and the test count; don't fabricate a quote to fill the gap.

---

## Trap table, answered against current state

| Trap | Our current answer |
|---|---|
| "You just counted complaints" | Lens/JTBD breakdown exists as a method (`PLAN.md` §3, `.claude/skills/latent-need-method`), but we don't have a current low-frequency-high-rank example to point to — no ranked output. **Gap**, see below. |
| "3,200 reviews is small" | Real, sourced number (`README.md`): 3,200 WordPress rows → 2,974 deterministic signals after dedup. No cluster-size distribution or calibration curve exists to show yet — we are explicitly not calibrating this sprint, so lead with that decision instead of dodging. |
| "Reviews are 2016–17, roadmap is current" | Pre-empted honestly: "historical-to-archive analysis," never "the team ignored this" (`docs/CLAUDE.md` rule 2). We don't yet have a count of "how many gaps map to still-open issues" — **gap**. |
| "Your LLM hallucinates" | Four stacked defenses (mechanism, not a promise) + 82/82 tests. No live fabrication-test demo ready from this machine. |
| "Sarcasm/duplicates/contradictions" | `consistency` feature is designed to measure this and count it as a strength (surviving contradiction raises confidence), per the confidence feature vector. We have no example gap to show this on yet. |
| "This is just semantic search" | Real answer: the verdict tree, the seven lenses, and the framing-word-coverage gate are all outside raw embedding similarity — and `docs/status/BLOCK-C.md` explicitly rejected raw-cosine and z-normalized-cosine as degenerate before shipping the framing approach. This is our strongest pre-empt; lead with it if asked. |

---

## Block-E-specific questions to expect

- **"Why is MISUNDERSTOOD 0?"** → Answered in §1/§3 above: tested and
  reachable (flip/swap tests pass), one clear step from firing at the
  pre-registered depth (runner-up 0.46/0.22 vs. majority), not moving the
  threshold post hoc.
- **"You said 100% MISUNDERSTOOD adjudication — show me."** → Vacuously
  true today (0 ship). We adjudicate the runner-up as a "why it missed"
  exhibit instead, blind question answered once we have its full text
  (currently blocked — `docs/status/BLOCK-E.md`).
- **"Only 9 of 30 labels?"** → True, and explained: blocked on real
  `out/gaps.json`/`roadmap.json` (verbatim review text, can't be committed,
  needs direct file-transfer). The 9 are demo-fixture practice pairs, not
  counted toward calibration — and we're not calibrating this sprint anyway.
- **"What does the demo actually show?"** → Currently risky: the checked-in
  `examples/demo/gaps.json` asserts a MISUNDERSTOOD verdict using fields that
  don't exist on the real `Gap` schema (`docs/MISUNDERSTOOD_REVIEW.md`) —
  block-d is regenerating it. Don't demo the old fixture as-is.

---

## Unanswered questions handed to the lead

In priority order — the first one is load-bearing for the entire "why is
this #1" defense:

1. **No ranked output exists that block-e can read.** We need
   `out/top_gaps.json` (or equivalent) from the current 6-need corpus to
   answer "why #1," "why not gap X," and to pick a real low-frequency/
   high-rank example against "you just counted complaints." Without it, the
   single most-asked question in the whole rubric has no answer.
2. **We don't know the current corpus's full verdict breakdown.** We have
   MISUNDERSTOOD's pool-sensitivity table but not the IGNORED /
   UNDER-PRIORITIZED counts for the current 6-need output (the 21/13/0 split
   on record is the *old* 34-need corpus, now stale).
3. **The MISUNDERSTOOD runner-up's full text is still missing** — only a
   truncated name and two similarity numbers. Needed to actually answer the
   blind adjudication question, not just gesture at it.
4. **No count of "gaps mapping to still-open issues"** exists yet, which is
   the strongest available rebuttal to the 2016–17-vintage trap.
5. **PPSSPP appendix has not actually been run.** If a judge asks "did you
   run this on PPSSPP," today's honest answer is "not yet" — decide whether
   to run it before the demo or drop the slide's implied claim.
6. **No live fabrication-test or quote-verification demo is ready** from any
   machine currently in this conversation — needs whoever holds the real
   artifacts to rehearse it end to end at least once before stage.
