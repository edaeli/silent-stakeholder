# BLOCK D — status

**Owner writes this file and nobody else.** That is why it can never conflict.
Update it at every commit: it is the only way the other three agents and the lead
find out what you did, because nobody sees your branch until a merge train.

## Now

Demo-surface repair. Two of three assigned defects are fixed; the third
(regenerate the demo fixture) is **blocked on a lead-owned file** — see below.

## Done

- `app.py` — provenance is now read **only** from `run_manifest.json` `mode`.
  Previously `artifact_dir()` inferred "this is real data" from a `top_gaps.json`
  merely existing in a directory, so fixtures copied into `out/` rendered with no
  DEMO banner. This was `demo-ui` Invariant 1 being violated in code.
- `app.py` — `verdict_color()` was keyed `"UNDER_PRIORITIZED"` (underscore) while
  `src/schema.py:104` emits `"UNDER-PRIORITIZED"` (hyphen). The dict lookup never
  matched, so amber fell through to the default grey. Fixed, and removed four
  invented keys (`NO_PUBLIC_MATCH`, `ACKNOWLEDGED_UNSCHEDULED`,
  `PARTIAL_COVERAGE_HYPOTHESIS`, `PUBLIC_MATCH`) that exist in no schema.
- `examples/demo/top_gaps.json` — same hyphen typo made the rank-2 verdict
  invalid against `GapVerdict`. **Partial fix only.**

Verified: 75 tests pass offline, `ruff check .` clean, both before and after
merging `origin/main` at `2e99fa1`.

## Blocked / need from others

**The demo fixture cannot currently be regenerated, and it is not merely stale —
it is unproducible by our own pipeline.** Three independent findings:

1. `python -m src.run demo` does **not** generate anything. `src/run.py:159`
   `_copy_demo()` is a straight file copy from `examples/demo/` to `out/`. There
   is no code path that produces the fixture from the pipeline, so the fixture
   has never been round-tripped through `detect_gaps()`.
2. Feeding `examples/demo/{roadmap,signals}.json` to the real
   `src.gaps.detect_gaps()` **crashes**:
   `TypeError: expected mapping or model, got str` at `src/gaps.py:208`
   (`priority_is_low` → `_nested_mapping`). The fixture roadmap carries
   `"priority": "backlog"` as a bare string; `gaps.py` expects a mapping. So the
   engine cannot emit *any* verdict for this fixture, let alone MISUNDERSTOOD.
3. Field-name drift: the fixture uses `jtbd`, but `need_latent_text()`
   (`src/gaps.py:171`) reads `jtbd_statement`. A need built from the fixture
   would silently embed an empty latent string, collapsing the
   symptom-vs-latent delta that MISUNDERSTOOD depends on.

Consequence: the reported "fixture claims a MISUNDERSTOOD our code can't
produce" is confirmed and is **broader than reported** — the fixture is not a
faithful sample of any real run, so nothing in it should be quoted on stage.

**Needed from the lead (`main` owns `src/gaps.py` per the post-merge lane
table):** decide the canonical `priority` shape. Either `gaps.py` accepts a
string form, or the fixture roadmap adopts the mapping form. Block D cannot
write `src/gaps.py`. Once that lands, D can regenerate the fixture by running
the real gap engine over synthetic inputs rather than hand-authoring JSON.

## Numbers others depend on

- Verdict strings that the UI colours, exactly as `src/schema.py` spells them:
  `IGNORED`, `UNDER-PRIORITIZED`, `MISUNDERSTOOD`, `COVERED`. Any producer
  emitting underscores will render grey and read as "no verdict".
- Demo fixture size: 8 signals, 3 roadmap items, 3 gaps. No `needs.json` exists,
  so the demo skips stage 1 entirely.
