# BLOCK E — Labels, adjudication, and the story

**Branch:** `block-e` · **Repo:** https://github.com/GEV44/silent-stakeholder

You own, and may write, **only** these:

- `docs/**` (including `docs/status/BLOCK-E.md`)
- `eval/*.json` — label **data** only, never code
- `README.md`, `PLAN.md`

**Touch no source file. Touch no `.py` at all.** A pre-commit hook will block it.

---

## Mission

We have **zero human labels**, so `calibrated_confidence` is `null` on every gap.

We are **not** chasing a calibration curve — 100+ blind labels costs more time
than we have. We ship an honest **uncalibrated evidence score**, which is already
implemented and is a genuinely strong rigor position. Your job is to make that
position airtight, and to hand-check the verdicts we actually ship.

Read first: `.claude/skills/labeling-protocol/SKILL.md`.

## Do these in order

1. **Build a blind labeling worklist.** A flat CSV/JSON a human fills in without
   reading any code: the need statement, the candidate roadmap item, an empty
   judgment column, and one paragraph of instructions at the top. **The model's
   verdict must not be visible on the row** — seeing it first anchors the labeler
   and silently inflates any curve we later draw. Reuse the shape in
   `eval/labels.schema.json`.
2. **Get 30 rows labeled.** The repo owner and teammates fill them in. Stratify
   across all verdicts and across the score range — a set of only easy, confident
   rows teaches us nothing about the middle, which is exactly where a judge probes.
3. **Adjudicate 100% of MISUNDERSTOOD verdicts** once they exist. One blind
   question per row: *"Does this issue address what the user is trying to DO, or
   only what they reported happening?"* → `job` / `symptom_only` / `neither`.
   **This is the must-ship.** Bulk calibration is the nice-to-have. It gives us a
   quotable line: *"we hand-adjudicated 100% of MISUNDERSTOOD verdicts."*
4. **Write the deck.** It must include this ablation table — every number is
   measured, and the table is our answer to *"did you just tune it until it
   looked good?"*:

   | Method | Times MISUNDERSTOOD fired |
   |---|---|
   | Original (`symptom_sim − latent_sim`) | 0 of 34 — structurally impossible |
   | Fix the argmax bug, raw cosine | 0 of 34 — probe-length bias survives |
   | Row z-normalized cosine | 34 of 34 — degenerate the other way |
   | **Framing word-coverage, majority threshold** | **1 of 34 — hand-confirmed** |

5. **Run the defense drill** against the *current* state. List every question we
   cannot yet answer and give that list to the lead. Finding them now is cheap;
   finding them on stage is not.

## Definition of done

- A blind worklist exists that a non-coder can complete
- 30 labels collected, stratified, tuning and calibration rows kept separate
- Every shipped MISUNDERSTOOD verdict hand-adjudicated
- Deck complete, including the ablation table
- Unanswered-question list handed to the lead

## Claim scope — binds every word you write

Reviews are **2016–17**; the roadmap snapshot is **2026**; public GitHub issues
are a **planning proxy**, not the complete roadmap and not proof of internal
priority.

Always write *"no matching artifact in the inspected public scope"* — **never**
*"the team ignored this."* Overclaiming is the easiest way to lose the rigor half
of the score, and these judges build product for a living.

## Never claim calibration we did not earn

Below 100 adjudicated labels the artifact and the UI both say **uncalibrated**,
and we say it on stage before anyone asks. Honesty about a limitation costs one
sentence; a caught overclaim ends the review.
