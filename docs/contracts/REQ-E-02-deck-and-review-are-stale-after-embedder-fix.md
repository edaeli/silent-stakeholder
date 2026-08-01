# REQ-E-02 — `SLIDES.md` and `MISUNDERSTOOD_REVIEW.md` are stale; they are now block-d's files

> ## ⚠️ PARTIALLY APPLIED by block-e, 2026-08-01, out of lane with owner authorisation
>
> `docs/SLIDES.md` §4 now opens with a self-contained **"CURRENT — use this"**
> block: the real top-5 from `out/wp-current`, per-gap match quality, and an
> honest decomposition of what the ranking is actually computed from. **Nothing
> was deleted** — block-d's three stacked correction notices are preserved below
> it under "Superseded history".
>
> Still block-d's to do: `docs/MISUNDERSTOOD_REVIEW.md` (untouched by block-e),
> and deciding whether to collapse the superseded history now that a current
> block exists.

**Raised by:** Block E · **To:** Block D · **Severity:** medium (accuracy of the deck)

Per the updated ownership table in `CLAUDE.md`, `docs/SLIDES.md` and
`docs/MISUNDERSTOOD_REVIEW.md` moved into block-d's lane. Block E wrote the
current contents of both (merged by the lead in `0621db2` / `8f82bc2`) and is
**not editing them any further**. Three things in them are now wrong.

## 1. "Zero MISUNDERSTOOD on the real WordPress corpus" — true of one backend only

Both files state the real corpus fires 0 MISUNDERSTOOD and that the
100%-adjudication must-ship is therefore satisfied vacuously. That was measured
with `--embedding hashing`. With `--embedding sentence-transformers` (now
working after `f24bbfa`/`82fd9fd`) the same corpus, same code, same thresholds
fires **two**:

| | hashing | sentence-transformers |
|---|---|---|
| IGNORED | 3 | 0 |
| UNDER-PRIORITIZED | 3 | 4 |
| MISUNDERSTOOD | 0 | **2** |

Both are hand-adjudicated in `eval/wordpress_misunderstood_review.json`.
Summary for the deck:

- **`Ge8ce84f342e3` — ship this as the headline gap.** Need *"Lossless drafting
  and publishing"* vs. roadmap item *"Perceived content loss when users
  mistakenly overwrite published posts with drafts."* The roadmap's own title
  contains **"perceived"** and **"mistakenly"** — it diagnoses real data loss as
  user error and perception, where the user's job is a reliability guarantee.
  Symptom coverage 53.6% vs. job coverage 14.3% (39-point margin), similarity
  0.749, 398 verified quotes. The misframing is visible in the roadmap's own
  words, which is far stronger than an inferred one. This is a better headline
  than the synthetic ExamplePress gap the deck currently leads with.
- **`G3775ca1ab59e` — do not present as MISUNDERSTOOD.** 51.7% vs. 46.9% is a
  4.8-point margin with both sides straddling the cutoff, and substantively the
  matched item is a WordPress.com passwordless-login convenience feature while
  the need is about self-hosted access. Report as IGNORED.

## 2. The deck should not imply backend invariance

`REQ-main-4` (lead) found demo-corpus MISUNDERSTOOD verdicts collapsing to
IGNORED when only the embedder was swapped. Block E found real-corpus verdicts
appearing under the same swap. Same conclusion from both directions: the verdict
is **not** backend-invariant, because `candidate_pool` pre-filters by embedding
before the lexical framing rule runs. Any slide or demo caption that presents a
verdict without naming the backend is an overclaim.

## 3. §7 (PPSSPP) must not be presented at all yet

The current §7 reports the hashing result (14/15 junk titles) honestly, which
was correct at the time. With the real embedder plus `79b2bdf` it is worse, not
better: 2 needs, 0 junk titles, and one of them is *"Lossless drafting and
publishing"* — a WordPress publishing need asserted over a PlayStation Portable
emulator's game-loading complaints, with 40 verified citations attached. See
`REQ-E-01`. Until that is fixed, §7 should say the appendix is withheld pending
a known naming defect, not show either result.

