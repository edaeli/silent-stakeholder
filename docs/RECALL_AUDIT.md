# Recall audit — what did we miss?

**2026-08-01, block-e.** Read-only, against `out/wp-current` (fresh, hashes match).

Every audit before this one was **precision**-side: is each shipped gap correct?
Four red-team attacks, evidence verified 398/398, cohesion measured. None of that
answers the other half of the rubric — *"missing obvious ones hurts you"* — and
*"here's a gap you missed"* is a scored moment we were going to meet live.

Method deliberately independent of our own machinery: rank complaint vocabulary in
the friction population by document frequency using a generic English stoplist —
**not** `_OFFLINE_DOMAINS`, which is the WordPress prior `REQ-E-01` is about — then
ask what share of each theme's signals the shipped needs actually cite. Reusing our
clustering or our domain table would only confirm itself.

## The headline number nobody had

| | |
|---|---|
| corpus | 2,974 signals |
| friction population (≤2★) | **805** |
| cited by some need | **518 — 64.3%** |
| uncited friction | **287 — 35.7%** |
| weighted coverage of frequent friction vocabulary (73 terms) | **63.7%** |

So roughly **a third of the friction population is not cited by any shipped need.**
That sounds alarming stated bare, and the next section is why it mostly isn't.

*(A first pass computed coverage over every signal containing a term, including
5-star reviews the friction filter correctly drops. That understated coverage and
would have been misleading; the numbers above use the friction population as the
denominator.)*

## The uncited third is **not** a missed theme

Clustering the 287 uncited friction reviews: best silhouette **0.122** at k=4 —
the same "no clean structure" band as everything else in this short-text corpus.
Their c-TF-IDF vocabulary at k=3:

| group | n | distinctive terms | already a shipped need? |
|---|---|---|---|
| g2 | **185** | `log, login, blog, post, posts, account, password, admin` | **yes** — *Dependable account and self-hosted access* |
| g1 | **54** | `upload, photo, images, post, pic, photos, insert` | **yes** — *Recoverable media uploads* |
| g0 | 48 | `nice, lots, trivial, ali, alignment, ugly, unfortunately` | **no** — see below |

**239 of 287 (83%) fall inside themes we already report.** They are not missed
needs; they are incomplete *membership* of needs we have — the cluster took part of
a theme and left the rest as noise, which is HDBSCAN behaving correctly rather than
a recall failure.

That is the defensible framing, and it is worth saying precisely: *"we cite 64% of
the friction population, and 83% of what we don't cite belongs to themes already in
the top five."*

## ⚠️ The one real candidate — and it is backend-dependent

Group g0 (n=48, `alignment`, `ugly`, `trivial`) is visual/layout dissatisfaction,
and the current run has **no** corresponding need. But the theme is real and our
pipeline *can* find it:

| need | hashing | sentence-transformers |
|---|---|---|
| Dependable account and self-hosted access | ✅ | ✅ |
| Lossless drafting and publishing | ✅ | ✅ |
| Recoverable media uploads | ✅ | ✅ |
| Unambiguous multi-site management | ✅ | ✅ |
| **Flexible mobile formatting and customization** | **✅** | **— absent** |
| Reliable more *(junk title)* | ✅ | — |
| Responsive, crash-free mobile work | — | **✅** |
| Actionable engagement notifications | — | **✅** |

Four needs are shared; each backend surfaces two the other misses. So **the
shipping-configuration decision silently determines which needs exist at all** —
a sharper version of the instability already recorded in
`docs/DEFENSE_DRILL_RESULTS.md`, and directly relevant to the choice still sitting
with the lead.

**If we ship sentence-transformers** — which the headline MISUNDERSTOOD verdict
depends on — **formatting/layout is our most likely "gap you missed."**

## The prepared answer

> *"Formatting and layout — yes. That theme is real; 48 uncited one- and two-star
> reviews cluster on it. Our hashing configuration surfaces it as 'Flexible mobile
> formatting and customization'; the run we're presenting uses a stronger embedder
> that surfaces two different needs instead and drops that one. We know exactly
> where it sits and why, and we can show you the reviews."*

That converts an ambush into a demonstration of self-knowledge, which is what
`defense-drill` means by *"a principled cut beats claimed omniscience."* The
answer only works if someone has these numbers in front of them — hence this
document.

## Also worth quoting

Best-covered friction vocabulary: `support` 80.8%, `login` 78.7%, `bad` 75.0%,
`useless` 74.5%. The angriest and most specific complaint language is the
best-covered, which is the right direction for a system claiming to find unmet
needs. Worst-covered: `photos` 42.9%, `updated` 44.0%, `nothing` 46.2% — the first
is the media-membership gap above, the other two are diffuse.

## Limits

- **KMeans, not HDBSCAN.** The right tool for "does a clean split exist at all",
  but not the pipeline's own clusterer, so group boundaries are indicative.
- **Coverage is term-presence, not semantics.** A review can be about media
  without containing `photos`. The measure is a floor on coverage, not a point
  estimate.
- **The stoplist is hand-written** (generic English + platform boilerplate).
  Deliberately not product vocabulary, but not derived from corpus statistics
  either — a document-frequency ceiling would be more principled, and is the same
  fix `REQ-E-08` asks for on the probes.
- One corpus, one run. Not repeated across backends except for the need-inventory
  comparison above.
