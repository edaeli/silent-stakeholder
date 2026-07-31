---
name: defense-drill
description: Rehearse the live defense — generate and answer the hostile questions ServiceTitan judges will ask about ranking, confidence, missed gaps, and method. Use before the demo, after any pipeline change that moves the top-5, or when the user asks to practice/prepare/red-team the presentation. Triggers: "defense", "demo", "judges", "practice", "red team", "why rank", "defend", "pitch", "presentation".
---

# Live defense drill

Half the score is the live defense. The system is judged on whether you can
*reason about your own output* under pressure — "if you can't reason about your
output, you built a demo, not a system."

## The four questions that will be asked

### 1. "Why is this #1?"

Answer with the mechanism, not the story:
> "`score = calibrated_confidence × opportunity/20`. This gap scores 0.71 × 16.2/20.
> It leads because four of seven latent lenses fired and evidence spans 3 sources —
> not because it is the most frequent complaint. The most frequent complaint is
> actually #4, and here is why it ranks lower."

Have the #2 gap's numbers ready. "Why this and not that" is the real question.

### 2. "Defend this confidence."

Do **not** explain the formula first. Show the reliability diagram:
> "0.7-bucket gaps were right 68% of the time on held-out labels; ECE 0.04.
> The number is calibrated against human labels, not asserted by a model —
> we never use verbalized confidence anywhere."

Then decompose the features for *this* gap. If you are running with too few
labels, say **"uncalibrated, and here is why"** — never overclaim.

### 3. "Here's a gap you missed — why?"

This is a gift, not an attack. **Re-run live.**
> "Let's look. It's rank #7, s* = 0.48, confidence 0.41. It sat in the ambiguous
> band and only one lens fired. It's below our cut, not invisible to us —
> here's the evidence we did find, and here's what would have to change to promote it."

A principled cut beats claimed omniscience. Keep the full ranked list, not just
the top 5, loaded in the explorer. Never say "we didn't consider that."

### 4. "How do I know you didn't make this up?"

Open the evidence trace and read a verified quote from the source text:
> "Every ID is enum-constrained at decode time, revalidated in code, and its quote
> is matched against immutable source text. Here is signal S004182, verbatim."

## Traps to pre-empt before you are asked

| Trap | Pre-emptive answer |
|---|---|
| "You just counted complaints" | Lead with a lens breakdown, not a bar chart. Show a gap that is *low frequency* but high rank. |
| "3,200 reviews is small" | One slide: cluster-size distribution + calibration curve. Volume past a few thousand adds redundant restatements, not new needs. |
| "Reviews are from 2016–17, roadmap is current" | Feature, not bug: "still-unaddressed historical need" is a *stronger* claim. Show which gaps map to still-open issues. |
| "Your LLM hallucinates" | The four stacked defenses + the fabrication test. |
| "Sarcasm/duplicates/contradictions" | The `consistency` feature explicitly measures contradiction; surviving it raises confidence rather than hiding it. |
| "This is just semantic search" | The verdict tree, the lenses, and calibration are all outside similarity. |

## Drill protocol

1. Freeze a run: `python -m src.run all` → commit `out/`.
2. For each of the top 5, write three sentences: why it is latent, why it ranks
   there, what would falsify it.
3. Have each teammate defend a stage they did **not** build. Gaps in the story
   surface immediately.
4. Adversarially attack your own #1: what is the strongest argument it is wrong?
   If you cannot answer, it should not be #1.
5. Rehearse the live re-run until it takes under 30 seconds.

## Rules on stage

- Never say "the model decided". Say what the mechanism did.
- Never defend a number you cannot decompose — say "that one is uncalibrated"
  and move on. Honesty about a limitation costs less than a caught overclaim.
- When you are wrong, say so, and show the artifact that proves the correction.
