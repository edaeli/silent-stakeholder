# The Silent Stakeholder

Find the three to five latent user needs that a product's public roadmap appears to ignore,
under-prioritize, or misunderstand—each with inspectable evidence IDs, checked quotes, an explicit
time scope, and a defensible ranking mechanism.

This repository is now a runnable implementation of `PLAN.md`, not only an architecture proposal.
It includes:

- deterministic review and GitHub ingestion with stable IDs;
- local embeddings, clustering, aspect sentiment, JTBD/Kano need inference, and offline fallbacks;
- a deterministic gap-verdict gate with optional Gemini adjudication;
- feature-derived confidence, plus cross-fitted Platt/isotonic calibration, ECE/Brier and a
  reliability diagram that are **implemented but have never run** — no adjudicated labels exist yet,
  so every shipped run is explicitly `uncalibrated`. See [Evaluation status](#evaluation-status);
- ID/quote verification and optional adversarial critique;
- a cached Streamlit explorer and judge challenge mode;
- a synthetic credential-free demo, tests, data/evaluation cards, threat model, and defense script.

## Important honesty contract

Three distinctions are enforced in code and UI:

1. Without independent human labels, confidence is an **uncalibrated ranking score**, not a
   probability.
2. Missing GitHub evidence means “not found in the inspected public scope,” not proof of a team's
   intent.
3. The supplied app reviews are historical. A current open-issue snapshot alone cannot prove that a
   2016–2017 need was ignored.

## Quickest start: no credentials

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[demo,dev]"
.\.venv\Scripts\python -m src.run demo
.\.venv\Scripts\python -m streamlit run app.py
```

The app will clearly display **DEMO DATA**. The fixtures are synthetic and test the complete evidence
navigation experience; they are not product findings.

Run the quality gate:

```powershell
.\scripts\verify.ps1
```

## Real WordPress run

The repository does not redistribute the review corpus—or processed artifacts containing verbatim
review text—because its published license is unknown.
Use the Hugging Face parquet file or the richer upstream CSV locally:

- [Hugging Face dataset card](https://huggingface.co/datasets/sealuzh/app_reviews)
- [upstream review CSV](https://raw.githubusercontent.com/sealuzh/user_quality/master/csv_files/reviews.csv)

> ### ⚠️ Do not substitute a "permissively licensed" mirror of this corpus
>
> Searching Hugging Face for an app-review dataset with a usable license turns up
> **`Sharathhebbar24/app_reviews_modded`, tagged `license: mit`**. It has **exactly 288,065 rows** —
> identical to the corpus above, plus one added column. It is a re-upload, and **an uploader cannot
> grant MIT on data they do not own the rights to.**
>
> Committing our corpus on the strength of that tag would publish unlicensed review text *while we
> believed we were clear* — worse than the current position, where we at least know we are blocked.
> Use the two links above and keep the data untracked.
>
> Rule of thumb: if a permissively-tagged dataset's row count matches an unlicensed upstream, it is
> the unlicensed upstream. Full survey of every alternative we checked, and why none of them work:
> [`docs/DATA_LICENSE_SURVEY.md`](docs/DATA_LICENSE_SURVEY.md).

The published parquet contains 288,065 reviews. Local profiling finds exactly 3,200 WordPress Android
rows and 2,974 deterministic signals after collapsing 226 exact text-and-rating duplicates.

Fetch the corpus to the path the recipe expects (`data/raw/` is gitignored; nothing it writes may be
committed):

```powershell
.\.venv\Scripts\python fetch_wp_reviews.py          # --app ppsspp / --verify-only also available
```

Copy `.env.example` to `.env`, then add a GitHub token if you need all closed history. Add Google
credentials only if you want the LLM inference layer.

```powershell
# Open public roadmap scope; works without a token when GitHub's shared rate limit is available.
.\.venv\Scripts\python -m src.ingest `
  --app wordpress `
  --reviews-csv data/raw/app_reviews.parquet `
  --github-state open `
  --out-dir data/processed/wordpress-open `
  --as-of 2026-07-31T00:00:00Z

# Deterministic analytical baseline. Produces uncalibrated ordering, never a fake percentage.
.\.venv\Scripts\python -m src.run analyze `
  --input-dir data/processed/wordpress-open `
  --out-dir out `
  --embedding sentence-transformers `
  --mode exploratory_snapshot `
  --as-of 2026-07-31T00:00:00Z

.\.venv\Scripts\python -m streamlit run app.py
```

### The embedding backend changes the verdicts

`--embedding` is not cosmetic. Swapping `sentence-transformers` for `hashing` moves both
`MISUNDERSTOOD` verdicts on this corpus to `IGNORED`, because the embedding selects the candidate
roadmap pool *before* the lexical coverage rule decides the verdict. Quote the backend whenever you
quote a verdict. (`config/pipeline.json` still describes the verdict as backend-invariant; that note
is wrong and tracked in `docs/contracts/REQ-main-4-backend-invariance-claim-is-false.md`.)

### macOS + conda: set these or the run dies silently

On macOS with conda-installed PyTorch, `--embedding sentence-transformers` **segfaults (exit 139)
with no Python traceback** — you get a leaked-semaphore warning and an empty `out/`, which looks
exactly like a hang. Constrain OpenMP threading:

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false KMP_DUPLICATE_LIB_OK=TRUE \
  python -m src.run analyze --input-dir data/processed/wordpress-open --out-dir out \
    --embedding sentence-transformers --mode exploratory_snapshot --as-of 2026-07-31T00:00:00Z
```

Always check the exit code; a silent 139 is easy to mistake for success.

### Verified run (2026-07-31, commit `33b3e1e`) — superseded, see note

> **Superseded 2026-08-01.** The lead's coverage-margin fix (`367771d`, `REQ-E-03`)
> landed after this table was written and removed one of the two `MISUNDERSTOOD`
> verdicts — the weak one, decided by a 4.8-point margin on generic login
> vocabulary. Current on the same corpus: **1 `MISUNDERSTOOD` / 5
> `UNDER-PRIORITIZED`**. The table below is kept as a dated record of that commit,
> not as the current result.

Two independent runs of the command above produced byte-identical `needs/gaps/top_gaps/verification`
artifacts, and `run_manifest.json` pins `pipeline_config_sha256` matching the working tree.

| | |
|---|---|
| signals / roadmap records | 2,974 / 774 (17 pull requests dropped) |
| needs / distinct titles | 6 / 6 |
| top gaps | 5 — two `MISUNDERSTOOD`, three `UNDER-PRIORITIZED` |
| quote spans verified | 875 / 875 exact against immutable source text |
| praise signals filtered pre-clustering | 1,407 |
| clusters dropped as unnameable | 3 |
| calibration | none — `calibrated: false`, `label_count: 0` |

For the defensible full path:

```powershell
# GITHUB_TOKEN is required because all-state pagination is exhaustive.
.\.venv\Scripts\python -m src.ingest `
  --app wordpress `
  --reviews-csv data/raw/app_reviews.parquet `
  --github-state all `
  --out-dir data/processed/wordpress-all `
  --as-of 2026-07-31T00:00:00Z

.\.venv\Scripts\python -m src.run analyze `
  --input-dir data/processed/wordpress-all `
  --out-dir out `
  --embedding sentence-transformers `
  --llm `
  --labels eval/dev_labels.json `
  --mode historical_archive_check `
  --as-of 2026-07-31T00:00:00Z
```

The production command refuses to calibrate from `eval/dev_labels.example.json`. The default policy
requires at least 100 matched, adjudicated labels with both outcomes and uses cross-fitted Platt at
modest sample sizes. Isotonic is not selected below 1,000 examples.

## Evaluation status

**Nothing in this repository has been calibrated.** Stating that plainly is the point of this
section — the number a judge sees is a ranking score, and we would rather be asked why than be
caught implying otherwise.

| Asset | State |
|---|---|
| `eval/labels.schema.json` | contract for a label file |
| `eval/dev_labels.example.json` | four illustrative rows; **rejected** by the calibrator by design |
| `eval/labeling_worklist.json` | stratified worklist ready for adjudication |
| `eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` | sealed key; see the contamination note below |
| `eval/dev_labels.json` | **does not exist** — this is the only missing piece |
| `out/calibration.png` | never produced, because the above does not exist |

What that means for claims:

- Every run emits `uncalibrated_evidence_score_not_probability`, `calibrated: false`,
  `label_count: 0`, and `calibrated_confidence: null` on every gap. The UI renders
  `Evidence score: X (uncalibrated)`.
- The defensible sentence is *"feature-derived, not a model's opinion, and explicitly not yet a
  probability."* The sentence *"here is the calibration that proves it"* is **false** and was
  retracted from the review docs on 2026-07-31 after `artifact-red-team` flagged it.
- Reaching a calibrated number needs ≥100 matched adjudicated labels with both outcomes, two
  independent reviewers, and out-of-fold predictions retained. See `docs/ANNOTATION_GUIDE.md` and
  the `labeling-protocol` skill.

**Contamination warning.** `eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` sits in the same
directory as the worklist it answers. The filename is the only barrier, and a filename is not an
access control. Anyone labelling can read it, which would silently void the calibration it exists to
enable. Move it out of the labelling working set before annotation starts.

## Configuration

| File/environment | Purpose |
|---|---|
| `config/apps.json` | package-to-GitHub join and primary/fallback products |
| `config/pipeline.json` | embeddings, clustering, verdict thresholds, confidence, verification |
| `GITHUB_TOKEN` | authenticated public repository reads; required for `--github-state all` |
| `GOOGLE_API_KEY` | Gemini Developer API path |
| `GOOGLE_GENAI_USE_VERTEXAI=true` + project/location | Vertex AI path |
| `FIRECODE_GEMINI_MODEL` | pinned experiment model; defaults to `gemini-3.5-flash` |
| `FIRECODE_OFFLINE=true` | prevent live model access |
| `FIRECODE_OUTPUT_DIR` | **pin the explorer to one cached run.** Read by `app.py` but previously undocumented — see below |

### ⚠️ Pin the explorer before demoing

`app.py` scans `out/` and offers **every** subdirectory containing a
`top_gaps.json` in a sidebar picker, with no quality distinction between them. If
several runs are cached — an earlier backend, a scale-appendix run, an audit
re-run — a viewer can select any of them, and every real run declares
`mode: deterministic_baseline`, so none carries a warning banner.

That matters because a run can be *real data* and still not be presentable: the
PPSSPP appendix is withheld (`REQ-E-01`) because its offline need titles are
fabricated WordPress vocabulary, yet it renders identically to the primary run.

So pin it explicitly rather than trusting the picker:

```powershell
$env:FIRECODE_OUTPUT_DIR="out"          # or the exact run you intend to show
.\.venv\Scripts\python -m streamlit run app.py
```

### ⚠️ The `sentence-transformers` live re-run needs two more variables offline

Tested with all outbound network blocked: `--embedding sentence-transformers`
**crashes** even with the model already cached, because the HuggingFace hub is
contacted on load —

```
RuntimeError: Cannot send a request, as the client has been closed.
```

Conference wifi failing is exactly the scenario the offline path exists for, so
set these for any demo re-run:

```powershell
$env:HF_HUB_OFFLINE="1"; $env:TRANSFORMERS_OFFLINE="1"
```

With them the same run completes in **12 s** (faster than online, no hub check).
`--embedding hashing` needs neither and completes in **3 s**.

Verified in a dress rehearsal (`docs/DEMO_DRESS_REHEARSAL.md`): the app starts
and serves in about a second, and the live re-run is **4 s** on the hashing
backend and **20 s** with `sentence-transformers` on a warm model cache — both
inside the 30-second budget the `demo-ui` skill requires.

Install the heavier NLP/LLM stack only when needed:

```powershell
.\.venv\Scripts\python -m pip install -e ".[all]"
```

## Artifacts

```text
signals.json
  └─> needs.json
roadmap.json ──┴─> gaps.json ─> verification.json ─> top_gaps.json
human labels ─────> calibration.png + run_manifest.json
```

Every canonical input and stage output remains readable JSON. `run_manifest.json` records scope,
counts, backend choices, calibration status, limitations, and input hashes.

## Repository map

```text
src/schema.py       strict data contracts and ID rules
src/ingest.py       reviews + GitHub pulls, scope metadata, PR filtering
src/needs.py        clustering, ABSA features, JTBD/Kano extraction
src/gaps.py         semantic match and deterministic verdict tree
src/confidence.py   features, cross-fitted calibration, ECE/Brier/plot
src/verify.py       ID and quote validation, optional skeptic
src/rank.py         calibrated production ranking
src/run.py          orchestration and explicit uncalibrated fallback ordering
app.py              read-only Streamlit explorer
```

Start with [architecture](docs/ARCHITECTURE.md), [evaluation protocol](docs/EVALUATION_PROTOCOL.md),
[data card](docs/DATA_CARD.md), [threat model](docs/THREAT_MODEL.md), and the
[live-defense playbook](docs/DEFENSE_PLAYBOOK.md). Before publishing, use the
[model card](docs/MODEL_CARD.md), [annotation guide](docs/ANNOTATION_GUIDE.md), and
[release checklist](docs/RELEASE_CHECKLIST.md).

## Known release blockers

Standing constraints:

- A GitHub token is needed to cache the exhaustive open+closed WordPress archive.
- Gemini/Vertex credentials are needed for second-order LLM inference and adversarial critique.
- Real double-reviewed labels are needed before the UI may claim calibrated probabilities.
- Recent user signals are needed for a present-day market claim; the bundled corpus validates the
  method on historical reviews.

Open findings from the 2026-07-31 audits (`release-evidence` returned BLOCKED,
`artifact-red-team` returned NO-GO). Evidence integrity, calibration language, UI visibility,
reproducibility and data protection all passed; these did not:

1. **`docs/SLIDES.md` describes a different run.** It reports "0 MISUNDERSTOOD" and a formatting
   need at rank 4; the shipped artifacts have two `MISUNDERSTOOD` at ranks 1–2 and no formatting
   need. It also claims "one LLM call per cluster" while the manifest records
   `llm.backend: disabled`. Highest-priority contradiction.
2. **The filters are not disclosed where a judge looks.** `praise_signals_dropped: 1407` (47% of
   signals) and `unnameable_clusters_dropped: 3` appear only in `out/needs.json` metadata — not in
   `run_manifest.json` limitations and not in `app.py`. Only 30.6% of signals are cited by any need.
3. **JTBD statements are templates, not inferences.** They come from a fixed eight-domain table in
   `src/needs.py`. On their own cited evidence: "complete time-sensitive work without waiting"
   matches 0/40 signals; "manage the correct site" matches 0/160. Defend the symptom category, not
   the invented job.
4. **`UNDER-PRIORITIZED` carries little information at present.** 770 of 774 roadmap items (99.5%)
   qualify as low priority, because only `--github-state open` was ingested, so closed and shipped
   work is invisible by construction. A token and `--github-state all` are needed to make this
   verdict discriminating.
5. **The roadmap post-dates the evidence.** Reviews end 2017-05-02; 98.6% of roadmap items were
   created afterwards. Present verdicts as 2026-snapshot coverage checks, not historical judgments.
6. **`n` overstates topical support.** Rank 2 cites 389 signals; 42 (11%) mention anything being
   lost. Quote the clean subset.
7. **An undisclosed filter** at `src/run.py:313-317` drops any need whose title begins `Reliable `.
   Inert on the current run, but it belongs in config with the other filters.
8. **Ruff is unverified** — not installed in this environment. No lint defect is claimed either way.

None of these blockers prevents the deterministic tests or synthetic demo from running.
