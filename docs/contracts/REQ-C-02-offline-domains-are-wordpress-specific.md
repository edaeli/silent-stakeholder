# REQ-C-02 — `_OFFLINE_DOMAINS` is a WordPress lookup table, and that is why PPSSPP produced 93% junk

**From:** lead · **To:** Block B (`src/needs.py`) · **Priority:** high (diagnosis), optional (fix)

## What Block E found

Running the unchanged pipeline on PPSSPP (9,771 reviews → 8,316 signals, 1,320
roadmap items): **14 of 15 needs are junk**, every one matching `Reliable <word>`
— `Reliable psp`, `Reliable sound`, `Reliable hai`, down to `Reliable its`. All
15 gaps came back IGNORED, 0 for the other two verdicts, where WordPress gives a
real 3/3/0 split on identical code.

Block E's hypothesis was that the hashing embedder is too weak for the larger,
noisier corpus. **That is secondary.** Measured cause:

```
_OFFLINE_DOMAINS keyword coverage
  WordPress vocabulary : 15/15   (upload, post, draft, editor, site, blog,
                                  publish, comment, notification, theme,
                                  stats, login, media, posts, sites)
  PPSSPP vocabulary    :  1/24   (only "save" - and that entry means
                                  "save draft", not "savestate")
```

The eight domains — media, access, drafting, engagement, sites, customization,
analytics, performance — are WordPress product vocabulary. On PPSSPP almost no
cluster matches a domain, so nearly every cluster falls through to the generic
`Reliable <top-token>` naming. The embedder is not the binding constraint; the
lookup table is.

## Why this matters beyond PPSSPP

This is the **same defect we identified in a competitor**: their hardcoded
`MERGE_GROUPS` was "editorial curation for one specific run," and the breaking
question we planned to put to them was *"re-run this on WordPress."* The
symmetric question — *"re-run this on PPSSPP"* — now lands on us, and Block E
has already answered it honestly.

## The reframing that makes this defensible

**The LLM path does not use this table at all.** `GeminiNeedExtractor` derives
the need, JTBD, and symptom from the cluster's own text, so it has no
WordPress-specific prior. The generalization failure belongs to the *offline
deterministic fallback*, not to the method.

So the honest and accurate claim is:

> *"Our deterministic offline path uses a domain table tuned to the target
> product, and on a different product it degrades to generic labels — we ran it
> on PPSSPP and 14 of 15 needs were junk, and we are telling you that rather
> than showing you only WordPress. The model path derives needs from cluster
> text with no such prior. What you are seeing offline is a reproducibility
> guarantee, not the method."*

That is a stronger position than a quiet single-corpus demo, and it is checkable.

## The ask, in priority order

1. **Diagnosis only (must):** none. This document is the deliverable — Block E
   should use the framing above in the deck rather than "scale-robustness."
2. **If time (should):** make the fallback naming derive from the cluster's own
   distinctive terms (c-TF-IDF style: high in this cluster, low elsewhere)
   instead of `Reliable <top-token>`. That removes the WordPress prior from the
   *naming* even when no domain matches, and would have produced usable PPSSPP
   titles.
3. **Do not (must not):** add PPSSPP keywords to `_OFFLINE_DOMAINS`. That is
   curating a second corpus by hand, which is precisely the competitor defect
   we are criticising, and it would make the table's product-specificity worse
   rather than better while hiding it.
