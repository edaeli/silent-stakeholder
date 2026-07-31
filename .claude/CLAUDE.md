# .claude/ — harness configuration

How agents working in this repo inherit the project's hard-won rules.

## Skills (`.claude/skills/`)

Load these *before* editing the area they govern, not after something breaks.

Load `firecode-agent-routing` before delegating. In a branch-based parallel
session, load `parallel-git-protocol` first.

| Skill | Governs |
|---|---|
| `evidence-contract` | Any prompt, response schema, or citation/evidence handling |
| `gemini-vertex` | Any code that talks to Gemini/Vertex; credentials; quotas |
| `latent-need-method` | Clustering, need extraction, the seven lenses, JTBD/Kano/ODI |
| `gap-verdict-calibration` | Verdict tree, thresholds, confidence, calibration |
| `defense-drill` | Demo prep and live-defense rehearsal |
| `pipeline-ops` | Running, re-running, caching, debugging stages |
| `parallel-git-protocol` | Branch identity, ownership, commits, resync, conflicts |
| `cluster-quality` | Cluster stability, distinctness, noise, and generic-label checks |
| `labeling-protocol` | Blind labels, adjudication, leakage control, calibration inputs |
| `demo-ui` | Streamlit demo structure, scope visibility, and presentation UX |
| `firecode-agent-routing` | Smallest-agent selection and compact lane capsules |
| `release-evidence` | Fresh deterministic release, manifest, ranking, and UI checks |
| `artifact-red-team` | One independent evidence-and-defense audit before release |

**Do not load the built-in `claude-api` skill.** This project uses Gemini; that
skill is for the wrong provider and its guidance will not apply.

## Agents (`.claude/agents/`)

Three existing agents own the analytical stages; the release and audit agents
provide read-only gates around their combined output.

| Agent | Use for |
|---|---|
| `ingest-engineer` | M1 — data, GitHub pull, ID minting, priority metadata |
| `needs-scientist` | M2 — clustering, lenses, JTBD/Kano extraction |
| `gap-calibrator` | M3 — verdict tree, confidence, calibration |
| `evidence-auditor` | Verify every citation and quote before freezing artifacts |
| `judge-simulator` | Adversarial ServiceTitan judge; red-team the ranked output |
| `research-synthesizer` | Reconcile the Claude/Gemini/GPT research streams |
| `release-evidence` | Read-only release gate over tests, artifacts, manifests, and UI |
| `artifact-red-team` | Read-only combined evidence audit and judge simulation |

Run `release-evidence`, then `artifact-red-team`, before any demo freeze. The
older `evidence-auditor` and `judge-simulator` remain available for narrow checks,
but do not run both when one `artifact-red-team` pass covers the same artifact set.

## `settings.json`

Allowlists the read-only and routine commands this project runs constantly, and
**denies reads of `.env` and credential files** so a key cannot leak into a
transcript, a fixture, or a screenshot.

## Working alongside other agents

More than one agent works in this repo concurrently. Before writing a file,
check whether it already exists and read it. Extend rather than replace, and
never rewrite another agent's unrelated changes — mismatched duplicate
implementations of the same stage are the main way parallel work goes wrong here.
