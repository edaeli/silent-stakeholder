---
name: artifact-red-team
description: Run one token-efficient, independent, read-only Firecode audit that combines citation verification with adversarial judge simulation. Use before a demo freeze, after any change that moves the top gaps, or whenever evidence, citation, schema, ranking, scope/timing, or calibration claims are introduced or revised.
---

# Artifact Red Team

Use the `artifact-red-team` agent as the sole full-context audit pass for the selected artifact set. Do not run the separate evidence-auditor and judge-simulator over the same set unless the user explicitly requests independent corroboration.

## Run the audit

1. Freeze the audit target: identify the exact output directory or files, the top-k boundary, and the claim or change under review. Prefer the newest explicit target; never silently substitute a stale snapshot.
2. Start exactly one `artifact-red-team` agent. Pass raw file paths and the trigger only. Do not pass expected findings, prior conclusions, or pasted copies of large artifacts.
3. Require read-only work. The agent may inspect and calculate but must not edit artifacts, regenerate outputs, run mutating commands, or create caches or temporary files.
4. Return the agent's findings unchanged. Do not dilute a `NO-GO`; route each finding to the owning implementation task after the independent audit is complete.

## Context budget

- Index each large artifact once, then reuse small projections keyed by stable signal, roadmap, need, and gap IDs.
- Read cited source text directly. Never accept summaries, stored verification flags, stored rank order, or stated calibration status as proof.
- Inspect code and configuration only far enough to recover the active schema, verdict gates, score formula, thresholds, and calibration rules.
- Audit every presented top gap, then inspect below-cut candidates only to find the strongest plausible omission.

## Required coverage

Require one integrated pass to check: ID and quote resolution; latent-need support versus surface symptom; full-roadmap coverage and verdict correctness; ranking arithmetic and ordering; scope, dataset-age, snapshot, and timing honesty; earned versus merely labeled calibration; and one plausible omitted gap grounded in source IDs.

Accept only `FATAL`, `SERIOUS`, and `QUESTION` findings followed by one `GO` or `NO-GO` line. No prose preamble, process log, praise, or artifact edits.
