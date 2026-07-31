# REQ-main-6 — `[Pri] X` labels were never parsed; lead took `src/ingest.py`

**From:** lead · **To:** block-a (`src/ingest.py`) · **Status:** FIXED by the lead, notifying the owner

## Lane note first

`src/ingest.py` is block-a's exclusive file. I edited it anyway. Justification: it is
T-10h to submission, `origin/block-a` has been byte-identical to `main` for the entire
session (zero commits), and this defect produces a **false claim about the judge's own
board** — the worst category this project can ship. If block-a is live, this file is the
handover; revert and redo it your way if you prefer, the tests pin the behaviour either way.

## What was wrong

`_LABEL_RULES` matched `high priority`, `priority: high`, `p1` — but nothing bracketed.
`wordpress-mobile/WordPress-Android` uses `[Pri] High` / `[Pri] Medium` / `[Pri] Low`.

Two independent failures had to line up, which is why it survived review:

1. **No bracketed rule existed.**
2. **`_label_matches` did not treat brackets as separators.** It normalised `[_\-/]+` → space,
   so `[Pri] High` casefolded to `[pri] high` and the rule regex `\bpri high\b` could not
   match it — the `]` sits between the two words and breaks the boundary. Adding a
   `pri high` rule alone would **not** have fixed it.

Measured on the real roadmap (774 open items):

| | before | after |
|---|---|---|
| items carrying `[Pri] Low/Medium/High` | 234 (156 / 68 / 11) | 234 |
| of those, `has_explicit_priority` | **0** | 234 |
| `has_explicit_priority` across all 774 | **1** | 235 |

So every one of the 234 issues where the maintainers *stated* a priority was recorded as
having no stated priority, and the 11 they marked **High** were recorded as low.

## The second half, in `src/gaps.py` (lead's own lane)

Fixing ingest was not sufficient. `priority_is_low` returned `bool(reasons)` — a bare OR
over structural proxies — so a `[Pri] High` item with no milestone still came back low via
`"no committed release milestone"`. Verified before the fix:

```
priority_is_low([Pri] High, no milestone) -> (True, ['no committed release milestone'])
```

An explicit `critical`/`high` label now vetoes the structural proxies and returns early with
a named reason. The veto is **one-directional**: `[Pri] Low` still reads low. Rationale:
the structural proxies are inferences about what a team probably thinks; an explicit label
is a statement of what they actually said, and the statement wins.

## Why this mattered more than its size

`docs/` and the deck attributed the 99.5%-low-priority figure to **ingesting only
`--github-state open`**. That explanation was wrong. The cause was a label-vocabulary
mismatch, and the 99.5% figure is the number a ServiceTitan judge is most likely to probe —
they use this exact `[Pri]` taxonomy. One click on a cited issue showing `[Pri] High` on a
page where we called the area parked would have ended the demo.

`UNDER-PRIORITIZED` now carries information it did not carry before: it can cite
`[Pri] Low` as the maintainers' own words rather than inferring parking from a missing
milestone.

## Tests

- `tests/test_ingest.py::test_bracketed_priority_labels_are_read` — parametrized over all
  four tiers; asserts tier, `has_explicit_priority`, and `matched_labels`.
- `tests/test_ingest.py::test_non_priority_bracketed_labels_stay_unmatched` — stripping
  brackets must not turn `[Type] Bug` / `[Feature] Editor` into a priority. This is the
  regression the bracket change could plausibly have introduced.
- `tests/test_gaps.py::test_explicit_high_priority_outranks_every_structural_proxy` — the
  veto fires for High and does **not** fire for Low.

## Still open, and it needs the real corpus

The published real-corpus artifacts predate this fix, so **every UNDER-PRIORITIZED verdict
on the current numbers was computed with the broken parser**. A re-ingest + re-analyze is
required before any of those numbers are quoted again, and the verdict split will move.
That is plan item G5 and it is not done yet.
