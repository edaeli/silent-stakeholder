# BLOCK E — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other agents and the lead find
out what you did, because nobody sees your branch until a merge train.

## Now
**Ran the real pipeline locally** (own venv, own machine): ingested the real
WordPress corpus (`sealuzh/app_reviews` -> 2,974 signals, matches
`docs/status/BLOCK-C.md` exactly) and GitHub roadmap (774 open items), then
ran `src.run analyze --embedding hashing --mode exploratory_snapshot` (no
Gemini credentials needed for the deterministic path). This produced real
`out/{signals,roadmap,needs,gaps,top_gaps,verification,run_manifest}.json`
locally. **None of it is committed or will be** — `data/CLAUDE.md` forbids
it outright, and it stays under `data/processed/` and `out/`, both
gitignored. Only aggregate facts and public roadmap text go into docs/.

**Then ran PPSSPP (the scale appendix) the same way — and it's a real
finding, not a clean win.** 9,771 reviews -> 8,316 signals, 1,320 open
roadmap items (matches `PLAN.md`'s estimate). **14 of 15 needs (93%) are
junk**, all following the "Reliable `<word>`" pattern (`Reliable psp`,
`Reliable sound`, `Reliable hai`, ... down to `Reliable its`) — the exact
praise-cluster-becomes-a-need defect block-b fixed on WordPress. **It does
not generalize to this corpus.** All 15 gaps came back IGNORED (0/0 for the
other two verdicts) — itself a red flag, since WordPress produced a real
3/3/0 split on the same code. Only one PPSSPP need is legitimate
("Responsive, crash-free mobile work"). Updated `docs/SLIDES.md` §7 to
report this honestly instead of claiming scale-robustness — see there for
the full writeup and a possible lead (the deterministic hashing-embedding
fallback may be too weak for PPSSPP's larger, noisier corpus; untested with
real embeddings).

This resolves almost every open item from the last two passes:
- Real ranked top-5 now known (verdict, score, similarity, matched roadmap
  item) — answers "why is this #1."
- Full real verdict breakdown: **3 IGNORED / 3 UNDER-PRIORITIZED / 0
  MISUNDERSTOOD**, 6 needs total (confirms `docs/status/BLOCK-C.md`'s
  pool-10 measurement independently, from a second machine).
- The "Dependable account..." runner-up now has its full data: symptom
  coverage 46% (2/4 terms), job coverage 22% (1/4) — matches the lead's
  numbers exactly. Its actual verdict is IGNORED (`similarity 0.345 <
  τ_low 0.38`, so it never reaches the framing-coverage comparison in the
  first place) — it's the closest-to-MISUNDERSTOOD gap by framing numbers,
  but not itself a MISUNDERSTOOD verdict, so it isn't subject to the
  100%-adjudication rule. Recorded as a "how close" exhibit instead.
- Worklist regenerated at the real 30-pair target from real data (see
  below).
- All 6 matched roadmap items are **open**, 0 closed — direct rebuttal
  material for "reviews are from 2016-17."

Possible flag for block-b (not mine to fix, just noting): one of the 6
needs is titled "Reliable more" with 0 distinctive symptom/job terms
(`rationale: symptom and job share too much vocabulary to separate...
ineligible for MISUNDERSTOOD`) — reads like a residual generic/junk-need
pattern. Lowest opportunity score of the six (7.83), ranked #6, correctly
below the top-5 cut either way.

## Done
- **`eval/labeling_worklist.json` — real 30-pair target hit**, generated
  from real `out/{gaps,needs,roadmap}.json`. Only paraphrased
  need/jtbd/symptom text + public roadmap title/body/labels — no raw
  review text, verified by grep before writing.
- `docs/LABELING_INSTRUCTIONS.md`, `docs/DEFENSE_DRILL_RESULTS.md`,
  `docs/MISUNDERSTOOD_REVIEW.md`, `eval/demo_fixture_misunderstood_review.json`,
  `docs/SLIDES.md` — all updated with real numbers in this pass (see each
  file's own history for specifics); no more "TBD," "blocked," or "unknown"
  placeholders for anything this run answers.
- Still separately true: block-d's real, code-produced MISUNDERSTOOD
  verdict from the ExamplePress demo corpus (`Ga2525612f63f`) remains
  hand-checked and agreed with — kept as the "real, verified, and
  reproducible on a laptop" illustration, since the WordPress corpus itself
  has zero MISUNDERSTOOD verdicts to show.

## Blocked / need from others
- Nothing blocking on data anymore for this pass. Everything above was
  self-served locally.
- Still true: no calibration is being pursued this sprint
  (`docs/blocks/BLOCK-E.md` decision) — confidence stays uncalibrated by
  design, not by omission (`calibrated_confidence: null` on every gap,
  confirmed in the real output too).
- **Flagging for block-b (real bug, not mine to fix): the junk-need fix
  does not generalize to PPSSPP** — 14/15 needs are "Reliable `<word>`"
  junk there, vs. a clean 6/6 on WordPress with the same code. Worth
  checking before anyone cites PPSSPP as a scale-robustness result. The
  earlier WordPress-only flag ("Reliable more") was the same pattern in
  miniature — this PPSSPP run makes it unambiguous that it's a real,
  reproducible defect, not one odd cluster.

## Numbers others depend on
- Worklist: **30 of 30 target pairs**, real WordPress data —
  `eval/labeling_worklist.json`.
- WordPress real verdict split (6 needs): 3 IGNORED / 3 UNDER-PRIORITIZED /
  0 MISUNDERSTOOD. Top 5 by rank (score/verdict/need): see
  `docs/SLIDES.md` §4.
- All 6 WordPress gaps' matched roadmap items are state=open, priority
  tier=low.
- MISUNDERSTOOD: 0 on real WordPress corpus (confirmed independently); 1
  real verified example from the ExamplePress demo corpus
  (`Ga2525612f63f`, agree with verdict).
- **PPSSPP: 9,771 reviews / 8,316 signals / 1,320 open roadmap items. 15
  needs, 14 junk (93%), all 15 gaps IGNORED. Do not cite as a
  scale-robustness result** — see `docs/SLIDES.md` §7.
- No calibration is being pursued this sprint — confidence stays
  uncalibrated by design.
