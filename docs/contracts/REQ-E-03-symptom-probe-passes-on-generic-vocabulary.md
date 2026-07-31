# REQ-E-03 — the symptom probe clears 50% on generic vocabulary: independently replicated, 3 of 5 MISUNDERSTOOD verdicts rejected

**Raised by:** Block E · **To:** lead (`src/gaps.py`, `config/pipeline.json`)
**Severity: high** — this is the one defect that has now failed review twice, in
two different runs, found by two reviewers who could not see each other's work.

## Why this contract exists

Block D pre-reviewed the `--llm` run's MISUNDERSTOOD verdicts
(`docs/MISUNDERSTOOD_REVIEW.md`, `REQ-D-03`). Block E independently
pre-reviewed the `sentence-transformers` offline run's
(`eval/wordpress_misunderstood_review.json`). Neither of us saw the other's
review before writing it. **We rejected verdicts for the same reason.** Nobody
has put the runs side by side, so the pattern is currently invisible in the
repo — that is what this file fixes.

## Every MISUNDERSTOOD verdict the real WordPress corpus has produced

Same corpus throughout: 2,974 signals / 774 open roadmap items, pool 10.

| run | needs | IGN | U-P | MIS | reviewed |
|---|---|---|---|---|---|
| offline, `hashing` | 6 | 3 | 3 | **0** | n/a |
| offline, `sentence-transformers` (block-e) | 6 | 0 | 4 | **2** | 1 agree, 1 reject |
| `--llm`, `gemini-3.5-flash-lite`, `SC_SAMPLES=1` (block-d) | 26 | 20 | 3 | **3** | 1 weak-agree, 2 reject |

**Five MISUNDERSTOOD verdicts produced across three configurations. Independent
review accepted two — one strongly, one weakly — and rejected three.**

## The replicated root cause

Three of the five rejections/caveats trace to one mechanism: **the symptom probe
crosses the 50% majority on vocabulary that is generic to complaints, not
specific to the subject.**

| gap | reviewer | matched symptom terms | verdict on review |
|---|---|---|---|
| `G4be04c00c022` | block-d | `cannot`, `find`, `option`, `button` | reject — unrelated subjects |
| `G3775ca1ab59e` | block-e | `sign`, `connect` | reject — generic login words; item is a .com social-login feature, need is self-hosted access |
| `G21f9ee01d91b` | block-d | carried by `cannot`, `fail` | agree, but only weakly, with the caveat stated |

Block D's independent conclusion: *"generic UI-complaint words that appear in a
large share of bug reports … carry a symptom probe past the 50% majority without
the two texts sharing any subject matter."* Block E's, written separately: *"the
overlap that triggered the verdict is generic login vocabulary, not genuine
topical engagement."* Same defect, two runs, two reviewers.

The IDF weighting is computed over the roadmap corpus, where these words are
weak — but demonstrably **not weak enough** to keep them out of a majority.

## Second, independent failure mode (block-d's, already filed as REQ-D-03)

`G4208b45c1d4e` was created by the LLM adjudicator **after the deterministic gate
explicitly declined it** (`"misunderstood": false`, symptom coverage 18%). The
"adjudicator never overrides a framing-backed MISUNDERSTOOD" guarantee is
one-directional. Block E has nothing to add beyond confirming this matters for
the deck: §3 currently describes MISUNDERSTOOD as lexical and deterministic, and
in the `--llm` run one of three was neither.

## Requested fix — two candidates, both cheap, neither fitted to these cases

1. **Require at least one matched symptom term to be domain-bearing.** A probe
   satisfied entirely by `cannot / find / option / button / sign / fail` should
   not reach a majority. This is derivable from `_OFFLINE_DOMAINS` membership or
   from a document-frequency ceiling computed over the *signal* corpus rather
   than the roadmap corpus — the reviews are where complaint boilerplate lives,
   so DF there is the right place to measure genericness.
2. **Require a minimum margin between `symptom_coverage` and
   `job_coverage`.** Block E's rejected gap sat at 51.7% vs. 46.9% — a 4.8-point
   spread with both sides straddling the cutoff, i.e. a verdict decided inside
   the noise of a lexical measure. The two accepted gaps sat at 39-point and
   31-point margins. A margin floor separates them without being tuned to any
   individual case.

Both are stated as *derived* rules rather than thresholds picked to make these
five cases come out right — which matters, because "did you tune it until it
looked good" is exactly the question §5 of the deck exists to answer.

## What is still defensible today, and is worth saying plainly

The two accepted verdicts do not depend on the weak measurement:

- **`Ge8ce84f342e3`** (block-e, strong): need *"Lossless drafting and
  publishing"* vs. roadmap item *"Perceived content loss when users mistakenly
  overwrite published posts with drafts."* The roadmap's **own title** contains
  "perceived" and "mistakenly" — it diagnoses real data loss as user
  misperception, where the need is a reliability guarantee. The argument is
  carried by the roadmap's own words, not by the coverage arithmetic (which is
  53.6% vs. 14.3%, and whose matched terms `save`/`chang` are themselves only
  moderately domain-bearing — stated so nobody has to discover it).
- **`G21f9ee01d91b`** (block-d, weak): genuinely shared media-upload subject,
  job terms `desktop`/`accurate`/`delay` absent everywhere; caveat as above.

**And the honest headline is stronger than a clean one would be:** we generated
five candidate MISUNDERSTOOD verdicts across three configurations, reviewed all
five before any reached a slide, rejected three, identified the single shared
cause, and can name the two fixes. Two reviewers found the same defect
independently. That is the evidence trace and the review protocol both working
as designed — which is a better answer to *"how do we know your verdicts are
real?"* than three unexamined verdicts would have been.
