# The Silent Stakeholder — Architecture & Implementation Plan

> Surface the TOP 3–5 user needs a product's roadmap is missing/under-serving, from the gap
> between a real product's **GitHub roadmap** (issues + milestones) and its **user-signal corpus**
> (reviews/tickets) — each gap carrying a confidence score, an ID-level evidence trace, and a
> verdict (IGNORED / UNDER-PRIORITIZED / MISUNDERSTOOD). Ranked by evidence strength.
>
> *This originally read "a calibrated confidence". Nothing shipped is calibrated — no adjudicated
> labels exist — so the goal is restated as what the system actually delivers. See
> [`eval/STATUS.md`](eval/STATUS.md).*

> [!IMPORTANT]
> **Implementation audit — 2026-07-31.** This document preserves the original design brief, but
> several assumptions below were invalidated by primary-source research and the first real run.
> Where this notice conflicts with the older plan, this notice and
> [`docs/RESEARCH_AUDIT.md`](docs/RESEARCH_AUDIT.md) govern:
>
> - the bundled reviews are historical (2016–2017), so a 2026 GitHub snapshot is an
>   `exploratory_snapshot`, not evidence that current product intent ignored those users;
> - public issues and milestones are a **public-planning proxy**, not the complete roadmap or proof
>   of internal priority;
> - the live WordPress snapshot contained 769 open issues and 5 open milestones after 18 pull
>   requests were removed; only about 3.1% of those issues were milestone-assigned;
> - unlabeled runs report an **evidence score**, never a probability. The project permits pilot
>   error analysis at 30–99 labels, cross-fitted Platt scaling at 100–999, and comparison with
>   isotonic regression only at 1,000+ labels;
> - the default live model is pinned to `gemini-3.5-flash`, API `v1`, with
>   `google-genai==2.10.0`; the older free-tier and “newest GA” statements below are not release
>   guarantees;
> - ODI- and Kano-shaped features are explicitly heuristics unless validated by the survey methods
>   those frameworks require.
>
> The runnable system, release gates, and known blockers are summarized in `README.md`,
> `docs/RELEASE_CHECKLIST.md`, and `docs/MODEL_CARD.md`.

> [!NOTE]
> **Verified run and audit outcome — 2026-07-31, commit `33b3e1e`.** The first reproducible
> real-corpus run. Numbers below supersede any figure elsewhere in this document.
>
> | | |
> |---|---|
> | reviews → signals | 3,200 of 288,065 package rows → **2,974** (226 duplicates collapsed) |
> | roadmap records | **774** — 769 issues + 5 milestones, **17** pull requests dropped |
> | needs / distinct titles | **6 / 6** |
> | top gaps | **5** — two `MISUNDERSTOOD`, three `UNDER-PRIORITIZED` |
> | quote spans verified | **875 / 875** exact against immutable source text |
> | calibration | **none** — `calibrated: false`, `label_count: 0` |
>
> The PR-drop count is 17 in this run; the audit notice above says 18, from an earlier snapshot.
> Reproducibility is now provable: two independent runs produce byte-identical artifacts and
> `run_manifest.json` pins a `pipeline_config_sha256` matching the working tree.
>
> **Two gates were run against these artifacts.** `release-evidence` returned **BLOCKED** and
> `artifact-red-team` returned **NO-GO**. What passed: evidence and quote integrity, calibration
> language, UI scope visibility, reproducibility, and data protection. What did not, in priority
> order — full detail in `README.md` § *Known release blockers*:
>
> 1. `docs/SLIDES.md` describes a different, earlier run (claims 0 `MISUNDERSTOOD`; ships 2).
> 2. The pre-clustering filters (1,407 praise signals, 3 unnameable clusters, 30.6% citation rate)
>    are disclosed only in `out/needs.json` metadata — not in the manifest, not in the UI.
> 3. JTBD statements are templates from an eight-domain table, not inferences; two of them match
>    0 of their own cited signals.
> 4. `UNDER-PRIORITIZED` is near-vacuous while only `--github-state open` is ingested — 99.5% of
>    roadmap items qualify as low priority by construction.
> 5. 98.6% of roadmap items post-date the last review, so verdicts are 2026-snapshot coverage
>    checks, not historical judgments.
>
> Also disproved: `config/pipeline.json` claims the `MISUNDERSTOOD` verdict is backend-invariant.
> Swapping only the embedder moves both `MISUNDERSTOOD` verdicts to `IGNORED`
> (`docs/contracts/REQ-main-4-backend-invariance-claim-is-false.md`).

