---
name: evidence-contract
description: The ID-grounding and quote-verification contract that makes every gap provable. Load BEFORE writing or editing any prompt, any LLM response schema, any evidence/citation handling, or anything that produces a `signal_ids`/`supporting_signal_ids`/`roadmap_id` field. Triggers: "evidence", "citation", "signal_ids", "grounding", "hallucination", "quote", "prompt", "response_schema".
---

# Evidence contract

Judges follow the evidence trace by ID. A single fabricated ID discredits the
whole system, so grounding is enforced structurally rather than by asking the
model nicely. Published citation-hallucination rates for deployed LLMs run
11–57%; "we told it not to" is not a control.

## The four stacked defenses

Every one of these must be present. They are cheap and they fail independently.

**1. Enum-constrained decoding (primary).**
Evidence-ID fields are never free strings. Inject the allowed IDs as a JSON
Schema `enum` so constrained decoding makes an invented ID *structurally
impossible*:

```python
"supporting_signal_ids": {
    "type": "array",
    "items": {"type": "string", "enum": list(allowed_signal_ids)},
}
```

Keep the candidate set bounded (~40 signals per cluster prompt). If a set would
exceed `FIRECODE_MAX_ENUM_IDS`, subsample deterministically and record what was
dropped — never silently truncate.

**2. Code-side revalidation (belt to the braces).**
After *every* model call, re-check membership in code. A schema guarantee that
is never re-checked disappears the day the schema changes:

```python
unknown = set(cited) - set(allowed)
if unknown:
    raise ValueError(...)   # drop or re-ask; never repair silently
```

**3. Quote-back verification.**
Require the exact substring the model relied on, then confirm it occurs in that
signal's immutable text (fuzzy ratio ≥ `verification.fuzzy_quote_threshold`,
default 0.92). This catches *right ID, wrong claim* — the failure that pure
retrieval grounding misses.

**4. Adversarial self-critique.**
A second call plays skeptic over the cited evidence only and returns
`DEFENSIBLE | WEAK | UNSUPPORTED`. `UNSUPPORTED` is cut; `WEAK` is downgraded.

## Non-negotiable rules

- `S…`/`R…` IDs are minted exactly once, at ingestion, and are immutable.
- Nothing downstream may invent, renumber, or reformat an ID.
- `Signal.text` is the single source of truth for quote checking. Never rewrite
  it after ingestion — normalize a *copy* for embedding if needed.
- A gap with zero surviving evidence is not a gap. Drop it. "No evidence, no gap."
- Quote IDs must be a subset of the gap's declared `signal_ids`
  (`GapEvidence` enforces this in `src/schema.py`).
- Never let a model's *stated* confidence become the reported confidence.

## When you add a new LLM call

1. Define the JSON Schema with every ID field as an `enum`.
2. Pass the allowed set explicitly; never rely on the prompt text alone.
3. Revalidate in code on return.
4. Add a test with a prompt that *tempts* fabrication (ask about something the
   evidence does not support) and assert the pipeline rejects rather than invents.

## Defense line

> "Evidence IDs are enum-constrained at decode time, revalidated in code,
> quote-checked against immutable source text, and adversarially critiqued.
> A fabricated citation cannot reach the report — and here is the test that
> proves it."
