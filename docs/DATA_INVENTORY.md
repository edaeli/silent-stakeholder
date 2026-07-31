# `data/` inventory — what is cached locally, under what licence, and what it may be used for

**As of 2026-07-31.** Nothing listed here is committed — `data/` is gitignored in
full, deliberately (`data/CLAUDE.md`). This file is the committed *record* of what
a working clone should contain, so a teammate can tell what is missing and what
each item is allowed to be used for.

Everything below is regenerable: the recipe is in `README.md`, and
`fetch_wp_reviews.py` automates the primary corpus.

| path | source | licence | may be used for |
|---|---|---|---|
| `data/raw/reviews_upstream.csv` (41 MB, present) | upstream `sealuzh/user_quality/csv_files/reviews.csv` — 288,065 rows, 3,200 for `org.wordpress.android` | **unresolved** — `unknown` on HF, no upstream LICENSE | local analysis only. Never commit, never publish verbatim text. Added 2026-08-01 for the evidence-trace audit (`docs/EVIDENCE_TRACE_AUDIT.md`), which needs the original text to verify ingest fidelity |
| `data/processed/wordpress-open/` | derived: 3,200 rows → **2,974 signals** + **774** open roadmap items | inherits unresolved | the primary product analysis |
| `data/processed/ppsspp-open/` | derived: 9,771 rows → **8,316 signals** + **1,320** roadmap items | inherits unresolved | scale appendix — **currently withheld**, see `REQ-E-01` |
| `data/raw/licensed/trustpilot_reviews_mit.parquet` | `Kerassy/trustpilot-reviews-123k` | **MIT** ✅ | see below — publishable findings |
| `data/llm_cache/` | Gemini responses, keyed by `sha256(model, contents, config)` | n/a | created at runtime; safe to delete, costs money to refill |

## The MIT corpus: what it is genuinely for, and what it is not for

**Added 2026-07-31.** 123,181 reviews, 1,680 companies, 22 categories,
`category / company / description / title / review / stars`. MIT-licensed and
verified as such via the HF API, not the card prose.

**It cannot support this project's core join.** There is no `package_name` and no
app; the reviewed entities are retail and service businesses with no public GitHub
roadmap. It does not replace, supplement, or unblock the WordPress corpus, and
that is not why it is here.

**Do not wire it in as a second signal source.** The `source_diversity` feature
(`div`) is `0.0` on every gap in every run, and mixing this corpus in would make
that number non-zero without making it *mean* anything — retail shoppers are not
WordPress users, so diversity computed across them corroborates nothing. That is
feature theater, and it is the same move `REQ-main-4` retracted and `REQ-C-02`
warned against. `div = 0.0` plus one sentence of explanation is the stronger
answer.

**What it is actually for: a licence-clean diagnostic corpus.** Findings from it
may be published, quoted on a slide, and shown to a judge — which is not true of
anything derived from the WordPress or PPSSPP corpora. It has already earned its
place once: it produced the decisive evidence for `REQ-E-01`, where 600 retail
complaints yielded **4 of 4 needs titled in WordPress product vocabulary**
("Dependable account and self-hosted access" over a cluster whose own aspects were
`customer, service, delivery, order`). That is the clearest demonstration we have
that the offline namer carries a product prior, and it is the only version of the
finding we are free to quote.

Use it the same way for any future question of the form *"is this behaviour a
property of our method or of our corpus?"* — it is the control group.

## ⚠️ What is deliberately **not** here

`Sharathhebbar24/app_reviews_modded` — tagged `license: mit`, **exactly 288,065
rows**: a re-upload of the unresolved-licence corpus with a permissive tag bolted
on. An uploader cannot grant MIT on data they do not own. Adding it would let us
publish unlicensed review text while believing we were clear. See
`docs/DATA_LICENSE_SURVEY.md` and the callout in `README.md`.

Also considered and rejected: `Tobi-Bueck/customer-support-tickets`
(`cc-by-nc-4.0` — usable locally, but unrelated tickets, same feature-theater
problem as above), `UniqueData/messengers-reviews-google-play` (`nc-nd` — ND
forbids derivatives, and our pipeline is a derivative), and several
permissively-tagged app-review datasets that are empty, single-column, or cover
only closed-source apps with no roadmap to diff.

**Rule of thumb, worth keeping:** if a permissively-tagged dataset's row count
matches a known unlicensed upstream, it *is* that upstream.

## Rebuilding a clone

```powershell
.\.venv\Scripts\python fetch_wp_reviews.py          # primary corpus; --app ppsspp also
# then the ingest + analyze recipe in README.md
```

The MIT corpus, if wanted:

```powershell
curl -sL -o data/raw/licensed/trustpilot_reviews_mit.parquet `
  "https://huggingface.co/api/datasets/Kerassy/trustpilot-reviews-123k/parquet/default/train/0.parquet"
```

Licence and provenance detail for every dataset considered:
[`DATA_LICENSE_SURVEY.md`](DATA_LICENSE_SURVEY.md). Redistribution boundary:
`data/CLAUDE.md`.