---

## 0. Reframing the task — what is actually being graded

This is **not** a summarizer and **not** a complaint-frequency counter. Both score poorly. The graded
object is a *latent* need — the job a user is trying to do that the complaint only hints at — plus a
**proof** that it's real and a **proof** that the roadmap misses it. Two scoring layers:

1. **Correctness & rigor** — every gap must be provable from the data. Plausible-but-wrong = penalty;
   missing an obvious one = penalty. Judges literally follow your evidence trace by ID.
2. **Live defense** — "Why rank this #1?" / "Here's a gap you missed — why?" / "Defend this confidence."
   If you can't reason live about any number you printed, you built a demo, not a system.

**Governing design principle:** *every number a judge can attack must trace to a mechanism, not a vibe.*
So the system separates (a) deterministic, inspectable signal processing, (b) LLM inference that is
**always ID-grounded and self-checked**, and (c) a calibration layer that maps raw scores to real
probabilities you can show on a reliability curve. No black box you can't open on stage.

### The three traps to beat
- **"You just counted complaints."** → Defeated by a distinct *second-order* extraction step (JTBD + Kano)
  that runs *after* clustering, plus a priority-aware gap verdict. Frequency is one input feature, not the answer.
- **"You hallucinated that evidence."** → Defeated by ID-constrained generation + code-side ID validation +
  quote-back verification. The LLM is structurally incapable of citing a signal that doesn't exist.
- **"Defend 90%."** → Defeated by isotonic/Platt calibration on a hand-labeled dev set + a reliability diagram.

---

## 1. The data decision (SOLVED — highest-leverage choice)

Only `sealuzh/app_reviews` supports the required review↔roadmap join. Verified facts (agent counted the raw CSV):

- Dataset: **288,065 reviews / 395 open-source Android apps**, crawled ~2016–2017. Columns (HF):
  `package_name, review, date, star`. Richer raw CSV (recommended) adds `id, version_id`:
  `https://raw.githubusercontent.com/sealuzh/user_quality/master/csv_files/reviews.csv`
- The `package_name` → GitHub repo mapping is the join key. **Watch the traps:** Telegram & Wikipedia
  have GitHub **issues disabled** (no roadmap to diff); Google Play Services is closed-source.

### Ranked app candidates (usable = big review volume AND live issues+milestones)

| Rank | App | package_name | Repo | Reviews | Open issues | Milestones | Why |
|---|---|---|---|---|---|---|---|
| **#1** | **PPSSPP** | `org.ppsspp.ppsspp` | `hrydgard/ppsspp` | **9,771** | 1,358 | 4 (incl. `Future`, `Future-Prio`) | Largest usable volume by 3×; backlog buckets are a goldmine for latent needs |
| #2 | WordPress (Android) | `org.wordpress.android` | `wordpress-mobile/WordPress-Android` | 3,200 | 789 | 5 (dated releases + `Future`) | Best "clean corporate roadmap vs messy user reality" narrative |
| #3 | AntennaPod | `de.danoeh.antennapod` | `AntennaPod/AntennaPod` | 1,433 | 344 | 4 (thematic epics) | Best roadmap *hygiene* — epic-style themes to diff against |
| bkp | K-9 Mail | `com.fsck.k9` | `thunderbird/thunderbird-android` | 1,560 | 1,053 | 3 | Solid |
| bkp | AnkiDroid | `com.ichi2.anki` | `ankidroid/Anki-Android` | 890 | 357 | 3 | Solid |

