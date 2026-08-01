# The Silent Stakeholder

Find the three to five latent user needs that a product's public roadmap appears to ignore,
under-prioritize, or misunderstand—each with inspectable evidence IDs, checked quotes, an explicit
time scope, and a defensible ranking mechanism.

**[▶ Defence deck — 3-minute talk + Q&A](https://claude.ai/code/artifact/fe1db5d5-0a95-44d8-a621-fb5d3f0627de)**
· [Study guide (EN)](https://claude.ai/code/artifact/966f3797-ff86-4d75-a8c5-49ef2f5d3d7f)
· [Ուսումնական ուղեցույց (HY)](https://claude.ai/code/artifact/9a3e0879-4ac7-4424-a2c3-afa74f27a7e0)

Six slides timed to three minutes, with speaker notes, a live timer and the eight questions a judge
actually asks. Present from `out/report-public.html` (`--profile public`): same numbers, proof panel
intact, review text withheld so the file is safe to hand over.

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

## Final judge-facing report

`report.html` is the final public UI: one self-contained file, no build step and no
network requests. It withholds verbatim real-review text by default while retaining
the verified counts, evidence IDs, roadmap links, ranking arithmetic and provenance.

Live deployment: **https://gev44.github.io/silent-stakeholder-demo/**

```powershell
.\.venv\Scripts\python -m http.server 8080 --bind 127.0.0.1
```

Open **http://localhost:8080/report.html**. To rebuild it from another run:

```powershell
.\.venv\Scripts\python report.py --artifacts out/wordpress-open --out report.html --profile public
```

The interactive Streamlit explorer remains the internal analyst surface; do not expose
it publicly while the review-corpus redistribution licence is unresolved.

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

### Sensitivity run — sentence-transformers, superseded twice (2026-07-31, commit `33b3e1e`)

> **This is not the shipped result.** The canonical release packet is the **hashing/offline** run
> pinned in `docs/status/BLOCK-C.md`: 5 gaps · 2 `IGNORED` / 3 `UNDER-PRIORITIZED` /
> **0 `MISUNDERSTOOD`** — reproduced from `data/processed/wordpress-open` on 2026-08-01
> (`run_manifest.generated_at 2026-07-31T22:59:51Z`). The table below is the
> **sentence-transformers** *sensitivity* measurement. Quote it only to show that the backend moves
> verdicts (see the section above), never as the result.
>
> It is stale on two independent axes, and both matter when reading it:
>
> 1. **Pre-`824853e`** — taken before the junk-need filter, which is why it shows six needs where
>    the current code produces five.
> 2. **Pre-`367771d`** (`REQ-E-03`, coverage-margin fix, now in `main`) — this removed one of the
>    two `MISUNDERSTOOD` verdicts, the weak one decided by a 4.8-point margin on generic login
>    vocabulary. Block E measured the sentence-transformers path after that fix at **1
>    `MISUNDERSTOOD` / 5 `UNDER-PRIORITIZED`**; that figure is theirs and has not been
>    independently re-run here, because the sentence-transformers path needs
>    `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1` to load without a network (see below).
>
> Neither figure changes the shipped packet, which is hashing and reports **0 `MISUNDERSTOOD`**.

Two independent runs of the command above produced byte-identical `needs/gaps/top_gaps/verification`
artifacts, and `run_manifest.json` pins `pipeline_config_sha256` matching the working tree.

| | at `33b3e1e`, sentence-transformers | canonical packet, hashing |
|---|---|---|
| signals / roadmap records | 2,974 / 774 (17 pull requests dropped) | 2,974 / 774 |
| needs / distinct titles | 6 / 6 | 5 / 5 |
| top gaps | 5 — two `MISUNDERSTOOD`, three `UNDER-PRIORITIZED` | 5 — two `IGNORED`, three `UNDER-PRIORITIZED` |
| quote spans verified | 875 / 875 exact against immutable source text | — |
| praise signals filtered pre-clustering | 1,407 | 1,407 |
| clusters dropped as unnameable | 3 | 1 |
| calibration | none — `calibrated: false`, `label_count: 0` | none — `calibrated: false`, `label_count: 0` |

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

Findings from the 2026-07-31 audits (`release-evidence` returned BLOCKED, `artifact-red-team`
returned NO-GO). Evidence integrity, calibration language, UI visibility, reproducibility and data
protection all passed.

Every item below was **re-checked individually on 2026-08-01** against the then-canonical
open-scope packet (`run_manifest.generated_at 2026-07-31T22:59:51Z`; 5 gaps, 2/3/0). The pin has
since moved to the **full-history P0.2 packet** (2,974 signals x 9,206 open+closed roadmap items;
5 gaps · 2 IGNORED / 1 MISUNDERSTOOD / 2 UNDER-PRIORITIZED; hashes in `docs/status/BLOCK-C.md`). Neither gate has been re-run since the audit, so this is a set of point checks,
not a fresh PASS — treat the gates as still BLOCKED / NO-GO until they are actually re-run.

### Still open

1. **The filters are not disclosed where a judge looks.** `praise_signals_dropped: 1407` (47.3% of
   2,974 signals) and `unnameable_clusters_dropped: 1` appear only in `out/needs.json` metadata —
   not in `run_manifest.json` limitations (which lists three entries, none about filtering) and not
   in `app.py`. **795 of 2,974 signals (26.7%) are cited by any need**; the rest are dropped or
   uncited. This is the largest undisclosed number in the pipeline.
2. **`UNDER-PRIORITIZED` currently carries no information — and this got worse, not better.**
   **774 of 774 roadmap items (100%)** now qualify as low priority, and five separate reasons each
   fire on ≥90% of the corpus (`non_discriminating_reasons` in the artifact). Two compounding
   causes: only `--github-state open` was ingested, so every item is open and closed/shipped work is
   invisible by construction; and the priority parser reads an explicit priority on **1 of 774**
   items because it does not understand bracketed `[Pri] …` labels
   (`docs/contracts/REQ-main-6-bracketed-priority-labels.md`). A token plus `--github-state all`
   plus the label fix are all needed before this verdict discriminates anything.
3. **JTBD statements are templates, not inferences.** All five ship the frame "When using the
   product, users need to …" from the fixed domain table in `src/needs.py`, because the canonical
   run is offline (`llm.backend: disabled`). Defend the symptom category and the evidence, never the
   invented job.
4. **The roadmap post-dates the evidence.** Reviews end 2017-05-02; **763 of 774 (98.6%)** roadmap
   items were created afterwards. Present verdicts as 2026-snapshot coverage checks, not historical
   judgments.
5. **`n` overstates topical support.** Rank 2 ("Lossless drafting and publishing") cites **484**
   signals; **44 (9%)** mention anything being lost. Quote the clean subset, not `n`.

### Closed since the audit

- **`docs/SLIDES.md` described a different run.** Reconciled to the canonical packet in `50831e2`:
  ranks 2–3 were inverted with their verdicts, the split read "6 needs / 3 IGNORED", and §3 claimed
  "one LLM call per cluster" against a manifest recording `llm.backend: disabled`. The deck's table
  now cross-checks row-for-row against `out/top_gaps.json`. *(The audit described the
  sentence-transformers artifacts that were in `out/` at the time, which did carry two
  `MISUNDERSTOOD`. Under the hashing packet later pinned as canonical, both become `IGNORED` — the
  backend sensitivity documented above. The contradiction was real either way; only its direction
  changed.)*
- **The undisclosed `Reliable ` title filter is gone** from `src/run.py`. The junk-title problem it
  papered over is now handled at the source: `_offline_need_frame` can only build a title from a
  recognized domain keyword, and `tests/test_needs_naming.py` pins that. Replaced rather than
  deleted.
- **Ruff is verified.** `ruff 0.16.1` reports `All checks passed!` across every tracked `.py` file.
  It is not installed in the default conda environment here, so it was run from an isolated venv —
  `python -m ruff check .` will still fail for anyone who has not installed the `dev` extra.

None of these blockers prevents the deterministic tests (185 passing, offline) or the synthetic demo
from running.
