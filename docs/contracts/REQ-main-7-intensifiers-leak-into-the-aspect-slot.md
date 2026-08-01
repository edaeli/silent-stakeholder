# REQ-main-7 — intensifiers become the "aspect" a need is named after

**Raised by:** integration lead (on `main`), while adding sentiment tests for block-b
**Severity:** a judge-facing string; the aspect propagates into cluster terms and need titles
**Touches:** `src/needs.py` (block-b)

## The defect

`analyze_sentiment` picks the aspect from tokens that survive three exclusions —
`_STOPWORDS`, `_NEGATIVE`, `_POSITIVE` (`src/needs.py:455-463`). `_INTENSIFIERS`
(`src/needs.py:70`) is **not** among them, so when a review's only non-polarity
words are intensifiers, the intensifier is named as the thing the user is talking
about:

| review text | reported aspect |
|---|---|
| `absolutely terrible really awful` | **`absolutely`** |
| `very slow extremely buggy` | **`extremely`** |
| `really broken totally useless` | **`really`** |

Reproduced with `analyze_sentiment({"id": "S", "text": ..., "rating": 1})` at the
current tip; all three are deterministic and offline.

`_cluster_aspects` (`src/needs.py:535-542`) repeats the same three exclusions, so
the leak is not confined to a single signal — an intensifier can rank as a
cluster's distinguishing term and reach a need title through the naming step.

## Why it matters

The aspect answers *what the user is talking about*. "absolutely" answers
nothing, and the `cluster-quality` skill's own test — "if the title could be
pasted into a bug tracker unchanged, it is a complaint" — cannot even be applied
to a title built on an adverb. This is the kind of string a skeptical reader
lands on first, and it is cheap to prevent.

Intensity already consumes these tokens for their real purpose: `intensifiers`
contributes to the `intensity` term at `src/needs.py:448-453`. So the words are
not being ignored — they are being counted twice, once correctly as intensity and
once wrongly as subject matter.

## Requested change

Add `_INTENSIFIERS` to the candidate exclusions in **both** places, so the two
filters stay identical:

```python
if token not in _STOPWORDS
and token not in _NEGATIVE
and token not in _POSITIVE
and token not in _INTENSIFIERS
and len(token) > 2
```

Expected result: the three rows above fall back to `"product use"` — the existing
no-candidate default — rather than naming an adverb.

Consider extracting the shared predicate into one helper, since these two filters
drifting apart is the underlying hazard.

## Tests

`tests/test_needs_sentiment.py` (lead-owned, added with this contract) already
pins the surrounding behaviour: bounded ranges under intensifier pile-on, and
`test_the_aspect_is_never_a_polarity_word`. It deliberately does **not** assert
the intensifier case, because that assertion would fail today. When this contract
is applied, add:

```python
def test_the_aspect_is_never_an_intensifier():
    result = analyze_sentiment({"id": "S1", "text": "absolutely terrible really awful", "rating": 1})
    assert result["aspect"] == "product use"
```

## Not done here

`src/needs.py` is block-b's file. No edit was made.
