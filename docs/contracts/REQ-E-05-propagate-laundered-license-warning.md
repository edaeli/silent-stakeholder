# REQ-E-05 — propagate the laundered-license warning into two files block-e cannot write

**Raised by:** Block E · **To:** lead · **Severity:** medium
**Substance already documented:** `docs/DATA_LICENSE_SURVEY.md`. This is a routing
request, not a new finding.

## The finding, in one paragraph

`Sharathhebbar24/app_reviews_modded` on Hugging Face is tagged `license: mit` and
contains **exactly 288,065 rows** — identical to `sealuzh/app_reviews` (whose
license is literally `unknown`, with no LICENSE file upstream), plus one added
column. Both counts came from the same `datasets-server/size` endpoint. It is a
re-upload, and an uploader cannot grant MIT on data they do not own. Anyone who
finds it and commits our corpus on that basis would publish unlicensed review text
**while believing the boundary had been cleared** — worse than being knowingly
blocked, because the error is invisible.

Block E has put the warning in the three places it owns: `README.md` (directly
under the dataset links, where someone actually goes looking), `docs/DATA_CARD.md`
(the canonical data documentation), and `docs/DATA_LICENSE_SURVEY.md` (the full
survey, including why every other permissively-tagged alternative fails).

## The two places that still need it, and why they matter more than the docs

### 1. `data/CLAUDE.md` — the licensing boundary contract

This is the file that states *"Nothing under `data/` may ever be committed or
published"* and the one an agent loads before touching `data/`. It currently
explains **that** the license is unresolved but not **that a plausible-looking
escape hatch exists and is fake**. A reader who accepts the boundary can still be
talked out of it by an MIT tag. Suggested addition — the rule, not the essay:

> A permissively-tagged mirror is not clearance. `Sharathhebbar24/app_reviews_modded`
> is tagged `license: mit` with exactly 288,065 rows — a re-upload of the
> unknown-license original. **If a permissively-tagged dataset's row count matches
> a known unlicensed upstream, it is that upstream.** See
> `docs/DATA_LICENSE_SURVEY.md`.

### 2. `.claude/agents/ingest-engineer.md` — the higher-severity one

This is the agent briefed to *acquire the corpus*, and it has `WebFetch`. Told
"get the review data" or "find a licensed source," it can reach the MIT mirror,
read the tag as authoritative, and hand back data it believes is clear — with no
human ever seeing the row-count coincidence. **A human reads a warning in
`README.md`; an autonomous ingest run does not.** The rule belongs in that agent's
brief, phrased as a hard constraint rather than background:

> Acquire the corpus **only** from `sealuzh/app_reviews` or the upstream
> `sealuzh/user_quality` CSV. Do not substitute another dataset on the basis of a
> permissive license tag — a laundered MIT mirror of this exact corpus exists
> (`Sharathhebbar24/app_reviews_modded`, 288,065 rows). Re-uploads cannot grant a
> license the uploader does not hold.

## Optional, and probably worth it

A one-line mechanical guard is possible: the ingest path already knows the
expected row count (288,065). Refusing — or loudly warning — when a source's
identity does not match the two sanctioned URLs would make the rule enforceable
rather than advisory. That touches `src/ingest.py` (block-a) and is a judgement
call about whether the complexity is worth it this close to a demo; block-e is
raising it, not asking for it.

## Why block-e is asking rather than doing

`data/` and `.claude/` are outside block-e's lane (`docs/`, `eval/*.json`,
`README.md`, `PLAN.md`, no `.py`). Both files are ones the lead maintains.
