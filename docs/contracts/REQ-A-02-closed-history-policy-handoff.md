# REQ-A-02 — closed roadmap history is disclosure, not coverage

**Owner:** integration lead (`src/gaps.py`, `tests/test_gaps.py`)

**Raised from:** Block A all-state ingestion + REQ-E-07

**Severity:** P0 before any `historical_archive_check` run

**Status:** implementation handoff; Block A must not edit the owner files

## Release-safe policy

The normalized roadmap already preserves `state`, `state_reason`, `closed_at`,
labels, body, and URL. It does not preserve a verified merged-change plus release
chain. Therefore a roadmap row whose normalized `state` is `closed` may be used
as searched-history disclosure, but must never create `COVERED`.

This rule is intentionally independent of `state_reason`. In the authenticated
archive, 8,027 closed issues say `completed`; GitHub uses that as the ordinary
close reason, and REQ-E-07 records closed-as-stale, failed-to-reproduce, and
unticked-task counterexamples. `not_planned` is useful negative evidence, but
`completed` is not positive release evidence.

The future positive exception is deliberately out of scope until ingestion has
a normalized, testable chain containing both a linked merged change and release
or tag evidence. Do not infer that exception from title, body, labels, closure
actor, or `state_reason`.

## Smallest safe implementation

1. Add one case-insensitive helper for `state == "closed"`; missing state keeps
   today's behavior for old fixtures and direct callers.
2. In `detect_gaps`, apply the guard after deterministic or LLM adjudication but
   before the `COVERED` early drop and before the stable gap ID is computed.
3. When a closed match would be `COVERED`, retain the gap as `IGNORED`, with a
   scope-qualified rationale: the closest historical item is closed, but closure
   alone does not prove that a fix shipped.
4. Reject an adjudicator result of `COVERED` when its allowed roadmap item is
   closed. A failed adjudication must fall back to the guarded deterministic
   result; it must not silently restore coverage.
5. Keep the matched roadmap ID and auditable quote. Add metadata such as:

   ```json
   {
     "closed_history": {
       "state": "closed",
       "state_reason": "completed",
       "treatment": "disclosure_only",
       "verified_merged_change_and_release": false,
       "coverage_guard_applied": true
     }
   }
   ```

6. For an overridden result, make `verdict_stability` truthful: use governing
   gate `closed_history_policy`, `borderline: false`, `margin_to_flip: null`, and
   `flips_to: null`. Similarity thresholds cannot flip this policy decision.
7. Compute the gap ID from the final guarded verdict so repeated runs remain
   deterministic and the ID never claims a verdict different from the row.

Do not remove closed rows from retrieval. Their presence is valuable evidence
that history was searched; the policy only prevents an unsupported positive
coverage claim.

## Required offline regressions

Add focused cases to `tests/test_gaps.py`:

1. A high-similarity closed `completed` item is retained as `IGNORED` when
   `include_covered=False`.
2. The same item remains guarded when `include_covered=True`.
3. A closed `not_planned` match is disclosure-only and cannot become `COVERED`.
4. An otherwise identical open high-similarity item preserves current coverage
   behavior.
5. A closed-item adjudicator response of `COVERED` is rejected and falls back
   to the guarded deterministic result.
6. A valid non-coverage adjudicator verdict for a closed item remains eligible
   under the existing schema and quote checks.
7. The output records state, reason, disclosure treatment, and the applied
   guard, and reports `closed_history_policy` as the stability gate.
8. Repeated runs produce the same gap ID, and that ID is derived from the final
   guarded verdict.

## Acceptance commands

```powershell
python -m pytest -p no:cacheprovider tests/test_gaps.py
python -m pytest -p no:cacheprovider
python -m ruff check --no-cache .
python -m compileall -q src tests scripts examples
```

Then run the authenticated all-state archive in `historical_archive_check` mode
and confirm that no closed record produces or suppresses a `COVERED` gap. The
release manifest must disclose the guard and counts; it must not say that closed
history proves shipped coverage.
