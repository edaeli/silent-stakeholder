# BLOCK C — Gap verdicts and confidence calibration

> ## ⛔ LEAD-OWNED — do not pick this block up
>
> This lane belongs to the **integration lead (Claude Max), working on `main`**.
> There is no teammate branch for it. If you are a teammate reading this by
> mistake: your mission is in BLOCK-B, BLOCK-D, or BLOCK-E. The content below is
> kept as the lead's working brief.

**Branch:** `main` (lead) · **Repo:** https://github.com/GEV44/silent-stakeholder

You own, and may write, **only** these:

- `src/gaps.py`
- `src/confidence.py`
- `config/pipeline.json`
- `eval/` (all of it)
- `tests/test_gaps.py`, `tests/test_confidence.py`
- `docs/status/BLOCK-C.md` (yours alone)

Everything else belongs to another agent. `src/schema.py`, `src/config.py`,
`src/llm.py`, `src/io_utils.py`, `pyproject.toml` are **frozen** — if you need a
change there, write `docs/contracts/REQ-C-<n>-<slug>.md` and work around it. A
pre-commit hook will block out-of-lane commits.

---

## Mission

You own the two numbers judges attack hardest: **the verdict** and **the
confidence**. Both are currently broken.

**Defect 1 — `MISUNDERSTOOD` never fires.** Verified on the `a625923` run over
2,974 signals: 34 gaps split **21 IGNORED / 13 UNDER-PRIORITIZED / 0
MISUNDERSTOOD**. The UNDER-PRIORITIZED half was recently repaired and now works —
**do not regress it.** But two verdicts out of three still reads as a broken
branch, and MISUNDERSTOOD is the one judges find most interesting, because it is
the only verdict that says *the roadmap is looking at the wrong thing*.

> **Where to look:** MISUNDERSTOOD fires when
> `symptom_similarity − latent_similarity > symptom_delta`. Check whether that
> delta is ever positive in practice. If `symptom` and `jtbd_statement` embed to
> nearly the same vector, the delta is always ~0 and the branch is unreachable by
> construction — that is a *representation* bug, not a threshold to lower. Print
> the delta distribution across all 34 gaps before changing anything.
>
> Related context: only ~3.1% of the 769 open issues are milestone-assigned, so
> priority signals are sparse. That constrains how much UNDER-PRIORITIZED can grow.

**Defect 2 — `calibrated_confidence` is `null` everywhere**, because
`eval/dev_labels.json` does not exist. So there is no reliability diagram, and
"defend this confidence" is half the live score.

Read first: `.claude/skills/gap-verdict-calibration/SKILL.md` and
`.claude/skills/labeling-protocol/SKILL.md`.

## Calibration policy — fixed, do not change it

| Labels | What you may claim |
|---|---|
| 30–99 | Pilot error analysis only. Report **UNCALIBRATED** |
| 100–999 | Cross-fitted Platt scaling, with a small-sample warning |
| ≥1000 | Compare Platt vs isotonic by out-of-fold Brier/ECE |

**30 labels buys us nothing.** Target **100+** so Platt unlocks and we get a real
curve. The repo owner and three teammates are labeling too — coordinate through
`docs/status/BLOCK-C.md` so you are not all labeling the same pairs.

## Do these in order

1. **Diagnose before you touch a threshold.** Print, across all 34 gaps: the `s*`
   distribution, and the `symptom_similarity − latent_similarity` distribution. If
   that second delta is never positive, MISUNDERSTOOD is unreachable *by
   construction* and lowering `symptom_delta` will not help — the fix is that
   `symptom` and `jtbd_statement` are embedding too similarly. Report which it is.
   Do not paper over a representation bug by moving a number; that is the exact
   move a judge will catch.
2. **Protect what already works.** UNDER-PRIORITIZED currently fires on 13 gaps
   thanks to a recent repair. Add a regression test that asserts all three
   verdicts are reachable, so a future threshold tweak cannot silently collapse
   the distribution back to one verdict.
3. **Build the labeling harness first, then label.** Emit a stratified worklist of
   (need, roadmap) pairs as a simple CSV/JSON that four humans can fill in without
   reading any code. Label **before** seeing the model's verdict — reading the
   prediction first contaminates the label and silently inflates your curve.
   Stratify across all three verdicts and the whole confidence range. Keep the
   tuning subset **disjoint** from the calibration subset.
4. **Tune `low` / `high` / `symptom_delta`** on the tuning subset only. Record
   what set them — "we tuned these on held-out labels" is a far stronger answer
   than any default.
5. **Produce the reliability diagram** + ECE + Brier → `out/calibration.png`, once
   100+ labels exist. Below that, report **UNCALIBRATED** in both the artifact and
   the UI. Never claim calibration you did not earn; a caught overclaim ends the
   review.

## Definition of done

- `gaps.json` contains **all three verdicts**, each with a defensible example
- `out/calibration.png` exists — or UNCALIBRATED is shown honestly everywhere
- `$env:FIRECODE_OFFLINE="true"; python -m pytest -q` is green
- `python -m ruff check .` is clean

## What you must be able to defend on stage

> "Defend this confidence number."
> "Why is this IGNORED and not MISUNDERSTOOD?"

Keep the **full ranked list**, not just the top-k — Block D needs rank #6 and #7
with their numbers for the "here's a gap you missed" answer.

## Claim scope — applies to everything you write

Reviews are **2016–17**; the roadmap snapshot is **2026**; public issues are a
*planning proxy*, not proof of internal priority. Phrase every verdict as a claim
about the **inspected public scope** ("no matching public artifact"), never as
"the team ignored this."
