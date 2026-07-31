# GPT competitor review: decision brief

This folder is an independent, clean-room audit of the two competitor repositories requested on
2026-07-31. It supplements the earlier files in `review/`; it does not replace or silently edit
them.

## Frozen audit record

| Project | Snapshot audited | What was inspected | Current delivery state at audit time |
|---|---|---|---|
| Firecode (`GEV44/silent-stakeholder`) | [`0621db2`](https://github.com/GEV44/silent-stakeholder/commit/0621db2556eb02fdba92557b480b8347106768d0) | Current source, tests, synthetic demo, independently repeated real run, label worklist, existing competitor review | Local Streamlit product; synthetic judge fixture is committed, real corpus outputs are intentionally not committed |
| Arsen (`arsengspeyan/Silent-Stakeholder`) | [`33b5991`](https://github.com/arsengspeyan/Silent-Stakeholder/commit/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e) | All 16 tracked files, all 10 commits, committed artifact, repository metadata, CLI/static checks | Complete-looking local pipeline and static viewer; no verified deployment |
| Lilit (`lilitkarapetyanofficial/silent-stakeholder-hackathon`) | [`2d02964`](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/commit/2d02964a744b35cf2547ca178fd63a5b2ebd0a04) | Full current tree, all four commits, data/caches, successful production build, API behavior, historical Actions/Pages state | Next.js production build passes; current GitHub Pages URL returned 404 and no workflow exists for the audited commit |

Final comparison was frozen at **2026-07-31 19:01 Asia/Yerevan**. Both competitor branch tips and
Firecode `main` were rechecked immediately before verification.

## Bottom line

Firecode has the strongest technical spine: stable evidence IDs, quote verification, fail-closed
filtering, content/config hashes, explicit scope limits, deterministic tests, and the discipline to
call an unlabeled score *uncalibrated*. Neither competitor matches that evidence integrity.

The competitors are still useful because they reveal two areas where Firecode can become much
stronger:

1. **Arsen has the best clustering and operator workflow.** Its real
   MiniLM -> UMAP -> HDBSCAN path preserves noise, measures original-space cohesion, and its staged
   runner is easy to resume and explain.
2. **Lilit has the best first-screen presentation.** Source cards, verdict filters, expandable
   evidence, issue links, and separate “why this verdict / why this rank / why this is latent”
   panels are excellent demo patterns.

The winning combination is therefore:

> **Firecode's verified evidence and reproducibility + Arsen's density clustering and stage UX +
> Lilit's information architecture.**

This means adapting product patterns, not copying their code. Neither competitor repository
contains a software license.

## Corrections to the earlier first-pass review

The existing `review/` documents were useful early reconnaissance, but several statements are now
stale or too strong:

| Earlier impression | Evidence-backed correction |
|---|---|
| “Our confidence is calibrated.” | Firecode *supports* cross-fitted calibration when enough independent labels exist, but the shipping WordPress run has no adjudicated labels. Its current output is an **uncalibrated evidence score, not a probability**. |
| “82 tests.” | The baseline advanced during review. The fresh full-suite result at `0621db2` is **92 passing tests**. |
| Lilit's ID lookup makes fabricated quotes impossible. | The normal path re-fetches source records, but a fallback recreates rejected gaps from model quotes and invents ratings, thumb counts, dates, and issue metadata. The guarantee is therefore broken ([fallback](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/evidence-verifier.ts#L64-L96)). |
| Lilit's stage catches provide graceful degradation. | Detector failure correctly fails the run, but verifier failure can still produce a `completed` state with no gaps. That is incomplete-state masking, not safe degradation ([orchestrator](https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon/blob/2d02964a744b35cf2547ca178fd63a5b2ebd0a04/lib/agents/orchestrator.ts#L36-L69)). |
| Lilit had three commits and an attempted deployment. | It advanced to four commits during this audit. The newest SHA has no workflow run; the expected Pages URL returned 404. |
| Arsen's stable ordering creates stable evidence IDs. | Its IDs are positional after sorting. Inserting an earlier record renumbers later evidence, and raw source snapshots are absent ([ingest](https://github.com/arsengspeyan/Silent-Stakeholder/blob/33b5991b1c9d1d9ac77e07549e4bc08f4c67c07e/src/ingest.py#L41-L68)). |

## Adopt, adapt, reject

| Decision | Technique | Why |
|---|---|---|
| **Adopt independently** | Seeded UMAP -> HDBSCAN with explicit noise and original-space cohesion | It is the clearest technical advantage over Firecode's current large-corpus MiniBatchKMeans fallback. |
| **Adopt independently** | Expandable proof cards with source scope, exact evidence, issue links, verdict reason, rank arithmetic, and counterevidence | It makes Firecode's stronger method understandable in seconds. |
| **Adapt** | `--from`/`--to`, cache-hit status, and per-stage timing | Add full input/config/model/schema hash validation so stale artifacts cannot be resumed. |
| **Adapt** | “Defense explanation” | Generate only from verified structured fields and show the weakest assumption; never treat prose as evidence. |
| **Adapt** | Roadmap state diagnostics | Distinguish open, closed-fixed, closed-not-planned, linked PR, released, milestone/project membership, and unknown. |
| **Reject** | Model-written confidence or rank | Both must remain computed and independently evaluable. |
| **Reject** | Verdict-derived confidence | It makes the score restate its own conclusion. |
| **Reject** | Fabricated evidence fallback | Missing evidence must yield `REVIEW_REQUIRED`/rejection, never a presentable gap. |
| **Reject** | Cluster-ID or prompt-prefix caches | Cache identity must cover the full content and execution contract. |
| **Reject** | Hard-coded cluster merges/exclusions | They make a one-run result look like a reusable method. |
| **Reject** | Literal code, prompts, UI assets, raw reviews, issues, or caches from either repo | Both repositories are public but unlicensed; Lilit also commits data without a redistribution statement. |

## Firecode's current winning advantages

- Unknown IDs, bad quotes, and unsupported evidence are rejected against canonical records.
- The optional critic can downgrade a result but cannot manufacture or upgrade evidence.
- A run manifest records scope, hashes, backends, counts, and limitations.
- The real WordPress run is explicitly separated from the engineered synthetic demo.
- The current score discloses its feature dynamic range and says when features are constant.
- Threshold tuning now reports out-of-fold accuracy, and a real 30-pair labeling worklist exists.
- A second machine independently reproduced the 2,974-signal/774-roadmap-item real run and derived
  figures without committing restricted evidence.
- The repository has an offline test suite, unlike both competitors.
- Restricted raw review text is not committed.

## Firecode's current blockers

These are more important than adding another model or another dashboard animation:

1. **The `low=0.38` verdict threshold is still unfitted and load-bearing.** Firecode now has an
   out-of-fold threshold tuner and a real 30-pair worklist, but the worklist has not yet been labeled
   independently by two humans. That adjudication is the next step, not another synthetic fixture.
2. **No `COVERED` result is reachable on the current real corpus under the shipping thresholds.**
   Maximum observed similarity is below both the high gate and midpoint fallback. Unit tests prove
   the branch can fire, but real positive controls and labels must show it recognizes served needs.
3. **Configuration and implementation disagree on clustering.** Configuration declares HDBSCAN,
   while large corpora execute MiniBatchKMeans ([implementation](https://github.com/GEV44/silent-stakeholder/blob/0621db2556eb02fdba92557b480b8347106768d0/src/needs.py#L470-L507)).
4. **The evidence UI is not verification-gated.** It does not load `verification.json`, falls back
   to full source text when a verified span is missing, and interpolates external content through
   `unsafe_allow_html` ([evidence view](https://github.com/GEV44/silent-stakeholder/blob/0621db2556eb02fdba92557b480b8347106768d0/app.py#L224-L259)).
5. **The judge-ready committed artifact is still synthetic.** The real run is now independently
   reproduced and its safe derived figures are documented, but restricted real evidence remains
   non-committed. The live packet must connect those figures to privately available verified spans
   and the exact manifest without leaking the corpus.
6. **Confidence is honest but weakly discriminating.** On the current real run, constant features
   carry most live weight and the evidence-score range is narrow. This should be shown, then improved
   with additional signal sources and labels rather than cosmetically rescaled.

## Files in this package

- [`arsengspeyan-deep-audit.md`](arsengspeyan-deep-audit.md): complete method, artifact, security,
  reproducibility, and clean-room analysis.
- [`lilitkarapetyanofficial-deep-audit.md`](lilitkarapetyanofficial-deep-audit.md): current-commit
  pipeline, data, UI, deployment, and correctness analysis.
- [`integration-backlog.md`](integration-backlog.md): collision-safe P0/P1/P2 work, ownership,
  acceptance tests, dependencies, and explicit non-goals.

## Method and limitations

This review used immutable Git SHAs, complete tracked trees and histories, repository metadata,
static code inspection, targeted local execution, artifact invariants, build/type checks, and a live
deployment check. Credentialed end-to-end competitor model runs were not executed. Their numeric
dataset/runtime claims are marked as repository claims unless independently derivable from committed
files. No competitor code, prompt, data, cache, or visual asset was copied into Firecode.
