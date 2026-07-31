# Clean-room integration backlog

This backlog converts the competitor audit into collision-safe Firecode work. It deliberately does
not modify product code in this review branch. All implementation must follow the repository's
current ownership contract, be reviewed by the lead, and be merged only by the lead.

## Guardrails

1. Do not copy competitor code, prompts, raw reviews, issue dumps, model caches, styles, or assets.
2. Do not weaken stable-ID, quote-verification, run-manifest, public-scope, or fail-closed invariants.
3. Do not display a percentage unless independent labels support calibrated probability language.
4. Do not choose a threshold, merge, or exclusion after seeing which value creates a nicer result.
5. Do not publish restricted raw/processed review evidence.
6. Every item below requires a small branch, explicit owned paths, tests/evidence, and lead review.

## Ownership map for four people

This follows the current `CLAUDE.md` file boundaries and the user's one-lead/three-member merge rule.

| Person | Role | Exclusive implementation area for this backlog | Must not edit |
|---|---|---|---|
| Lead | Architect/integrator | `src/gaps.py`, `src/confidence.py`, `config/pipeline.json`, final evaluation decisions and main merge | Other members' owned files before review |
| Member 1 | Need discovery/clustering | `src/needs.py`, `src/embedding.py`, `tests/test_needs.py` | App, runner, lead thresholds/config |
| Member 2 | Verification/demo/runtime | `src/verify.py`, `src/rank.py`, `src/run.py`, `app.py`, `examples/**`, corresponding tests | Clustering and lead-owned threshold logic |
| Member 3 | Evaluation/research/docs | `eval/*.json` label data, `docs/`, `README.md`, `PLAN.md`; no Python | All `.py` files |

Cross-owner work must be split into separate commits/requests. Only the lead integrates and changes
main. No member deletes or rewrites another member's work.

## P0: required before the final demo

### P0.1 Label the existing real worklist and adjudicate the load-bearing threshold

- **Owners:** Member 3 prepares labels; Lead fits/decides threshold.
- **Why now:** Firecode's `low=0.38` is unfitted; changing it materially changes verdict counts, and
  `COVERED` is currently unreachable. This is a larger judge risk than either competitor feature.
- **Current starting point:** `eval/labeling_worklist.json` already contains 30 real need-roadmap
  pairs, and `tune_thresholds` now reports out-of-fold accuracy. Do not generate a competing set or
  open the answer-key file before labeling.
- **Work:** Two humans independently label the existing worklist using the committed instructions,
  then reconcile only after both files are frozen. Add clear covered and clear absent controls if the
  current distribution lacks them. Keep rank and headline identity hidden during adjudication.
- **Definition of done:** both independent label files and rubric provenance are preserved; agreement
  reported; threshold chosen from training labels only; out-of-fold accuracy and sensitivity curve
  published; `COVERED` fires on positive controls; no tuning on final top-five identities.
- **Lead gate:** BLOCK if agreement is poor, holdout behavior collapses, or the chosen threshold was
  selected after looking at the headline split.

### P0.2 Make configured density clustering real

- **Owner:** Member 1; Lead changes config only after results.
- **Competitor lesson:** Arsen's MiniLM -> UMAP -> HDBSCAN path is the strongest method advantage.
- **Work:** Implement an independent backend using Firecode's existing embedder interface. Seed UMAP,
  preserve HDBSCAN noise, record membership/outlier measures, and measure cohesion in original
  embedding space. Retain the deterministic offline fallback.
- **Definition of done:** tests cover seed determinism, noise, tiny corpora, missing optional
  dependencies, and stable evidence union; WordPress and PPSSPP comparison reports cluster count,
  noise share, size distribution, cohesion, top-five overlap, and runtime across at least three
  seeds/settings; configuration names the backend actually executed.
- **Lead gate:** Do not make HDBSCAN default unless evidence quality/stability improves without
  hiding large noise populations or losing reproducibility.

### P0.3 Put verified proof on the first screen

- **Owner:** Member 2.
- **Competitor lesson:** Lilit's information hierarchy and Arsen's visible arithmetic make a strong
  first impression.
- **Work:** Load `verification.json`; show only verification-valid quote spans; remove fallback to
  full source text; render all external/model text safely; add source/date/commit scope; keep a stable
  full-list rank under filters; expose verdict reason, why-latent explanation, nearest roadmap link and
  lifecycle, score components, counterevidence, and weakest assumption.
- **Definition of done:** injected HTML is rendered as text; missing/invalid verification hides or
  blocks evidence; no full source fallback; filters do not renumber; demo/real and
  uncalibrated/not-a-probability labels remain visible; keyboard/mobile checks pass; browser QA and
  screenshot evidence are attached.
- **Lead gate:** BLOCK if any unverified span can appear, any external content reaches unsafe HTML,
  or a model-written narrative is labeled evidence.

### P0.4 Turn the reproduced real run into a lawful, adjudicated judge packet

- **Owners:** Member 3 prepares derived materials; Lead approves; Member 2 runs the artifact gate.
- **Current starting point:** the 2,974-signal/774-roadmap-item run has now been independently
  reproduced on a second machine, and safe derived figures replaced placeholders in the defense
  documents. The restricted evidence itself remains intentionally uncommitted.
- **Work:** Re-run/freeze the current real pipeline with an explicit as-of time and exact
  input/config/code hashes, then hand-check the top five plus strongest below-cut omission. Publish
  only license-safe derived counts/metrics and the reproducible ingest recipe; transfer restricted
  evidence privately for the live demo.
