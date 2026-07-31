# Five-minute demo

1. **Problem (30s):** roadmaps represent vocal stakeholders; reviews reveal jobs that never became
   roadmap language.
2. **Scope (30s):** show product, review dates, GitHub snapshot, record counts, and limitations.
3. **Top gap (90s):** expand rank #1 from JTBD to quotes to closest roadmap item and verdict.
4. **Confidence (60s):** show feature decomposition and, only if available, the held-out reliability
   curve with ECE/Brier.
5. **Anti-hallucination (45s):** open one immutable signal ID and run evidence validation.
6. **Challenge mode (45s):** search a judge-proposed need and explain its current rank or record a
   measured recall miss. It searches the full inventory, not the shown top-k, and reports why a
   below-cut need was cut.

Keep the demo on cached artifacts. Network refresh and Gemini inference are preparation workflows,
not dependencies for the live five minutes.

## "Why rank this #1?" — the Why-this-rank tab

The brief promises judges ask this. Rank score is `evidence score × priority proxy`, both recorded
per gap, so the answer **decomposes** rather than being asserted. Competitors let a model order the
list; this is arithmetic a judge can redo on paper.

**Use #2 vs #3 on the real sentence-transformers run — the two factors disagree there:**

| | evidence | priority | rank score |
|---|---|---|---|
| #2 Lossless drafting and publishing | 0.5772 | 12.474 | 7.1996 |
| #3 Responsive, crash-free mobile work | **0.5792** | 12.074 | 6.9938 |

Rank 3 holds the **stronger evidence score** and still ranks lower, because the priority proxy
decided it. The tab states that unprompted instead of waiting to be caught.

> "Ranking is not 'which one did the model prefer'. It is evidence × priority — and here those two
> disagree. #3 has the better evidence and loses on priority. We surface that rather than hide it."

Then open the feature table below it to name the single feature that moved the evidence score most
between the pair.

## The number to volunteer before you are asked

Confidence tab → **65% of the evidence-score weight sits on features that are constant on this run**
(`div` 0.0, `agree` 0.75, `selfc` 0.5, `vol` 1.0). `div` is structurally zero because every signal is
`source: app_review`; `selfc` needs LLM sampling. The pipeline measures this itself and the tab
prints it. Saying it first is the difference between rigor and getting caught.