**DECISION (locked): primary = WordPress for Android; PPSSPP = "does it scale?" appendix.**
Judges are ServiceTitan engineers (enterprise B2B SaaS). WordPress wins the room because its roadmap is a
real, milestone-driven PM board (**7 open + 251 closed milestones**, dated code-freeze/release milestones) —
the exact "shipped-vs-planned vs. what users actually needed" artifact they recognize. PPSSPP's larger volume
buys tighter clusters but its needs are game-compat bug triage, which reads as a consumer-gaming niche to B2B
judges: **volume, wrong story.** ~3,200 reviews is *enough* for reliable HDBSCAN clustering + isotonic
calibration (pre-empt "is 3.2k enough?" with a cluster-size + calibration slide). Run the identical pipeline
on PPSSPP's ~9.7k as a backup slide to prove scale robustness. AntennaPod is the fallback if WordPress's
roadmap parses messier than expected.
*(A support-ticket dataset can optionally be layered in as a second `source` for the "source diversity"
confidence feature, but its tickets are synthetic/unrelated — treat as a demonstration of multi-source
fusion, not real product signal, and disclose that.)*

---

## 2. Knowledge base — everything to read/have before coding

### Data & API
- Reviews dataset: https://huggingface.co/datasets/sealuzh/app_reviews  · raw CSV above · companion `versions.csv`
- GitHub REST (roadmap side), all with `Accept: application/vnd.github+json` + `Authorization: Bearer <PAT>`:
  - Milestones (roadmap spine): `GET /repos/{owner}/{repo}/milestones?state=all&per_page=100`
  - Issues: `GET /repos/{owner}/{repo}/issues?state=all&per_page=100&page=N` — **drop items with a `pull_request` key** (PRs leak in)
  - Issues in a milestone: `?milestone={number}` (`*`=any, `none`=un-roadmapped ← the unmet-need goldmine)
  - Labels: `GET /repos/{owner}/{repo}/labels?per_page=100` (find `enhancement`/`feature-request`)
  - Pagination: follow `Link` header `rel="next"`, don't hand-increment. Rate limits: **60/hr unauth, 5,000/hr with PAT** → use a PAT.
  - GitHub has no native "epic": roadmap = **milestones** (dated releases + backlog buckets) + labels + issue cross-refs.

### Methodology (cite these live — they turn "our weighting" into "an established formula")
- BERTopic pipeline (SBERT→UMAP→HDBSCAN→c-TF-IDF): https://maartengr.github.io/BERTopic/algorithm/algorithm.html · https://github.com/MaartenGr/BERTopic
- Jobs-to-be-Done / Outcome-Driven Innovation — **Opportunity Score = importance + max(importance − satisfaction, 0)** (0–20; >15 extreme, 12–15 low-hanging): https://en.wikipedia.org/wiki/Outcome-Driven_Innovation · https://www.iapm.net/en/blog/opportunity-score/
- Kano model / latent (attractive) needs taxonomy — basic / performance / excitement: https://www.ifm.eng.cam.ac.uk/research/dmg/tools-and-techniques/kano-model/
- LLM aspect-based sentiment: https://arxiv.org/pdf/2310.18025
- Confidence via self-consistency (2 samples suffice; verbalized confidence is overconfident): https://openreview.net/forum?id=66D3rZrNjV · https://arxiv.org/pdf/2404.09127
- Calibration (isotonic vs Platt, ECE, reliability diagrams): https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf · https://www.kdnuggets.com/a-deep-dive-into-calibration-of-language-models-platt-scaling-isotonic-regression-temperature-scaling
- Citation hallucination is 11–57% in the wild → grounding is mandatory: https://arxiv.org/pdf/2510.17853
- SBERT similarity thresholds (~0.5–0.6 "same topic"; calibrate your own): https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html
- Embedding model picks (MTEB): https://modal.com/blog/mteb-leaderboard-article
- Structured-output libs: `instructor` https://python.useinstructor.com/ · `outlines` (token-level ID constraints)
- **Karpathy style reference** (design philosophy, not a dependency): https://github.com/karpathy/nanoGPT · https://github.com/karpathy/nanochat — minimal, single-purpose readable scripts, no framework indirection a judge can't follow.

---

## 3. Architecture — the pipeline

Canonical data model FIRST (the anti-hallucination backbone). Every atomic input gets a stable ID before
anything touches it; the ID table is the single source of truth and the **only** thing the LLM may cite.

```
signals[]:  {id:"S0431", source, text, timestamp, rating}
roadmap[]:  {id:"R017", type:"issue|milestone", title, body, state, labels[], milestone, milestone_due, created_at}
```

