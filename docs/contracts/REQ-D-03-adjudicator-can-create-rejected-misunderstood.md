# REQ-D-03 — the LLM adjudicator can create a MISUNDERSTOOD the framing gate rejected

**Filed by:** block-d
**Date:** 2026-07-31
**Owner:** lead (`src/gaps.py`)
**Severity:** produces false MISUNDERSTOOD verdicts on the real corpus

## Reproduced across two independent runs

| run | model | `SC_SAMPLES` | MISUNDERSTOOD | `G4208b45c1d4e` |
|---|---|---|---|---|
| first | `gemini-3.5-flash-lite` | 1 | 3 | present, gate `false`, source `llm` |
| second | `gemini-3.5-flash-lite` | 3 | 2 | **still present, identical** |

Raising self-consistency removed the *other* false positive (`G4be04c00c022`, the
generic-vocabulary one) but had no effect on this one — because it does not come
from the sampled extraction path at all. It comes from the adjudicator overriding
a negative deterministic result, so no amount of sampling will remove it. The fix
has to be structural.

## Observed

`out/wordpress-llm/gaps.json`, gap `G4208b45c1d4e`, verdict **MISUNDERSTOOD**.
Its own framing record disagrees:

```json
"misunderstood": false,
"symptom_coverage": 0.181651,
"job_coverage": 0.0,
"rationale": "symptom coverage 18% (1/6 terms), job coverage 0% (0/6);
              no one-sided majority at the 50% cutoff"
```

`metadata.adjudication` is `"llm"`, so the verdict came from the ambiguous-band
adjudicator, not the deterministic gate.

The pairing is also wrong on the merits. The need is *comprehensive formatting
and editing controls on mobile*; the matched item `R6b208465f308` is *"Me:
Provide access to previous profile images"*. The adjudicator's own rationale says
they are different subjects — which is the definition of IGNORED, not
MISUNDERSTOOD. MISUNDERSTOOD requires the roadmap item to address the reported
symptom of *this* need while missing its job.

`verdict_stability` independently marks it `borderline: true`,
`flips_to: "IGNORED"`, `margin_to_flip: 0.0298`.

## Why this matters beyond one row

`src/gaps.py` documents, correctly, that *"the LLM adjudicator never overrides a
framing-backed MISUNDERSTOOD."* The guarantee is one-directional. Nothing
prevents the adjudicator from **creating** a MISUNDERSTOOD that the deterministic
gate explicitly rejected — which inverts the design intent that the lexical rule
is the authority for this verdict and the LLM only resolves ambiguity.

The deck's central rigor claim is that MISUNDERSTOOD is *"lexical, deterministic
and auditable term by term."* A verdict sourced from `adjudication: "llm"` after a
`"misunderstood": false` framing result is none of those three.

## Asked for

Make the guarantee symmetric: if `evaluate_framing` returns
`misunderstood: false` for a need, the adjudicator must not be able to return
MISUNDERSTOOD for it. Either restrict the adjudicator's enum for that need, or
reject the adjudication in `_validate_adjudication` with the framing rationale
attached.

Add a test: framing declines, adjudicator returns MISUNDERSTOOD, assert the final
verdict is not MISUNDERSTOOD.

## Related, separate finding — generic vocabulary carries the symptom probe

Gap `G4be04c00c022` is a false positive where the framing gate **did** fire
(symptom coverage 0.603). Its matched symptom terms were
`['cannot', 'find', 'option', 'button']` — generic UI-complaint words — against
the same unrelated profile-images item. The job probe
(`laptop, organize, clean, break, insert`) matched nothing, so the one-sided
majority test passed on vocabulary coincidence rather than shared subject matter.

IDF over the roadmap corpus evidently does not down-weight these enough. Worth
considering a stoplist of generic complaint/UI terms, or requiring at least one
matched symptom term to be domain-bearing before MISUNDERSTOOD can fire. This one
is a method limitation, not a bug, and should be disclosed either way.

## Evidence trail

Full reasoning, including the one verdict that survives review, is in
`docs/MISUNDERSTOOD_REVIEW.md`. That review is an AI pre-review by block-d and
does **not** substitute for the two-independent-reviewer protocol; it exists so
the human reviewers do not spend their pass on rows that are already provably
defective.
