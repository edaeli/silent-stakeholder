---
name: firecode-agent-routing
description: Route Firecode work to the smallest existing specialist with a compact context capsule and collision-safe ownership. Use before creating or dispatching a Firecode subagent, splitting parallel work, assigning repository files, or deciding whether a task needs a specialist at all.
---

# Firecode agent routing

Use the existing catalog. Do not create a new specialist when one already owns the domain.

## Route by domain

| Task | Agent | Load with it |
|---|---|---|
| Corpus, license, GitHub scope, IDs, ingest counts | `ingest-engineer` | `evidence-contract`, `pipeline-ops` |
| Embeddings, clusters, latent framing, JTBD/Kano | `needs-scientist` | `latent-need-method`, `cluster-quality` |
| Matching, verdicts, thresholds, labels, calibration | `gap-calibrator` | `gap-verdict-calibration`, `labeling-protocol` |
| Fresh release checks, manifests, ranking, UI visibility | `release-evidence` | `release-evidence` |
| Independent final claim/evidence attack | `artifact-red-team` | `artifact-red-team`, `evidence-contract` |
| Reconcile two or more real research streams | `research-synthesizer` | primary-source material only |

Use `evidence-auditor` or `judge-simulator` only for a deliberately narrow legacy check. Prefer one `artifact-red-team` pass when both evidence and defense need review.

## Decide whether to delegate

Keep a task local when it is one small change, needs shared evolving context, or touches the same files as active work. Delegate only when the task has a bounded output and independent state. Run parallel agents only when their write sets are disjoint; make auditors read-only.

For branch-based Claude sessions, load `parallel-git-protocol` first and obey its ownership table. Never use delegation to bypass branch ownership.

## Send a lane capsule

Pass only this task-local capsule, not the conversation transcript:

```text
GOAL: one measurable outcome
BASE: commit SHA and explicit artifact/run timestamp
READ: minimum files or artifact paths
WRITE: exclusive paths, or READ-ONLY
FROZEN: paths that must not change
INPUT: exact schema/artifact names
OUTPUT: exact report or file contract
VERIFY: one command or deterministic check
STOP: ambiguity, missing input, license/secrets, or ownership conflict
```

Keep the capsule under 12 lines when possible. Give raw artifacts, not another agent's conclusions. Never pass credentials, `.env`, ignored review data, or a supposed answer.

## Integrate efficiently

1. Inspect the exact diff or report; do not trust a success summary alone.
2. Reject out-of-lane edits before reviewing their content.
3. Run the narrow check once, then the full suite once after independent work lands.
4. Use `release-evidence` for deterministic release checks.
5. Use `artifact-red-team` last; do not tell it the intended verdict.

Never let an agent create its own calibration ground truth. Human labels remain blind, independent inputs.
