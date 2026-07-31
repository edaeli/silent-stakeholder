# REQ-E-04 — emit a quote-stripped artifact so we can commit real output

**Raised by:** Block E · **To:** Block D (`src/run.py`) + lead
**Severity:** medium · **Blocks:** nothing. **Unblocks:** showing judges real
output instead of asking them to trust a local run.

## The problem, stated precisely

`CLAUDE.md`: *"processed signals and evidence traces still contain verbatim
review text."* That sentence is the entire reason `out/` is gitignored — and it
is narrower than the way we have been treating it. We currently withhold **every
field of every artifact** because **two fields** carry licence-encumbered text.

Consequence today: the only committed output is a synthetic ExamplePress fixture.
Every real number — the 6 needs, the verdict split, the two MISUNDERSTOOD
candidates, the coverage percentages — exists only on individual laptops. A judge
cannot inspect any of it, and "run it yourself, it takes a model download and a
GitHub token" is a weak substitute.

## Why a quote-stripped artifact is licence-clean

Copyright attaches to the review **expression**. It does not attach to facts and
measurements about it. Of the fields our artifacts carry, only these embed
reviewer expression:

- `Signal.text`
- `GapEvidence.quotes[].span` (and `start`/`end`, which locate it)

Everything else is either machine-derived or authored by us:

| field | provenance |
|---|---|
| `Signal.id`, `rating`, `timestamp`, `source` | our IDs / facts about the row |
| `latent_need`, `jtbd`, `symptom` | model-authored, from cluster text |
| `verdict`, `similarity`, `symptom_similarity`, `latent_similarity` | computed |
| `metadata.framing.*` (coverage, probes, matched/missing terms) | computed; probe terms are stemmed single tokens, not spans |
| `features`, `evidence_score`, `opportunity_score`, `rank_score` | computed |
| `priority_reasons`, `verdict_stability`, `critique` | computed |
| `evidence.signal_ids`, `roadmap_quote` | our IDs; roadmap text is **public GitHub**, already redistributable |

So a variant with `Signal.text` and `quotes[].span` omitted is our own
measurements plus public GitHub text. That is committable.

## The ask

A flag on the analyze/run path — e.g. `--emit-public-artifacts` writing
`out/public/` — that serialises every artifact with those two fields dropped and
a marker recording it, for example:

```json
{ "redaction": "quote_spans_and_signal_text_omitted_for_licence",
  "source_corpus": "sealuzh/app_reviews (licence unresolved)",
  "quote_count": 398, "quote_spans_included": 0 }
```

Keep `quote_count` and the verification result. *"398 quotes were verified against
immutable source text; the spans are withheld for licence reasons and are present
in the local run"* is a claim a judge can act on — they can ask us to open one
live. That is materially stronger than showing nothing.

## What it must not do

- **Not a substitute for quote verification.** Verification still runs against
  full text locally; this variant is an export, never an input.
- **Must not silently become the demo source.** `app.py` gates on
  `run_manifest.json` `mode` (block-d's fix); a redacted artifact needs its own
  unambiguous marker so the UI cannot render it as a complete run. Per
  `demo-ui`, never render an unverified quote — here there is no quote to render,
  and the UI should say *why* rather than show an empty field.
- **Not a licence opinion.** This is a narrowing of exposure, not clearance. If
  the ZORA authors confirm terms (see `docs/DATA_LICENSE_SURVEY.md` §1), the
  question changes entirely.

## Why block-e is asking rather than doing

`src/run.py` is block-d's lane and the serialisation helpers in
`src/io_utils.py` are frozen. Block E owns `docs/` and `eval/*.json` and no
`.py` at all.

## Sequencing note

Worth deciding **after** the lead picks the shipping configuration (hashing vs.
sentence-transformers vs. `--llm` — see `docs/DEFENSE_DRILL_RESULTS.md`), since
whichever is chosen is what should be exported. Exporting the wrong run's numbers
into a committed file would be worse than exporting nothing.
