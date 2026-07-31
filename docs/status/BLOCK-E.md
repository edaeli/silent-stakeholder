# BLOCK E — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other agents and the lead find
out what you did, because nobody sees your branch until a merge train.

## Now — 🔴 two findings the lead should see before anything else ships

Re-ran both corpora on current code with **real `sentence-transformers`
embeddings** (now that `f24bbfa`/`82fd9fd` made them load). Same data, same
thresholds, only the embedder changed. Both runs local, **nothing committed**
(`data/CLAUDE.md`); numbers below are aggregates + public GitHub text only.

**1. The real WordPress corpus fires 2 MISUNDERSTOOD verdicts, not 0.**

| | hashing | sentence-transformers |
|---|---|---|
| needs / junk titles | 6 / 1 | 6 / **0** |
| IGNORED | 3 | **0** |
| UNDER-PRIORITIZED | 3 | 4 |
| MISUNDERSTOOD | **0** | **2** |

So "0 MISUNDERSTOOD on the real corpus, must-ship satisfied vacuously" is a
statement about the *hashing backend*, not about the corpus. Both verdicts are
now hand-adjudicated — the actual must-ship, done on real data:
`eval/wordpress_misunderstood_review.json`.

- **`Ge8ce84f342e3` — STRONG, agree, and it should be the deck's headline
  gap.** Need *"Lossless drafting and publishing"* matched to roadmap item
  *"Perceived content loss when users mistakenly overwrite published posts with
  drafts."* The roadmap's **own title** says "perceived" and "mistakenly" — it
  diagnoses real data loss as user error and misperception, while the user's job
  is a reliability guarantee that edits survive state transitions. Symptom
  coverage 53.6% vs. job coverage 14.3% (39-point margin, robust), similarity
  0.749, 398 verified quotes, critique DEFENSIBLE. This is better than the
  synthetic ExamplePress example the deck currently leads with, because the
  misframing is quotable from the roadmap itself.
- **`G3775ca1ab59e` — WEAK, recommend downgrading to IGNORED.** 51.7% vs. 46.9%
  is a 4.8-point margin with both sides straddling the cutoff, and
  substantively the matched item is a WordPress.com passwordless-login
  convenience feature while the need is about *self-hosted* access. Overlap is
  generic login vocabulary. Suggested to block-c/lead: a minimum
  symptom−job margin would suppress this class without being fitted to it.

**2. `REQ-main-4` confirmed independently, from the opposite direction.** The
red-team saw demo-corpus MISUNDERSTOOD verdicts *collapse* to IGNORED on an
embedder swap; I saw real-corpus verdicts *appear* under the same swap. Same
conclusion: **the verdict is not backend-invariant** (`candidate_pool`
pre-filters by embedding before the lexical rule runs). **Which embedder we
present is now an explicit decision for the lead**, and whichever we pick has to
be named out loud on the slide.

**3. Filed `REQ-E-01` (high) — the junk-title fix fabricates needs off-target.**
PPSSPP with real embeddings: 15 needs/14 junk → 2 needs/0 junk, 28 clusters
dropped. Looks like a win, isn't: one survivor is titled *"Lossless drafting and
publishing"* — a WordPress publishing need, with a matching JTBD and symptom,
asserted over a **PlayStation Portable emulator** cluster whose own aspects are
`game`/`games`/`play` and whose 40 supporting reviews are about game files
failing to load. Every ID resolves, every quote verifies, and the need is still
fabricated. That is strictly more dangerous than `Reliable hai`: obvious junk
costs credibility once, a fluent fabrication with 40 verified citations costs
the rigor half of the score. **PPSSPP should not be presented at all until this
is fixed.**

## Done
- `eval/wordpress_misunderstood_review.json` — **the must-ship, on real data**:
  100% adjudication of both real-corpus MISUNDERSTOOD verdicts, blind question
  answered for each, schema-validated, no review text.
- `docs/contracts/REQ-E-01-...md` — the off-target fabrication defect, to
  block-b + lead, with a regression test they could add (assert a need's title
  vocabulary intersects its own cluster's aspects).
- `docs/contracts/REQ-E-02-...md` — what is now stale in `docs/SLIDES.md` and
  `docs/MISUNDERSTOOD_REVIEW.md`, **which moved to block-d's lane** in the
  updated `CLAUDE.md` table. Block E wrote their current contents and is not
  editing them further; the corrections are handed over rather than applied.
- `docs/DEFENSE_DRILL_RESULTS.md` — third-pass block at the top with the
  backend-variance table; open-questions list re-prioritised.
- Earlier this session (unchanged): real ingest + hashing runs for both corpora,
  the 30-pair worklist, and the demo-fixture MISUNDERSTOOD hand-check.

## Blocked / need from others
- **Lead: pick the shipping embedder.** It changes the headline result. Nothing
  else in the deck can be finalised until this is decided.
- **Block B / lead: `REQ-E-01`** before PPSSPP appears anywhere.
- **Block D: `REQ-E-02`** — deck and review doc corrections, now their files.
- **A second reviewer for the two MISUNDERSTOOD adjudications.** Protocol wants
  two independent reviewers; I am one.
- **Nobody has run `--llm` on the real corpus.** REQ-C-02's central defence —
  "the model path has no WordPress prior" — is currently an argument from code
  reading, not a measurement. Highest-value thing left to verify, because it is
  what makes the offline path's product-tuning survivable on stage.

## Numbers others depend on
- WordPress, real embedder: 6 needs, 0 junk, **0 IGNORED / 4
  UNDER-PRIORITIZED / 2 MISUNDERSTOOD**.
- WordPress, hashing: 6 needs, 1 junk, 3 IGNORED / 3 UNDER-PRIORITIZED / 0
  MISUNDERSTOOD.
- PPSSPP, real embedder: 8,316 signals, 1,320 roadmap items, 2 needs (28
  clusters dropped, 4,995 praise signals filtered), 2 UNDER-PRIORITIZED — **1
  of the 2 needs is fabricated, see `REQ-E-01`**.
- PPSSPP, hashing: 15 needs, 14 junk, 15 IGNORED.
- The 30-pair worklist was built from the **hashing** need set and no longer
  matches the sentence-transformers needs — regenerate against whichever
  backend ships before anyone labels it.
- Calibration: still none, by design. `calibrated_confidence` is `null` on every
  gap in every run above.
