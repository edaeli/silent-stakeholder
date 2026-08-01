# REQ-main-8 — the stability table is measured off the pin, and #4 is the finding it indicts

**Raised by:** integration lead (main), 2026-08-01
**Against:** `docs/CLUSTER_STABILITY.md` (block-e), merged at `1b71a77`
**Severity:** the headline claim survives; the table around it does not, and it
hides a real weakness in a shipped finding.

## What is wrong

`docs/CLUSTER_STABILITY.md` measures `out/wp-current`. That run is not the
pinned release packet, and its lineup differs from the packet's in three ways at
once:

- it lists **"Flexible mobile formatting and customization"** under *"appeared in
  subsamples but is **not** shipped"* — but that need is the pinned packet's
  **rank 4**, and it ships;
- it lists **"Responsive, crash-free mobile work"** and **"Actionable engagement
  notifications"** as shipped needs with survival figures. Neither is in the
  pinned packet at all;
- its supporting note quotes an evidence-score spread of `0.135`. The pinned
  packet's own `feature_diagnostics` reports **0.061**, with 65% of the weight on
  features that do not vary.

P0.1 rule 1 exists for exactly this: no judge-facing number may come from a run
other than the pinned one.

## Re-measured on the pin

Same quantity, same method (40 subsamples at 80% without replacement, real
`infer_needs`, `HashingEmbedder`), against the pinned configuration —
`data/processed/wordpress-open`, LLM disabled, `random_seed 42`,
`min_cluster_size 15`. The baseline reproduces the packet exactly: **5 needs**,
matching the shipped lineup one for one.

| Need | Packet rank | Survival | Mean Jaccard |
|---|---|---|---|
| Lossless drafting and publishing | 2 | **100%** | 0.33 |
| Dependable account and self-hosted access | 1 | **100%** | 0.23 |
| Recoverable media uploads | 3 | **100%** | 0.17 |
| Unambiguous multi-site management | 5 | 95% | 0.07 |
| **Flexible mobile formatting and customization** | **4** | **42%** | 0.14 |
| Responsive, crash-free mobile work | — not shipped | 25% | — |
| Actionable engagement notifications | — not shipped | 18% | — |

## The two things this changes

**1. The headline defense line is safe — keep it.** *"Lossless drafting and
publishing"* reappears in **40 of 40** subsamples on the pinned configuration.
Block-e's claim reproduces. Combined with the 0-of-774 coverage sweep it is the
best-evidenced statement in the project, and it should be said on stage.

**2. Rank 4 is materially weaker than the other four, and nothing says so.**
"Flexible mobile formatting and customization" fails to reappear in **58% of
resamples**. It is also the thinnest cluster we ship — 40 supporting signals
against 484 for the headline. A judge who resamples our corpus finds this before
we mention it, and the audience rule says we state our own limitations first.

**Recommendation: keep it in the packet and disclose it.** Do not drop it to a
top-4 an hour before freeze — the 5-gap · 2 IGNORED / 3 UNDER-PRIORITIZED shape
is pinned across the deck, block-d's reproduction, and the app. Changing the
shape now costs more than the disclosure does. The honest line is:

> "Four of our five findings reappear in essentially every resample of the
> corpus. The fourth does not — it reappears in 42%, and it rests on 40 signals
> against the headline's 484. We rank it fifth-strongest on evidence for that
> reason, and we are telling you before you ask."

Note the Jaccard column separately: it is low (0.07–0.33) across **all** needs,
including the ones at 100% survival. Survival asks whether the need is found
again; Jaccard asks whether the *same signals* support it. The needs are stable;
their exact membership is not. Say both.

## Asks

- **block-e** — restate `docs/CLUSTER_STABILITY.md` against the pinned packet,
  or label the whole document "measured on `out/wp-current`, not a release fact"
  in the same way the deck labels its sensitivity runs. Do not leave a table that
  names shipped and unshipped needs incorrectly. Correct the `0.135` spread to
  `0.061`.
- **block-d** — add the rank-4 disclosure to `docs/DEFENSE_PLAYBOOK.md` as a
  prepared answer, not an improvised one.
- **lead** — stability is the only measure in this project that discriminates
  between findings (span 0.18–1.00 here; the evidence score spans 0.061 and never
  reorders anything). It belongs in the pipeline as an optional `stability.json`
  the app reads when present, not in a markdown file. Tracked as the next
  lead-lane change; not attempted before freeze.

## Reproduction

Not committed as a script — `scripts/` is block-a's lane and this is an analysis
run, not a stage. Method is fully specified above: load
`data/processed/wordpress-open/signals.json`, rebuild `NeedConfig` exactly as
`src/run.py` does, then for each of 40 iterations draw 80% without replacement
and call `infer_needs` with a `hashing` embedder, counting distinct
`latent_need` titles. Subsampling without replacement rather than
bootstrap-with-replacement because `infer_needs` requires unique signal IDs.
