# REQ-E-07 — `state_reason: completed` must not be read as roadmap coverage

**Raised by:** Block E · **To:** Block A (`src/ingest.py`) + lead · **Severity:** high *if* `--github-state all` is ever used; harmless today
**Evidence:** `docs/CLOSED_ISSUE_AUDIT.md`

## Why this is filed now rather than when it breaks

Today's runs use `--github-state open`, so closed issues never enter the pipeline
and this cannot bite. But `docs/blocks/BLOCK-A.md` correctly wants the exhaustive
`--github-state all` pull, precisely so that `IGNORED` verdicts can rule out a
need having been addressed in closed history. **The moment that lands, the
semantics of "closed" become load-bearing** — and the obvious reading is wrong.

## The defect, with three counter-examples on a single need

Auditing closed history for the project's one surviving MISUNDERSTOOD verdict
(need: *preserve edits across drafting, syncing and publishing transitions*),
the three closest closed issues **all** report `state_reason: completed` and
**none** was fixed:

| issue | `state_reason` | what actually happened |
|---|---|---|
| #10187 | `completed` | "❌ Failed to reproduce", recorded in Groundskeeping master #10217 |
| #5561 | `completed` | labeled **`[Status] Stale`**; body describes the unsolved cross-device edit loss |
| #20166 | `completed` | task checkbox **unticked**; stated policy is "discard the local changes" |

`completed` is GitHub's **default** close reason — a maintainer clicking "Close
issue" produces it without asserting anything shipped. It therefore carries
almost no signal.

**Consequence if treated as coverage:** these three would produce three false
`COVERED` verdicts on this need, the gap would be dropped, and the project would
silently lose its strongest finding. The failure is invisible — a dropped gap
leaves no trace in the output.

## What to use instead

`state_reason` alone is insufficient in both directions. Suggested, in order of
strength:

1. **`not_planned` is genuine negative signal** — that one *is* meaningful. A
   need matched only to `not_planned` issues is closer to IGNORED, and arguably
   stronger evidence than no match at all: the team saw it and declined.
2. **For any positive coverage claim, require a linked merged PR** (issue
   timeline `cross-referenced`/`closed` events with a merged PR), which is
   already what `docs/ANNOTATION_GUIDE.md` demands of a human reviewer:
   *"For closed issues, do not label 'shipped' without a linked merged change and
   release/tag evidence."* The code should hold itself to the same bar the
   annotation guide holds people to.
3. **Cheap heuristic if PR-linking is too costly before the demo:** treat
   `[Status] Stale`, an unticked task list, or closure by a Groundskeeping/triage
   rotation as *not* coverage. Crude, but it would have caught all three above.
4. **Safest interim option: ingest closed issues but never let them create
   `COVERED`.** Use them only as *disclosure* — "this need was raised and closed
   unfixed in #5561" is a defensible, checkable statement that strengthens the
   verdict instead of deleting it.

Option 4 is the recommendation if `--github-state all` lands close to the demo:
it captures the upside (we searched closed history) with none of the risk (a
false `completed` silently dropping a gap).

## Do not

Fetch the closed corpus and then compare `state_reason` to a hardcoded
allowlist of "really completed" issues. That is per-corpus curation — the same
defect as `_OFFLINE_DOMAINS` in `REQ-E-01` and the competitor's `MERGE_GROUPS`.

## Note on scope

Block E's audit was five targeted search queries, not an exhaustive pull, and did
not verify releases — limits stated in `docs/CLOSED_ISSUE_AUDIT.md`. The three
counter-examples are individually verifiable public issues; the claim that *no*
closed issue addresses the job is supported by that search, not proven by it.
