# What changes if you believe this — one line per gap

> ## ⚠️ SUPERSEDED BY THE PIN — do not quote these on a slide
>
> Written against `out/wp-current` (`sentence-transformers`, 6 needs, 1
> MISUNDERSTOOD) **before** the lead pinned the release packet. The pin is
> `HashingEmbedder`, LLM disabled, **5 gaps · 2 IGNORED / 3 UNDER-PRIORITIZED /
> 0 MISUNDERSTOOD**, and P0.1 rule 1 forbids quoting counts or verdicts from any
> other run.
>
> **Every roadmap item cited below is a different item from the one the pinned
> packet matches.** The pin pairs: #17771, #13906, #23095, #16999, #10141. This
> document cites #19018, #10292, #13936, #5166, #14403 — none of them overlap.
>
> What survives is the **shape** of the recommendation — three of five needs have
> no relevant roadmap item, one has the right subject with the wrong diagnosis,
> one has the right fix unscheduled — and the method for writing one. The
> specific tickets must be re-derived from `out/pinned` before use.

**2026-08-01, block-e.** From `out/wp-current` (fresh, hashes match).

The judge question this answers is *"it's Monday, what do I do?"* Every gap
diagnoses; none of them recommended anything, and a B2B panel feels that gap
harder than a methodology one.

**Claim scope, unchanged:** reviews are 2016–17, the roadmap snapshot is 2026,
public issues are a planning proxy. Every line below is *"no matching artifact in
the inspected public scope"*, never *"the team ignored this"*.

**One caveat that surfaced while writing this, and it matters:** the five matched
roadmap items are **not equal quality**. Two are close, one is narrower than the
need, and two are only loosely related. A weak closest-match is not a weakness in
the finding — it *strengthens* the "no coverage" claim — but it changes the
recommendation from *"re-scope this item"* to *"there is no item to re-scope."*
Marked per gap.

---

## #2 — Lossless drafting and publishing · **MISUNDERSTOOD** · 398 signals
### Match quality: **strong** — same subject, opposite diagnosis

**Matched:** [#10292](https://github.com/wordpress-mobile/WordPress-Android/issues/10292)
*"**Perceived** content loss when users **mistakenly** overwrite published posts
with drafts"* — open since 2019-07-26, no milestone.

> **Monday:** re-scope #10292 from a UX-confusion ticket to a **sync-conflict
> reliability** ticket. Its current title assigns cause to the user
> ("perceived", "mistakenly"); 398 verified signals describe edits actually
> being lost across app↔web transitions. The concrete ask is conflict detection
> on stale drafts — which the team already specified in
> [#5561](https://github.com/wordpress-mobile/WordPress-Android/issues/5561)
> *"Detect post content upstream collision and stop"*, closed **stale** in 2020.

**Why we believe it:** #10187 — same reproduction steps — was closed *"Failed to
reproduce"* on 2019-07-26, and #10292 was filed **the same day** with the
reframed title. **What would falsify it:** a merged PR implementing conflict
detection, or evidence the app↔web overwrite no longer reproduces.

---

## #4 — Recoverable media uploads · UNDER-PRIORITIZED · 160 signals
### Match quality: **strong** — and this is the most actionable gap in the set

**Matched:** [#5166](https://github.com/wordpress-mobile/WordPress-Android/issues/5166)
*"[Media] Auto retry on failed uploads"* — open since **2017-02-14**, no
milestone, no priority label.

> **Monday:** this one needs no re-scoping — **the roadmap already contains the
> right fix and it has been open for nine years.** Auto-retry on failed uploads
> addresses the job directly. The decision isn't *what* to build, it's whether
> 160 signals justify moving a 2017 ticket out of the backlog.

This is the cleanest UNDER-PRIORITIZED in the set and arguably the easiest sell:
no argument about diagnosis, only about sequencing. **What would falsify it:**
retry shipped under a different issue, or upload reliability improved for another
reason.

---

## #3 — Responsive, crash-free mobile work · UNDER-PRIORITIZED · 116 signals
### Match quality: **partial** — the item is narrower than the need

**Matched:** [#13936](https://github.com/wordpress-mobile/WordPress-Android/issues/13936)
*"App Review: App crashes on Reader"* — open since 2021-02-02.

> **Monday:** #13936 scopes one surface. The signals describe crashes, freezes,
> slow loads and failures to open **across the app**, not only Reader. The ask is
> to treat stability as a tracked quality bar rather than per-surface tickets —
> or, minimally, to check whether the Reader crash and the wider reports share a
> root cause before closing it as a Reader bug.

**Honest limit:** we cannot show that the wider crashes and the Reader crash are
the same defect. We can show they are reported together and only one is tracked.

---

## #1 — Dependable account and self-hosted access · UNDER-PRIORITIZED · 139 signals
### ⚠️ Match quality: **weak** — the closest item is about a different thing

**Matched:** [#19018](https://github.com/wordpress-mobile/WordPress-Android/issues/19018)
*"Allow self-serve account **closure** when user has purchases"* — open since
2023-08-21.

> **Monday:** do **not** read this as "re-scope #19018." The need is repeated
> sign-in and self-hosted connection failure; the closest public artifact we
> found is about *closing* an account. **The recommendation is that there is no
> item to re-scope** — 139 signals on authentication reliability have no
> corresponding tracked work in the inspected scope.

**Be upfront about this on stage.** Our ranking puts this at #1 on opportunity
score, and its matched item is only loosely related — that is the honest
character of the finding, and hiding it invites exactly the question you don't
want. The weak match is *why* the gap is real, not a defect in it.

---

## #5 — Unambiguous multi-site management · UNDER-PRIORITIZED · 119 signals
### ⚠️ Match quality: **weak** — arguably the opposite population

**Matched:** [#14403](https://github.com/wordpress-mobile/WordPress-Android/issues/14403)
*"Hide the Primary Site setting if the user only has one site"* — open since
2021-04-05.

> **Monday:** again, nothing to re-scope. The need is multi-site operators
> confirming *which* site they are about to publish to; the matched item is a
> simplification for **single-site** users. Different population, opposite
> direction. The ask is a tracked item for active-site confirmation before a
> destructive or publishing action.

---

## How to use these on stage

Lead with **#2** (the misframing, quotable from WordPress's own title) and follow
with **#4** (right fix, nine years untouched) — those two carry the pitch. Present
**#1** and **#5** with the weak-match caveat stated *first*; a panel that finds it
themselves will discount everything else you said.

And say the general form once: *"in three of five cases the roadmap has no
relevant item at all, in one it has the right item unscheduled since 2017, and in
one it has the right subject with the wrong diagnosis."* That sentence is the
product.

## Limits

- Match quality above is a **judgement from reading the item text**, not a
  computed score. `similarity` exists per gap but is not calibrated, so it cannot
  substitute.
- No effort, cost, or revenue estimate anywhere — we have review evidence, not
  business data. If asked "what is it worth", the honest answer is that we can
  size the *evidence*, not the *value*.
- All five items were open at the 2026-07-31 snapshot; closed history was searched
  only for #2 (`docs/CLOSED_ISSUE_AUDIT.md`), not for the other four.
