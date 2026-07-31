# research/ — three parallel streams, one reconciled truth

Research on this project runs in parallel across Claude, Gemini, and GPT. They
overlap heavily. **Where they disagree is the most valuable signal in here** —
never flatten a contradiction into a confident sentence.

```
research/
  claude/      Claude Code research output
  gemini/      Gemini deep-research output
  gpt/         GPT / GPT-Sol research output
  SYNTHESIS.md reconciled brief (written by the research-synthesizer agent)
```

## Rules

1. **Raw output goes in the stream folder, unedited.** Provenance matters; we
   need to know which model claimed what when two disagree.
2. **`SYNTHESIS.md` is the only file the build reads.** It separates *agreed* /
   *contradicted* / *unverified* / *actionable*. Nothing enters the architecture
   from a raw stream file without passing through it.
3. **Verify load-bearing claims against a primary source.** All three streams
   hallucinate — most dangerously on dataset schemas, row counts, API rate
   limits, and model names. If a claim would change the build, fetch the primary
   source before acting on it.
4. **Keep URLs and dates.** A claim without a source is a hypothesis. This
   stack — Gemini model IDs especially — moves fast enough that a six-month-old
   claim is probably wrong.
5. **A number that reaches a slide must be verified, not merely cited.** Review
   counts, issue counts, and rate limits will be checked by the judges.

## Already settled by research (do not re-litigate)

- Of the six datasets in the brief, **only `sealuzh/app_reviews` supports the
  review↔roadmap join** — the rest are synthetic or cover companies with no
  public roadmap. This is the hidden crux of the challenge.
- Trap apps: **Telegram and Wikipedia have GitHub issues disabled**; Google Play
  Services is closed-source. High review volume, no roadmap to diff against.
- **WordPress for Android** is the primary target (product narrative for
  ServiceTitan judges); PPSSPP is the scale appendix; AntennaPod the fallback.
- Confidence must come from **sampled agreement**, never verbalized confidence.

Use the `research-synthesizer` agent when new material lands.
