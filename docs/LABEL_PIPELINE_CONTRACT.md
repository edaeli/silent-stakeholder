# How a human label actually reaches the calibrator

Read this before anyone spends an evening labelling. It is traced from the code
(`src/run.py:334-379`, `_calibration_labels`), not from the schema prose, and it
contains one trap that would silently waste **all** of the labelling effort.

Block E cannot fabricate the labels themselves — two independent humans are
required before any reliability claim, and an AI pre-review does not count. What
block E *can* do is make sure that when those humans finish, their work binds to
something. That is this document.

## The two label deliverables are different. Do not conflate them.

| | feeds | file | status |
|---|---|---|---|
| **MISUNDERSTOOD adjudication** — the *must-ship* | the verdict claim (`docs/blocks/BLOCK-E.md`) | `eval/misunderstood_adjudication_blind.json` | 3 rows ready, 3 blocked |
| **Calibration labels** — the *nice-to-have* | `dev_labels.json` → the calibrator | `eval/labeling_worklist.json` | 30 pairs, unlabelled |

The blind sheet asks `job / symptom_only / neither`. **The calibrator never reads
that field.** These are separate jobs with separate outputs; finishing the blind
sheet does not move calibration forward, and that is fine — it was always the
higher-priority deliverable.

## The calibrator reads exactly one field

Everything in `eval/labels.schema.json` is metadata for humans **except one
field**, which becomes the binary outcome:

```python
outcomes.append(1 if bool(label["public_claim_defensible"]) else 0)   # run.py:369
```

- **`public_claim_defensible`** (bool) → *is* the ground truth. Nothing else is.
- `need_supported`, `public_artifact_match`, `verdict`, `notes` → recorded, never
  used by the calibrator. Valuable for error analysis and for the live defense;
  worthless to the maths.
- `public_claim_defensible: null` or absent → **row silently skipped** (line 365).

If reviewers fill everything except that field, calibration finds zero labels.

## `adjudicated: false` means the row is discarded

```python
if label.get("adjudicated") is False: continue    # run.py:347
```

This is good design and worth knowing: it means the existing AI pre-reviews
(`eval/wordpress_misunderstood_review.json`,
`eval/demo_fixture_misunderstood_review.json` — both `adjudicated: false`)
**cannot contaminate a calibration run even if passed via `--labels`.** They are
structurally inert. Do not "helpfully" flip that flag to true.

Corollary: a row only counts once two reviewers have adjudicated it and someone
sets `adjudicated: true`.

## How a label binds to a gap

```python
label = by_gap.get(gap["id"]) or by_pair.get((gap["need_id"], gap["matched_roadmap_id"]))
```

Either `gap_id`, or the `(need_id, roadmap_id)` pair. At least one must be
present and must match the run being calibrated.

## ⚠️ The trap: need and gap IDs are not stable across runs

**Labels collected against one configuration bind to nothing in another.**
Measured on the real corpus — same ingest, same thresholds, only the embedder
changed:

| need title | ID under `hashing` | ID under `sentence-transformers` |
|---|---|---|
| Dependable account and self-hosted access | `Nd0c2bd047896` | `Na772c730faea` |
| Lossless drafting and publishing | `Nf6deac3288a6` | `N7376dc3cad3f` |
| Recoverable media uploads | `N3d4890b45c08` | `N35c0a7c28c3b` |
| Unambiguous multi-site management | `N40b7cd57d8e2` | `N39af4b4a583e` |

**4 of 4 differ.** Two needs also exist in one run and not the other
(`Reliable more`, `Flexible mobile formatting…` vs. `Actionable engagement
notifications`, `Responsive, crash-free mobile work`). Gap IDs move for the same
reason — both are content hashes minted at *analyze* time, over cluster content
that the embedder determines.

Consequence: label the hashing run, then ship `--llm`, and
`_calibration_labels` matches **zero** rows and raises *"calibration requires at
least 100 matched, adjudicated labels; found 0."* Not a degraded result — a total
loss of the labelling effort.

`data/CLAUDE.md` says *"IDs are minted from content hashes at ingestion — which
is why hand labels survive a re-ingest."* That is true of **signal** IDs and does
not extend to need or gap IDs. Worth correcting there.

### What *is* stable

Roadmap IDs are minted at **ingest**, so they survive an analyze-backend change —
verified: `out/roadmap.json` and `out/wp-st/roadmap.json` are byte-identical
(same SHA-256, same 774 IDs).

### So, in order

1. **Decide the shipping configuration first** (`docs/DEFENSE_DRILL_RESULTS.md`
   has the comparison). This is free and removes the problem entirely.
2. **Regenerate the worklist from that run's artifacts**, then label.
3. Only then adjudicate and set `adjudicated: true`.

**Fallback if labels already exist against the wrong run:** re-key on
`(latent_need, roadmap_id)` and remap to the new run's `need_id`. Roadmap IDs are
stable, and need *titles* are mostly stable, so this recovers most rows and tells
you which failed to bind instead of silently returning zero. It is a salvage
path, not a plan — need titles are themselves not guaranteed (2 of 6 changed
between backends, and `REQ-E-01` is about titles being unreliable off-target).

## The gates a finished label set must clear

From `_calibration_labels` and `src/run.py:577`:

| gate | value | failure |
|---|---|---|
| matched adjudicated labels | **≥ 100** (`--min-calibration-labels`) | `PipelineError` |
| both outcomes present | at least one `true` **and** one `false` | *"must contain both defensible and non-defensible gaps"* |
| file `status` | must not start with `EXAMPLE` | *"the example label file cannot be used for calibration"* |
| isotonic instead of Platt | ≥ 1,000 (`min_isotonic_labels`) | falls back to Platt |

**The 30-pair worklist cannot calibrate — 30 < 100.** This is not a bug;
`eval/STATUS.md` already says so, and the honest use of 30 double-reviewed pairs
is an **inter-rater agreement** statistic, which is a real claim the project
currently has none of. Reaching a calibrated number needs the worklist extended
to 100+ pairs.

## The gap between the two label formats

Nobody has written the mapping, so here it is. If the MISUNDERSTOOD adjudications
are ever to count as calibration rows too, a reviewer must additionally answer
`public_claim_defensible` — the blind sheet does not collect it, deliberately,
because it is answering a different question.

| blind-sheet answer | implies for the verdict | `public_claim_defensible` |
|---|---|---|
| `symptom_only` | MISUNDERSTOOD stands | reviewer must still judge separately |
| `job` | not MISUNDERSTOOD → COVERED / UNDER-PRIORITIZED | usually `false` for the shipped claim |
| `neither` | not MISUNDERSTOOD → IGNORED | usually `false` for the shipped claim |

"Usually" is doing real work in that table — it is a reviewer judgement, not a
derivation, and it must not be auto-filled. That is precisely the line between
preparing the labelling and fabricating it.
