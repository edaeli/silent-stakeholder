# Closed-issue audit of the headline MISUNDERSTOOD verdict

**Run 2026-08-01 by block-e.** Read-only, GitHub search API, public data.

## Why this needed doing

Every real run so far used `--github-state open`. Verified on the artifact:
`out/wp-st2/roadmap.json` contains `{'open': 774}` — **zero closed issues.** So
no `IGNORED` or `MISUNDERSTOOD` verdict could rule out that the need was already
addressed in closed history. `docs/blocks/BLOCK-A.md` says exactly this, in the
lead's own words, and it lands hardest on the one verdict the whole pitch now
rests on:

> **`Ge8ce84f342e3`** — need *"Lossless drafting and publishing"* (job: *preserve
> edits across drafting, syncing, and publishing transitions*), matched to open
> issue **#10292**, *"Perceived content loss when users mistakenly overwrite
> published posts with drafts."*

If a closed issue addressed the **job**, the correct verdict is COVERED and the
headline finding is wrong.

## Result: the verdict survives, and the evidence got stronger

Nothing in closed history addresses the job. The three closest candidates were
all closed **without being fixed** — and all three carry GitHub's
`state_reason: completed`.

### #10187 — the smoking gun, with a timeline

*"Content loss after using the web to edit and publish a draft created with the
app"* · `[Type] Bug`, `[Pri] High`, `Posting/Editing` · `state_reason: completed`
· closed **2019-07-26**.

Its reproduction steps are near-identical to #10292's: create a draft in the app,
edit and publish it on the web, reopen in the app, changes from the web are gone.

**How it was actually closed** — from the Groundskeeping master issue #10217,
which tabulates that rotation's resolutions:

> `Content loss after using the web to edit and publish a draft created with the app #10187 | ❌ Failed to reproduce`

So: closed as **unreproducible**, not fixed. And **#10292 was filed the same day
#10187 was closed** — the same reproduction steps, re-titled *"**Perceived**
content loss when users **mistakenly** overwrite."*

That is the MISUNDERSTOOD pattern with documented provenance. The bug was closed
as unreproducible and immediately re-entered under a framing that relocates the
cause from the system to the user. We are no longer inferring the misframing from
a title — we can show the day it happened.

### #5561 — the closest thing to the job in the entire closed history

*"Detect post content upstream collision and stop"* · `state_reason: completed` ·
closed 2020-02-21 · labels include **`[Status] Stale`**.

Its body describes our need almost exactly:

> "If a draft has already been changed via some other device or the web,
> auto-saving it online can create a new revision, effectively 'hiding' the change
> that was made elsewhere… auto-saving will overwrite what's already there with no
> way of getting it back."

The team saw the job clearly in 2020. The issue was then closed **stale**.

### #20166 — addresses the topic, and resolves it the opposite way

*"Offline Mode: Backups and Revisions"* · `Offline Support` · closed 2024-04-12 ·
`state_reason: completed`. Entire body:

> `## Tasks - [ ] If the post is restored from a backup or a revision, accept the remote revision and discard the local changes`

Two things. The task checkbox is **unchecked** in a closed-as-completed issue. And
substantively the stated policy is *"discard the local changes"* — the opposite of
*preserve every edit*. This is the roadmap engaging the conflict and choosing to
throw the user's work away. It does not satisfy the job; it documents a decision
against it.

## The reusable finding: `completed` does not mean shipped

`docs/RESEARCH_AUDIT.md` warned that *"an issue can be duplicate, not planned,
invalid, or completed without a release relationship — 'shipped' labels can be
false."* That was a caution. Here it is, evidenced, three times over:

| issue | `state_reason` | what actually happened |
|---|---|---|
| #10187 | `completed` | "❌ Failed to reproduce" (#10217) |
| #5561 | `completed` | labeled `[Status] Stale` |
| #20166 | `completed` | task checkbox unchecked; policy discards local edits |

`completed` is GitHub's default close reason, so it carries almost no signal about
whether anything shipped. Any future `--github-state all` run that treats
`state_reason == "completed"` as coverage would generate **three false COVERED
verdicts on this need alone** — and would have silently deleted the project's
best finding.

## What this changes for the defense

Before: *"no matching artifact in the inspected public scope"* — with the scope
honestly limited to open issues, which a judge could reasonably attack.

Now: *"we searched closed history too. Nothing addresses the job. The closest
three attempts were closed unreproducible, stale, and with the task unticked —
all three flagged `completed` by GitHub. And the specific bug behind our verdict
was closed as unreproducible on 2019-07-26, with the reframed version filed the
same day."*

That is a materially stronger claim, and it is checkable — every number above is a
public issue a judge can open on their phone.

## Limits of this audit — stated plainly

- **Targeted, not exhaustive.** Five keyword searches (`autosave`,
  `"content loss"`, `draft lost`, `conflict draft`, `offline draft sync`) against
  the search API, not a full `--github-state all` pull. Absence of a fix in these
  searches is not proof of absence.
- **No release verification.** Per `docs/ANNOTATION_GUIDE.md`, calling something
  shipped needs a linked merged PR plus release evidence. I checked none — which
  cuts *toward* the conclusion here (I found no fix, and did not need release
  proof to establish that), but it means "#5561 was never implemented" is
  supported by its `[Status] Stale` label rather than proven.
- The core API rate limit was exhausted, so individual issues could not be
  fetched for linked-PR and timeline data. That is the next step if anyone wants
  this airtight.

## Asks

1. **Block-a / lead — `REQ-E-07`:** if ingestion ever moves to
   `--github-state all`, `state_reason: completed` must not be read as coverage.
   Three counter-examples above.
2. **Block-d (deck):** §"how do you know the roadmap ignores it" can be upgraded
   from open-scope-only to the claim above. #10187 → #10292 same-day is the single
   most quotable thing this project has found.