**Stage 1 — Latent need inference (signals → candidate needs)**
- 1a. Embed (same model as roadmap) → UMAP → HDBSCAN (noise stays noise; no manufactured themes) → c-TF-IDF labels (BERTopic).
- 1b. Aspect-based sentiment per signal → `(aspect, sentiment, intensity)` so "slow export" ≠ "love export".
- 1c. **Second-order lift (the differentiator):** one schema-constrained LLM call per cluster →
  `{latent_need, jtbd_statement, kano_class, root_cause_hypothesis, supporting_signal_ids[]}`.
  `supporting_signal_ids ⊆ ids fed in` (verified in code). ODI opportunity score sets priority, not raw count.

**Stage 2 — Roadmap-vs-signal gap detection**
- 2a. Embed roadmap items with the SAME model → cosine(need, each roadmap item). `s*=max`, `r*=argmax`.
- 2b. Verdict decision tree (deterministic gate; LLM only adjudicates the ambiguous band, and must cite `r*` + quote):
```
if s* < τ_low:                         → IGNORED
elif s* ≥ τ_high:
    symptom_sim = cos(need.symptom, r*)
    latent_sim  = cos(need.jtbd, r*)
    if symptom_sim − latent_sim > δ:   → MISUNDERSTOOD   (addresses symptom, misses the job)
    elif priority_is_low(r*):          → UNDER-PRIORITIZED
    else:                              → COVERED (drop)
else (τ_low ≤ s* < τ_high):            → LLM adjudicator, must cite roadmap ID + quote
```
- `priority_is_low(r*)`: milestone null/backlog, `milestone_due` >2 quarters out, open+old `created_at`, no priority label.
- `τ_low, τ_high, δ` are **tuned on a 10–20 pair hand-labeled dev set**, not hardcoded (say this in defense).

