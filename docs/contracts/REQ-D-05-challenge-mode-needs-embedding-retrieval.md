# REQ-D-05 — challenge mode is lexical, and the two-source evidence rule is unmet

**Filed by:** block-d
**Date:** 2026-07-31
**Source:** `review/gpt_rewews/integration-backlog.md` P1.3, `review/animika.md`
**Owners:** block-d (retrieval, once a shared contract exists), lead (`src/confidence.py`),
block-a (`src/ingest.py`)

## 1. Challenge mode still matches on words, not meaning

Backlog P1.3 asks for *"the same versioned embedding/retrieval contract used by
the pipeline."* The tab now searches the **full inventory** rather than the
top-k, reports term coverage, cited-signal count, nearest roadmap item, score,
and why a below-cut need was cut — but the match itself is still lexical term
overlap.

That means the "here's a gap you missed" flow **cannot connect a judge's
paraphrase to a generated need**. If a judge says *"users can't work on a plane"*
and the need is worded *"offline drafting reliability"*, the tab reports a recall
miss that is really a vocabulary miss. It is the exact failure
`review/TECHNIQUES.md` criticises in a competitor: *"Jaccard over keywords cannot
connect 'lost my progress' to 'saves disappeared'."*

**Not fixed here deliberately.** Importing the pipeline embedder into `app.py`
loads `sentence-transformers` and the `bge-small-en-v1.5` weights into the
Streamlit process, which risks the live demo for a feature used once. The right
fix is a small shared retrieval helper that both `src/run.py` and `app.py` can
call against a **precomputed, artifact-stored need embedding matrix**, so the UI
does no model loading. That crosses `src/` ownership, hence this request.

Interim honesty: the tab labels its own measure "term coverage" and never claims
semantic matching.

## 2. Source diversity is structurally zero, and one competitor's rule would have caught it

`review/animika.md` documents a rival spec rule we do not have:

> Hard rule: no gap ships with fewer than 2 evidence entries from at least
> 2 distinct `source_types`.

Every one of our 2,974 signals is `source: app_review`. Confirmed against the
shipped artifact — `feature_diagnostics.constant_features` reports `div: 0.0`
for every gap, alongside `agree: 0.75`, `selfc: 0.5`, `vol: 1.0`, with
**`weight_on_constant_features: 0.6522`**.

**65% of the confidence weight sits on features that cannot discriminate on this
run.** The pipeline measures and reports this honestly, and `app.py` now renders
it in the Confidence tab rather than leaving a judge to find it.

Two separate follow-ups:

- **Lead (`src/confidence.py`)** — decide whether a feature that is structurally
  constant for a single-source corpus should carry weight at all, and record the
  decision. Do **not** renormalize the constants away after seeing that it widens
  the score range; the backlog lists that as an explicit non-goal. Reporting it is
  already the defensible position, so this may correctly end as "no change".
- **Block-a (`src/ingest.py`)** — a genuinely independent second source is the
  only thing that makes `div` informative. The brief lists support-ticket
  datasets. Backlog P2.2 warns these must be lawful and provenance-documented,
  and the ticket corpora are unrelated to WordPress, so this is a
  multi-source-fusion demonstration, not real product signal, and must be
  labelled as such.

## 3. Worth considering: `rejected_alternative_explanations`

Also from `review/animika.md` — a required per-gap field naming what else could
explain the evidence and why that was rejected.

We have `counterevidence` (signals that dissent) and `weakest_assumption` (what
would change the conclusion). Neither refutes a **rival hypothesis** for the same
evidence, which is the question a judge asks when they cannot fault the trace
itself. Closest existing surface is the critique pass. Lead's call whether the
gap object should carry it; block-d can render it the day it exists.