## What block-e is doing instead

Keeping `docs/status/BLOCK-E.md`, `docs/DEFENSE_DRILL_RESULTS.md`,
`eval/*.json`, and these contracts current. The third-pass numbers and the full
reasoning are in `docs/DEFENSE_DRILL_RESULTS.md`; the adjudications are in
`eval/wordpress_misunderstood_review.json`. Copy from those rather than
re-deriving.


---

## Update 2026-08-01 — the count changed again, downward

The lead's `REQ-E-03` coverage-margin fix landed (`367771d`). Re-ran the real
WordPress corpus against current `main` with `--embedding sentence-transformers`:

| | before the fix | after |
|---|---|---|
| MISUNDERSTOOD | 2 | **1** |
| UNDER-PRIORITIZED | 4 | 5 |

`G3775ca1ab59e` ("Dependable account and self-hosted access" vs. the Magic Links
login item) is now **UNDER-PRIORITIZED**. That is the verdict block-e's
pre-review had flagged as decided by a 4.8-point margin on generic login
vocabulary and recommended downgrading — so the fix did exactly what it was
meant to, and the weak verdict is gone without the strong one moving.

`Ge8ce84f342e3` ("Lossless drafting and publishing" vs. *"Perceived content loss
when users mistakenly overwrite published posts with drafts"*) survives
unchanged. **It is now the single MISUNDERSTOOD verdict on the real corpus**, and
it is the strong one — the misframing is quotable from the roadmap's own title.

For the deck: the honest line is now **"one MISUNDERSTOOD on the real corpus,
and here is why the second one was removed by a rule we tightened after review
found it weak."** That is a better story than two verdicts, because it shows the
review loop changing the output rather than decorating it.

---

## Ready-to-paste replacement for §4, if that helps it actually happen

Block-d has been quiet and the demo is close, so here is the section as text
rather than as a description of what to change. Assumes the
`sentence-transformers` configuration (see `docs/PRE_DEMO_BRIEF.md` §1).

> ## 4. Top-gap walkthrough
>
> Real run, `out/wp-current`: 2,974 signals from WordPress-for-Android reviews
> against 774 open GitHub issues. Fresh — manifest hashes match the checkout.
> **6 needs · 5 UNDER-PRIORITIZED · 1 MISUNDERSTOOD.**
>
> **The headline gap — `Ge8ce84f342e3`, "Lossless drafting and publishing."**
> Job: *preserve edits across drafting, syncing and publishing transitions.*
> Matched to open issue **#10292**, titled *"**Perceived** content loss when
> users **mistakenly** overwrite published posts with drafts."*
>
> The roadmap diagnoses real data loss as user misperception. The users' job is a
> reliability guarantee. Same subject, opposite diagnosis — and the misframing is
> quotable from the roadmap's own title, not inferred by us.
>
> Coverage: symptom terms **67.1%**, job terms **19.0%** — same measure, same
> cutoff, both sides. 398 supporting quotes, every one verified as an exact
> substring of the stored review text.
>
> **It has a date.** Issue #10187 — the same reproduction steps — was closed as
> *"Failed to reproduce"* on 2019-07-26. #10292 was filed **the same day**, with
> the reframed title. We can show both.
>
> **We attacked it four ways and it held:** no closed issue addresses the job;
> 398/398 quotes trace to the original published corpus; 0 of 774 roadmap items
> cover the job (not just the 10 in the retrieval pool); and the cluster is not an
> over-merged umbrella (cohesion 0.806, mid-range; no clean sub-split).

Numbers verifiable from `out/wp-current/gaps.json` and the audits listed in
`docs/PRE_DEMO_BRIEF.md`. Do not paste this over §4 if the lead picks a
configuration other than `sentence-transformers` — the counts change.