**Stage 3 — Confidence calibration (the number you defend)**
- Feature vector per gap, all ∈[0,1]: `vol` (log #distinct signals), `div` (source diversity), `sent`
  (ABSA intensity), `rec` (recency-weighted mass), `cons` (1 − contradictions/support), `selfc`
  (LLM self-consistency — **N=3–5 independent `generate_content` calls at temperature≈0.7**, majority-vote
  share / agreement-frequency; `candidate_count` is unreliable on Gemini so use separate calls), `agree`
  (cluster+ABSA+LLM method agreement, 0/⅓/⅔/1).
- `raw_conf = sigmoid(Σ wᵢ·featureᵢ)`, weights start equal, tuned on dev set.
- **Do not trust the LLM's verbalized %** — use consistency-across-samples as the primary uncertainty signal;
  fuse generative + feature signals with min/product/harmonic-mean (not naive average).
- **Calibrate:** `IsotonicRegression` (≥~30 dev labels) or Platt/`CalibratedClassifierCV` (fewer) → real probability.
- **Report ECE + Brier + reliability diagram** on the dev set. This plot is the single highest-ROI defense artifact.
- **Rank key = `calibrated_conf × opportunity_score`** so high-confidence-but-trivial can't outrank critical-but-slightly-less-certain. State the tie-break.

**Stage 4 — Evidence tracing / anti-hallucination (4 stacked, cheap)**
1. ID-constrained generation (Pydantic enum of real IDs via `instructor`; `outlines` for hard token-level constraint).
2. Code-side assert `set(cited) ⊆ set(provided)`; drop/re-ask on violation.
3. Quote-back: model returns the exact substring it relied on; verify it occurs in that signal (fuzzy ≥ threshold).
4. Adversarial self-critique pass: a skeptic LLM labels each gap DEFENSIBLE/WEAK/UNSUPPORTED → downgrade/cut. (Pre-simulates the judge.)

**Stage 5 — Rank, output top 3–5.** Per-gap object:
```json
{"rank":1,"latent_need":"...","jtbd":"...","kano_class":"basic","verdict":"MISUNDERSTOOD",
 "matched_roadmap_id":"R017","calibrated_confidence":0.71,"opportunity_score":16.2,
 "evidence":{"signal_ids":["S0431","S0442"],"quotes":[{"id":"S0431","span":"..."}]},
 "critique":"DEFENSIBLE","why_rank":"opp 16.2 × conf 0.71"}
```

**Data flow:** `signals.json + roadmap.json` → Stage1 → `needs.json` → Stage2 → `gaps.json` → Stage3 (calibrated conf) → Stage4 (validate/verify/critique) → Stage5 → `top_gaps.json`. Every intermediate cached on disk; one command re-runs any stage live.

---

## 4. Tech stack (minimal / hackable / Karpathy-style — no framework a judge can't follow)

| Concern | Pick | Note |
|---|---|---|
| Embeddings | `sentence-transformers` → `BAAI/bge-small-en-v1.5` or `all-MiniLM-L6-v2` | fast, tiny, strong for clustering; no 8B embedder in a hackathon |
| Topics | `BERTopic` | wraps UMAP+HDBSCAN+c-TF-IDF, interpretable labels |
| Clustering (raw) | `hdbscan` + `umap-learn` | keep centroids for gap matching |
| Vector store | **none** — `numpy` cosine | corpora are small; FAISS/Chroma is ceremony + one more thing to defend |
| LLM | **Gemini via `google-genai` SDK on Vertex AI** (`Client(vertexai=True, location="us-central1")`), model `gemini-3.5-flash` (or newest GA `gemini-3.6-flash`) | Flash for everything — Pro is Preview-only, bad for a live demo. NOT Claude (no key). |
| LLM structured output | **native `response_schema` + `response_mime_type="application/json"`** with Pydantic; **dynamically enum-inject allowed IDs** into the citation field | Native constrained decoding makes hallucinated IDs *structurally impossible*. Wrap with `instructor` only for its retry-on-validator loop. Keep schemas FLAT (Gemini has no `$ref`/`oneOf`/`Union` except `Optional`). |
| Calibration | `scikit-learn` `IsotonicRegression`/`CalibratedClassifierCV` + a 15-line ECE/reliability plot | the defensibility artifact |
| Orchestration | plain Python, one file per stage, cached JSON | inspectable end-to-end |
| Data pull | `datasets` / `pandas` (reviews) + `requests` (GitHub) | — |
| Viz/demo | `matplotlib` (reliability curve) + optional `streamlit` for the live gap explorer | see §11 |

Proposed repo layout (flat, readable):
```
firecode/
  data/            raw_reviews.csv, roadmap.json (cached pulls)
  out/             signals.json, roadmap.json, needs.json, gaps.json, top_gaps.json, calibration.png
  src/
    schema.py      pydantic models (Signal, RoadmapItem, LatentNeed, Gap) — the ID contract
    ingest.py      pull reviews + GitHub → signals.json + roadmap.json  (assign IDs here)
    needs.py       Stage 1: embed→cluster→ABSA→LLM latent-need extraction
    gaps.py        Stage 2: cosine match + verdict tree
    confidence.py  Stage 3: features + calibration + reliability plot
    verify.py      Stage 4: ID-validate + quote-back + self-critique
    rank.py        Stage 5: rank + emit top_gaps.json
    run.py         orchestrates; `python -m src.run --app ppsspp`
  eval/dev_labels.json   10–30 hand-labeled gaps for threshold + calibration tuning
  README.md
```

---

## 5. What to add to Claude (skills / subagents / MCPs / plugins / CLAUDE.md)

### CLAUDE.md (create in repo root — do this first once app is chosen)
Pin: chosen app + repo + package_name, the ID-scheme contract, "LLM may only cite existing IDs",
stack choices, exact file responsibilities, and the "every number traces to a mechanism" principle so
every future edit respects the anti-hallucination invariants.

### Skills to lean on (already available — no install needed)
- **`deep-research`** / **`gpt-researcher`** — already used for the groundwork; reuse to expand methodology or verify a technique mid-build.
- **`dataviz`** — invoke before building the reliability diagram / gap dashboard so the demo visuals read as one system.
- **`artifact-design`** + **`Artifact`** — to publish the final gap report / dashboard as a shareable page for judges.
- (`update-config` if we want hooks, e.g. auto-run tests on save.)
- **NOT `claude-api`** — we're on Gemini, not Claude. Use the google-genai docs pattern in §4 instead.

### Subagents (Agent tool) to use during the build
- **`general-purpose`** — parallel data-quality probes (e.g. one agent profiles review noise/sarcasm, another
  maps every milestone→issue for the chosen repo) and independent methodology spikes.
- **`Explore`** — fast codebase/file sweeps once the repo grows.
- **Adversarial-verifier pattern** — spin up skeptic subagents to attack each candidate gap before the demo
  (mirrors Stage 4's self-critique at the agent level). Optional: run a `Workflow` (find→verify→rank) if you
  opt into multi-agent orchestration for an exhaustive gap sweep.

### MCPs to connect
- **None strictly required** — GitHub is a plain REST pull with a PAT (simpler + fully inspectable for defense).
- Optional convenience: a GitHub MCP server if you'd rather not hand-roll pagination. Trade-off: one more
  dependency to explain on stage. Recommendation: **hand-roll `requests`** for transparency.
- The connected Google Drive/Slack/Gmail MCPs are not relevant to this task.

### Plugins
- None needed. This is a self-contained Python project; the value is in method rigor, not tooling.

### Secrets / accounts to have ready
- **GitHub Personal Access Token** (public-repo read scope) — for 5,000/hr rate limit. Put in `.env`, git-ignore it.
- **Gemini / Vertex AI access** — the Google Cloud project + service credentials. **⚠️ ROTATE the key that was
  pasted in chat** (it's compromised the moment it lands in a log), then store the new one via `.env` /
  `GOOGLE_APPLICATION_CREDENTIALS`, never in source. **Enable billing (Tier 1)** for usable RPM.
- (Optional) Kaggle API token — only if layering a support-ticket dataset for the diversity feature.

---

## 6. Python dependencies
```
sentence-transformers  bertopic  hdbscan  umap-learn  scikit-learn
pandas  numpy  datasets  requests  python-dotenv
google-genai  pydantic  instructor   # instructor optional (retry wrapper only)
matplotlib  streamlit                 # streamlit = the live gap-explorer demo
```
Pin versions once chosen; keep a `requirements.txt`. **Embeddings run LOCALLY** (bge-small/MiniLM or Google's
EmbeddingGemma via sentence-transformers) — zero network dependency so the live demo can't die on conference
Wi-Fi; precompute once, cache to `.npy`/parquet. **Gemini is used only for the LLM reasoning layer.**
**Enable billing (Vertex Tier 1)** — free tier ~5–15 RPM will serialize hundreds of calls into a demo-fragile run.

---

## 7. Build phases (suggested order)
1. **Decide app + write CLAUDE.md + repo skeleton + `schema.py`.** (The ID contract is load-bearing.)
2. **`ingest.py`** — pull reviews (filter to app) + GitHub issues/milestones (drop PRs); assign IDs; cache. Sanity-count.
3. **`needs.py`** — embedding→cluster→ABSA→latent-need extraction; eyeball `needs.json` for real latent (not surface) needs.
4. **`gaps.py`** — cosine match + verdict tree; hand-label the 10–30 dev gaps for tuning `τ_low/τ_high/δ`.
5. **`confidence.py`** — features + isotonic/Platt calibration + reliability plot. This is the defense centerpiece.
6. **`verify.py`** — ID validation + quote-back + adversarial self-critique.
7. **`rank.py` + `run.py`** — end-to-end; emit top 3–5.
8. **Demo layer** — reliability curve + a gap explorer (each gap → its evidence quotes → the roadmap item it misses),
   and a one-command re-run so a judge's "you missed X" becomes a live "here's X at rank #6, s*=0.48, conf=0.4".
9. **Red-team rehearsal** — run adversarial subagents against your own top-5; pre-answer "why #1 / defend conf / gap you missed".

---

## 8. Two things that specifically win the live defense
1. **Every stage's JSON on disk + one-command re-run.** Judge names a missed gap → re-run Stage 2, show its s*/conf/rank. *Principled cut beats claimed omniscience.*
2. **The reliability diagram.** "Defend this confidence" is unanswerable with a formula; trivially answerable with
   "here's our calibration curve near the diagonal, ECE = X — our 0.7-bucket gaps were right 68% of the time."

---

## 9. Key risks & mitigations
- **Review vintage (2016–17) vs current roadmap** → frame as "historical unmet need still unaddressed today" (a *feature* of the narrative). Optionally note which gaps map to still-open issues.
- **Thin milestones on some repos** → PPSSPP/WordPress chosen partly for milestone richness; `milestone=none` bucket is itself signal.
- **Sarcasm/duplicates/contradictions in reviews** → that's the point; ABSA + `cons` feature + dedup by embedding handle it, and surviving contradiction *raises* defensibility.
- **LLM cost/latency** → small models for embeddings; batch LLM calls per cluster (dozens, not thousands); cache everything.
- **Over-engineering** → resist FAISS/LangChain/agent frameworks; the grade is rigor + defensibility, and a readable script is more defensible than a framework.

---

## 10. Decisions (LOCKED)
1. **App:** WordPress for Android (primary) · PPSSPP (scale-robustness appendix) · AntennaPod (fallback).
2. **LLM:** Gemini `gemini-3.5-flash` on Vertex AI via `google-genai`, native `response_schema`, N=3–5 self-consistency. Embeddings LOCAL.
3. **Deliverable:** **Streamlit gap-explorer** (each gap → evidence quotes → the roadmap item it misses, + one-click live re-run) backed by a clean cached CLI pipeline, plus the reliability diagram. Best surface for the ServiceTitan "why #1 / gap you missed / defend confidence" grilling; optionally mirror the final report to an Artifact page.
4. **"Karpathy codebase":** interpreted as *style* — minimal, single-purpose, readable scripts, no framework indirection a judge can't follow. (Not vendoring nanoGPT; say if you want a from-scratch component.)

---

## 11. Team of 4 — task ownership (parallelizable, with clean interfaces)

The `schema.py` ID contract + the on-disk JSON handoffs (`signals.json → needs.json → gaps.json → top_gaps.json`)
are the interfaces, so all four can work in parallel after a 30-min kickoff that agrees the schema. Suggested split
by strength; rebalance freely.

| Member | Owns | Deliverables | Depends on | Defense they must be able to give |
|---|---|---|---|---|
| **M1 — Data & Ingest** | `ingest.py`, `schema.py`, GitHub + reviews pull | `signals.json` + `roadmap.json` with stable IDs; PR-filtering; milestone/priority parsing; dedup | nothing (unblocks everyone first) | "How is a roadmap item's priority derived? Why these IDs? Data provenance/vintage?" |
| **M2 — Needs (NLP core)** | `needs.py` — embeddings, HDBSCAN/BERTopic, ABSA, latent-need LLM extraction (JTBD+Kano) | `needs.json` (latent needs w/ supporting IDs) | M1's `signals.json` | "Why is this a *latent* need, not a complaint? Why these clusters? Show a JTBD/Kano reframe." |
| **M3 — Gaps, Confidence & Calibration** | `gaps.py` (verdict tree), `confidence.py` (features + isotonic/Platt + ECE/reliability plot), `eval/dev_labels.json` | `gaps.json`, calibrated confidences, **the reliability diagram** | M2's `needs.json` + M1's `roadmap.json` | "Defend this confidence number. Why IGNORED vs MISUNDERSTOOD? Show the calibration curve/ECE." |
| **M4 — Verify, Demo & Defense** | `verify.py` (ID-validate + quote-back + adversarial self-critique), `rank.py`, `run.py`, Streamlit gap-explorer, red-team rehearsal | `top_gaps.json`, the live demo, the "gap you missed → live re-run" flow, rehearsed Q&A | M3's `gaps.json` (integrates last) | "Prove no evidence is hallucinated. Re-run live on a gap we name. Walk the whole system." |

**Cross-cutting (everyone):** each owner writes 2–3 sentences of "why my numbers are defensible" and keeps their
stage's JSON reproducible from one command. **Critical path = M1 → M2 → M3 → M4**, so M1 sprints first (day-1 morning),
M4 builds the Streamlit shell + red-team harness against mock JSON in parallel, then integrates real data last.
**Suggested cadence:** Day 1 AM kickoff+schema+M1 ingest → Day 1 PM M2 needs + M4 shell → Day 2 AM M3 gaps/calibration →
Day 2 PM M4 verify+demo+red-team rehearsal (M1/M2/M3 pre-answer their defense questions).
