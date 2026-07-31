# Team of 4 — ownership, interfaces, and cadence

Four people, one critical path. The interfaces below are what let everyone work
at once instead of queueing behind M1.

## The interface contract (agree this first, change it never)

`src/schema.py` plus the on-disk JSON artifacts are the only coupling between
owners:

```
signals.json + roadmap.json  ->  needs.json  ->  gaps.json  ->  top_gaps.json
        M1                          M2             M3             M4
```

Once the schema is agreed, each owner can develop against **fixtures** for their
input without waiting for the upstream stage to be finished. Do that — waiting is
the main way a 4-person hackathon team wastes a day.

---

## M1 — Data & Ingest

**Owns:** `src/ingest.py`, `config/apps.json`, raw data caching
**Ships:** `signals.json`, `roadmap.json` with immutable IDs + priority metadata
**Agent:** `ingest-engineer`

- Reviews filtered to `org.wordpress.android`; GitHub issues **and** milestones
  for `wordpress-mobile/WordPress-Android`.
- Drop pull requests. Follow the `Link` header. Use a token (60/hr → 5,000/hr).
- Populate `PriorityMetadata.reasons` — that list becomes the UNDER-PRIORITIZED
  argument on stage.

**Sprint first.** Everyone is blocked on you; publish fixtures within the first
hour even if the real pull is still running.

**Must be able to defend:** "How is priority derived? Why these IDs? What is the
data's provenance and vintage?"

---

## M2 — Latent Needs (NLP core)

**Owns:** `src/needs.py`, `src/embedding.py`
**Ships:** `needs.json` — latent needs with supporting IDs, lenses, opportunity
**Agent:** `needs-scientist` · **Skill:** `latent-need-method`

- Cluster → aspect sentiment → one LLM call per cluster (never per review).
- Keep **both** `symptom` and `jtbd_statement`; M3 needs the pair for MISUNDERSTOOD.
- Compute the seven lens activations. Prefer needs where ≥2 lenses agree.

**You own the "is this a summarizer?" question.** If a need could be pasted into
a bug tracker as-is, it is a complaint — reframe it.

**Must be able to defend:** "Why is this a *latent* need and not a complaint?"

---

## M3 — Gaps, Confidence & Calibration

**Owns:** `src/gaps.py`, `src/confidence.py`, `eval/dev_labels.json`
**Ships:** `gaps.json`, calibrated confidences, **the reliability diagram**
**Agent:** `gap-calibrator` · **Skill:** `gap-verdict-calibration`

- Deterministic verdict tree; model adjudicates only the ambiguous band.
- Tune thresholds on hand-labeled dev pairs.
- At 30–99 labels, perform pilot error analysis only. Use cross-fitted Platt
  scaling at 100–999 labels; compare with isotonic at 1,000+. Below the selected
  release threshold, output **uncalibrated** — and say so.

**Build the reliability diagram early, not the night before.** It is the single
highest-ROI artifact in the build.

**Must be able to defend:** "Defend this confidence. Why IGNORED and not
MISUNDERSTOOD?"

---

## M4 — Verification, Demo & Defense

**Owns:** `src/verify.py`, `src/rank.py`, `src/run.py` (CLI: `demo` | `analyze`), `app.py`
**Ships:** `top_gaps.json`, the Streamlit explorer, the rehearsed defense
**Agents:** `evidence-auditor`, `judge-simulator` · **Skill:** `defense-drill`

- ID guard → quote-back check → adversarial critique → rank.
- The explorer must show, for any gap: its evidence quotes, the roadmap item it
  misses, and its position in the **full** ranked list (not just the top 5).
- Rehearse the live re-run until it takes under 30 seconds.

**Integrate last, start first.** Build the Streamlit shell and the red-team
harness against mock JSON on day 1 — do not wait for real data.

**Must be able to defend:** the whole system, plus "here's a gap you missed."

---

## Cadence

| When | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
| Day 1 AM | schema kickoff → **ingest** | fixtures + clustering | fixtures + verdict tree | Streamlit shell on mocks |
| Day 1 PM | priority metadata | needs extraction + lenses | thresholds + dev labels | verify + auditor |
| Day 2 AM | support M2/M3 | tune, re-run | **calibration + reliability plot** | rank + explorer |
| Day 2 PM | defense prep | defense prep | defense prep | **red-team rehearsal (all 4)** |

The 30-minute schema kickoff on day 1 is the highest-leverage meeting of the
hackathon. Do not skip it and do not let it run long.

## Rules for everyone

1. **Write your defense as you build.** Two or three sentences per stage on why
   your numbers hold up. Do not leave it to the last evening.
2. **Every stage reproducible from one command.** If it only works on your
   laptop, it does not work.
3. **Defend a stage you did not build.** In rehearsal, swap. Gaps in the shared
   story surface instantly.
4. **Nobody ships a number they cannot decompose.** "The model decided" is not an
   answer.