- **Definition of done:** three-to-five verified real gaps; exact source links available in the
  private live artifact; two-person Precision@5 adjudication plus agreement; one known limitation and
  counterexample per gap; synthetic MISUNDERSTOOD is never implied to be a real WordPress result;
  release-evidence and red-team gates pass.
- **Lead gate:** BLOCK if the final presentation relies only on the synthetic fixture or leaks raw
  restricted text.

### P0.5 Deploy the exact reviewed demo commit

- **Owner:** Member 2 with Lead approval.
- **Work:** Choose hosting that supports Streamlit/server behavior, publish only sanitized fixture or
  authorized derived evidence, and display the exact commit/artifact hash in the footer. Add a smoke
  check for the public URL and expected commit.
- **Definition of done:** fresh browser session loads; no secret/raw path is served; commit identity
  matches the reviewed release; failure state is visible; an offline backup remains available.
- **Lead gate:** A green build without a reachable matching deployment is not a release. Lilit's
  historical Pages success/current 404 is the failure pattern to avoid.

## P1: high-value strengthening

### P1.1 Validated stage resume and timing

- **Owner:** Member 2.
- Add `--from`/`--to`, per-stage elapsed time, cache-hit/miss, and status strip.
- Resume only when input, order, config, model revision, prompt/contract, schema, and code hashes match.
- Invalid stage names and missing prerequisites fail loudly. No system/model failure becomes a product
  verdict.

### P1.2 Roadmap lifecycle truth

- **Owners:** Lead for verdict policy; Member 2 for ingest/run presentation requests only within its
  owned files.
- Represent open, closed-fixed, closed-not-planned, duplicate, linked PR, merged/released, milestone,
  project, and unknown separately.
- Public issue state is evidence, not private organizational intent. Require release evidence before
  saying a need was shipped.

### P1.3 Semantic challenge mode over the full inventory

- **Owner:** Member 2.
- Replace token-overlap-only search with the same versioned embedding/retrieval contract used by the
  pipeline. Show the proposed need's full-list rank, nearest generated need, roadmap evidence, score
  inputs, and measured recall miss. Never improvise evidence for a judge suggestion.

### P1.4 Transparent score and rank defense

- **Owners:** Lead computes fields; Member 2 renders; Member 3 writes defense wording.
- Show feature values, weights, constant/discriminating status, evidence-score range, priority proxy,
  multiplication, and counterevidence. Keep “uncalibrated evidence score, not probability” beside the
  number. Do not renormalize constant features to make the range look stronger.

### P1.5 Cross-product robustness appendix

- **Owners:** Member 1 runs clustering analysis; Member 3 documents.
- Run PPSSPP through Firecode unchanged using a lawful ingest. Do not use Arsen's committed artifact
  as ground truth. Report scale, runtime, noise, top-k stability, and failure cases. This turns a
  competitor's memorable scale story into an independent robustness result.

### P1.6 Diverse need-framing samples

- **Owner:** Member 1.
- Select cluster medoid plus severe, recent, highly supported, and semantically diverse examples.
  Reject longest-review-only sampling. Record which IDs reached the model and verify all returned IDs.

### P1.7 Release provenance and software licensing

- **Owner:** Member 3 proposes; Lead decides.
- Add an explicit software license, dependency lock/SBOM, source revisions, retrieval times, data-use
  decisions, model/prompt revisions, and release manifest. Do not confuse software licensing with
  permission to redistribute the review corpus.

## P2: useful after the evidence spine is green

### P2.1 Human-approved issue draft export

Generate a draft with need, verified evidence references, acceptance criteria, risk, and provenance.
Never auto-file or mutate an external repository without explicit human approval. Deduplicate by
stable semantic/evidence identity, not exact title.

### P2.2 Multi-source and developer-reply signals

Add lawful sources only when provenance and terms are documented. Developer replies can indicate
acknowledgment or attempted satisfaction; they do not prove shipment. A second genuinely independent
signal source can make Firecode's diversity feature informative.

### P2.3 Operator override ledger

If manual merge/split/verdict edits are unavoidable, store typed before/after IDs, author, time,
reason, evidence, and scope. Reapply only when source hashes match. Never hide dataset-specific edits
inside constants as Arsen does.

### P2.4 Failure diagnostics and observability

Expose stage state, safe error summaries, retryability, artifact identity, and cache validity without
serializing source reviews into API errors. A run cannot be `completed` when a required verification
stage failed.

## Explicit non-goals

- Do not replace deterministic ranking with an “AI judge.”
- Do not add a model-written confidence explanation unless the numeric score is computed separately.
- Do not create a wider-looking score by dropping constant features after inspecting results.
- Do not tune `low`, HDBSCAN parameters, or merge thresholds on the displayed top five.
- Do not treat a build, old workflow run, or old Pages deployment as proof the current SHA is live.
- Do not commit real raw/processed review evidence while redistribution rights are unresolved.

## Recommended execution order

1. Freeze the current baseline and the existing unlabeled 30-pair worklist.
2. Run P0.1 two-human adjudication and P0.2 clustering in parallel.
3. Build P0.3 UI against the existing artifact contract while those experiments run.
4. Lead chooses thresholds/backend only from preregistered evidence.
5. Regenerate and hand-check P0.4 real packet.
6. Deploy the exact reviewed commit and run browser/release/red-team gates.
7. Only then add P1 ergonomics and P2 extensions.

That sequence wins on the two things judges can test immediately: **can every claim be proven, and
does the live product make that proof easy to see?**
