# Defense drill — results (2026-07-31, block-e pass, updated with a real run)

Per `docs/blocks/BLOCK-E.md` mission step 5 and `.claude/skills/defense-drill`:
run the drill against the *current* state, answer what we can with a real
mechanism, and hand the lead an explicit list of what we still can't answer.
Finding the gaps now is cheap; finding them on stage is not.

**Update on method:** the first pass of this drill couldn't do step 1
("freeze a run") for lack of data/credentials. That's resolved — this pass
ran the real deterministic pipeline locally (`src.ingest` + `src.run analyze
--embedding hashing --mode exploratory_snapshot`, no Gemini needed) against
the real WordPress corpus. Ingestion counts (2,974 signals / 774 roadmap
items) independently match `docs/status/BLOCK-C.md` exactly, on a second
machine — good confirmation the pipeline is deterministic as claimed.
**Nothing from this run is committed** (`data/CLAUDE.md` boundary); the
numbers below are aggregate facts and public roadmap text only, never raw
review quotes.

---

## 🔴 THIRD PASS — the configuration changes the verdicts. Read this first.

After `f24bbfa`/`82fd9fd` made real embeddings actually load, I re-ran the same
WordPress corpus with `--embedding sentence-transformers`. Block D separately ran
it with `--llm`. **Same 2,974-signal corpus, same code, same thresholds, three
configurations, three different answers:**

| run | needs | IGN | U-P | **MIS** | independent review |
|---|---|---|---|---|---|
| offline, `hashing` (what §1–4 below describe) | 6 (1 junk) | 3 | 3 | **0** | n/a |
| offline, `sentence-transformers` (block-e) | 6 (0 junk) | 0 | 4 | **2** | 1 agree, 1 reject |
| `--llm`, `flash-lite`, `SC_SAMPLES=1` (block-d) | 26 | 20 | 3 | **3** | 1 weak-agree, 2 reject |

**Five MISUNDERSTOOD verdicts have been produced on the real corpus. Independent
review accepted two and rejected three** — and block-d and I, without seeing each
other's reviews, rejected for the **same reason**: the symptom probe clears the
50% majority on vocabulary generic to complaints (`cannot / find / option /
button` in their case, `sign / connect` in mine) rather than vocabulary specific
to the subject. Full synthesis and two candidate fixes: **`REQ-E-03`**.

Two further consequences, both load-bearing:

1. **"Zero MISUNDERSTOOD on the real corpus" is only true of the hashing
   backend.** With the real embedder the real WordPress corpus fires **two**.
   Every doc that says the must-ship is "satisfied vacuously" is describing one
   backend, not the corpus. Both are hand-adjudicated in
   `eval/wordpress_misunderstood_review.json` — one is strong and should be the
   headline gap, one is knife-edge and should be reported as IGNORED
   (details in that file; summary in §3 below).
2. **`REQ-main-4` is confirmed independently, from the opposite direction.**
   The red-team found demo-corpus MISUNDERSTOOD verdicts *collapsing* to IGNORED
   when the embedder was swapped; I found real-corpus verdicts *appearing* under
   the same swap. Two directions, same conclusion: **the verdict is not
   backend-invariant**, because `candidate_pool` pre-filters by embedding before
   the lexical framing rule ever runs. Do not let the deck or the demo claim
   backend invariance.

**Which configuration we present is now a decision the lead has to make
explicitly, and we have to say which one we ran.** Hashing is reproducible and
credential-free but understates the method and produces a junk title; the real
embedder is stronger but needs a model download; `--llm` produces the most needs
(26) and the most rejected verdicts. Presenting *any* of them without naming the
configuration is the overclaim a red-team will find — and one already did
(`REQ-main-4`).

**The framing that makes this an asset rather than a wound:** we ran three
configurations, generated five candidate MISUNDERSTOOD verdicts, reviewed every
one before it reached a slide, rejected three, and two reviewers independently
converged on the same root cause. That is a stronger answer to *"how do we know
your verdicts are real?"* than three unexamined verdicts would ever have been.
The instability is real and we should name it; the review process catching it is
the point.

---

## The four core questions

### 1. "Why is this #1?"

**Answerable now.** Real top-5, ranked:

| Rank | Verdict | Need | Matched roadmap item (public, open, low priority) |
|---|---|---|---|
| 1 | IGNORED | Dependable account and self-hosted access | "Site Picker screen duplicated instance in back stack" |
| 2 | UNDER-PRIORITIZED | Recoverable media uploads | "Slow thumbnail loading time when selecting media..." |
| 3 | IGNORED | Lossless drafting and publishing | "Jetpack Android app cannot upload media or display Media Library..." |
| 4 | UNDER-PRIORITIZED | Flexible mobile formatting and customization | "History: Initial revision is not recorded" |
| 5 | UNDER-PRIORITIZED | Unambiguous multi-site management | "Remote Preview operation and Progress Dialog management" |

"Why #1": *"Dependable account and self-hosted access" ranks first by
opportunity score (13.47, highest of the six) combined with its verdict —
the closest roadmap match (similarity 0.345) sits below τ_low (0.38), so no
item materially covers it: IGNORED. It isn't the most bluntly frequent
complaint category; it wins on unmet-need weight, not volume — the direct
answer to "you just counted complaints."* Confidence is `null` on every gap
(no calibration this sprint, by design) so ranking uses the uncalibrated
evidence score × opportunity, stated as such.

### 2. "Defend this confidence."

**Answerable, and it's a strength, not a weakness:** "We are not claiming a
calibrated probability this sprint. `docs/blocks/BLOCK-E.md`'s explicit
decision: 100+ blind labels costs more time than we have, so every gap ships
an honest **uncalibrated evidence score** — confirmed `null` on every real
gap in this run, not just claimed in docs. We put the saved effort into
100%-adjudicating MISUNDERSTOOD instead." Then decompose: feature vector is
`volume`, `source_diversity`, `consistency`, `method_agreement`,
`self_consistency` → `sigmoid(Σ wᵢ·featureᵢ)` — never a model's verbalized
percentage.

### 3. "Here's a gap you missed — why?"

**Fully answerable now**, with a real example ready to use: there is a real
**6th need, "Reliable more,"** that didn't make the top 5. Live answer:
*"It's rank #6, lowest opportunity score (7.83) of the six, and its symptom
and job text share too much vocabulary to even attempt the MISUNDERSTOOD
framing test — ineligible by construction, not a bug. Here's exactly why it
sits below the cut."* That is the "principled cut beats claimed omniscience"
answer, verified, not hypothetical.

For MISUNDERSTOOD specifically: "At the pre-registered retrieval pool of 10,
MISUNDERSTOOD fires 0 times on the real WordPress corpus — confirmed
independently on a second machine. The closest gap ('Dependable account...')
sits at 46% symptom-term coverage vs. 22% job-term coverage, short of the
50% majority on either side, and its overall similarity is also below τ_low,
so it's IGNORED, not a near-miss MISUNDERSTOOD. We pre-registered pool 10
before measuring, so we're not moving it to manufacture a hit."

### 4. "How do I know you didn't make this up?"

**Answerable as a mechanism, and now spot-checkable:** ID-constrained
generation → code-side ID-subset check → quote-back verification against
immutable signal text → adversarial critique pass. `out/verification.json`
exists in this run and every gap in `out/gaps.json` carries
`critique: DEFENSIBLE`. We still won't paste a verbatim review quote here
(licensing boundary — `docs/CLAUDE.md` rule 3), but the mechanism is real
and its output is inspectable by whoever holds the run.

---

## Trap table, answered against current state

| Trap | Our current answer |
|---|---|
| "You just counted complaints" | Real answer now available: rank #1 ("Dependable account...") wins on opportunity score, not complaint volume; rank #6 ("Reliable more") shows the cut mechanism explicitly. |
| "3,200 reviews is small" | 3,200 WordPress rows → 2,974 deterministic signals after dedup — independently reproduced this pass. Still no calibration curve to show (not attempting calibration this sprint, stated up front). |
| "Reviews are 2016–17, roadmap is current" | Pre-empted honestly: "historical-to-archive analysis." **Now answerable**: all 6 matched roadmap items are `state=open` — 0 closed. A decade later, WordPress still hasn't shipped or closed anything against these six themes. |
| "Your LLM hallucinates" | Four stacked defenses, and `out/verification.json` + `critique: DEFENSIBLE` on every gap exist in a real run this pass. |
| "Sarcasm/duplicates/contradictions" | `consistency` feature (`cons`) is present and populated on every real gap (0.87-0.9 range observed) — designed so surviving contradiction raises confidence, not hides it. |
| "This is just semantic search" | Strongest pre-empt, unchanged: the framing-coverage gate is symmetric and deterministic (`metadata.framing`), and raw-cosine/z-normalized-cosine were tried and rejected as degenerate before shipping it. |
| 🔴 **"Your need centroids are 0.95 similar — these are the same need twice"** | **This one looks fatal and isn't. Have the control ready.** Five of fifteen need pairs sit at 0.928–0.957, and our own `cluster-quality` skill says >0.9 means "the same concept wearing two names" — so the attack can quote our documentation against us. Answer: random **disjoint** subsets of this corpus at the same sizes score **0.993** (min 0.979, 100% above 0.90), while two random *individual* reviews score 0.573. Averaging 100+ short embeddings collapses everything toward the corpus mean, so the absolute value carries no information — the threshold is unreachable here by *any* partition, including a deliberately meaningless one. Every real pair is **below the random floor**, i.e. more separated than chance. Full table: `docs/CLUSTER_COHESION_AUDIT.md` §3. The criterion itself is wrong as written (`REQ-E-09`). |
| "Your top need cites 13% of the corpus — it's a catch-all" | Partly fair, so concede the precise part. Cohesion is mid-range (0.806 in a 0.772–0.856 band across six needs) and it does not split (best silhouette 0.101, below the 0.15 over-merge bar), so the merge of 10 clusters is defensible. But the draft/publish vocabulary concentrates in ~**237** of the 398; the other ~161 read as general feedback. Say "398 signals, core failure vocabulary in about 237, here is the split" — do not defend all 398 as equally probative. |

---

## Block-E-specific questions to expect

- **"Why is MISUNDERSTOOD 0 on WordPress?"** → Tested and reachable
  (flip/swap tests pass in `tests/test_gaps.py`), confirmed 0/6 on this real
  run independently, closest gap is IGNORED not a near-miss MISUNDERSTOOD
  once you check its actual similarity gate.
- **"You said 100% MISUNDERSTOOD adjudication — show me."** → True two ways
  now: vacuously true on WordPress (0 ship), and genuinely true on the demo
  corpus (1 ships, hand-checked and agreed with — `docs/MISUNDERSTOOD_REVIEW.md`).
- **"30 labels — show me."** → Done. `eval/labeling_worklist.json` has the
  real 30-pair target, generated from this run's `out/{gaps,needs,roadmap}.json`.
  Not yet labeled by two humans (that's the next step, not a data problem).
- **"What does the demo actually show?"** → Fixed: block-d regenerated it
  from real pipeline code (commit `3830175`), regression-tested so it can't
  drift back.
- **"Did you run this on PPSSPP?"** → Yes, both backends, and the honest answer
  changed with the third pass. **Hashing:** 14 of 15 needs were `Reliable
  <word>` junk (93%). **Real embedder + `79b2bdf`:** 2 needs, 0 junk, 28
  clusters dropped as unnameable — but one of the two survivors is titled
  *"Lossless drafting and publishing"* on a **PlayStation Portable emulator**,
  with a WordPress publishing JTBD asserted over 40 verified reviews about game
  files failing to load. **Do not present PPSSPP at all until that is fixed**
  (`REQ-E-01`). If asked, the answer is: *"we ran it, the offline naming path
  carries a WordPress vocabulary prior, and off-target it produces a fluent
  need its own evidence does not support — we found that ourselves and filed
  it."* That is survivable. Being shown it by a judge is not.

---

## Unanswered questions still open

1. **Which embedder do we present?** Now a required, explicit decision (see the
   third-pass block at the top) — it changes the verdict distribution and
   therefore the headline result. Lead's call; whatever we pick must be named
   out loud.
2. **`REQ-E-01` needs an owner before PPSSPP can be shown at all.** The
   junk-title fix is correct on WordPress and fabricates needs off-target. This
   is a higher-severity item than the original junk titles, because the output
   now looks authoritative.
3. **The two real MISUNDERSTOOD verdicts need a second reviewer.** I've
   hand-adjudicated both (`eval/wordpress_misunderstood_review.json`) — one
   strong, one that I recommend downgrading to IGNORED — but the protocol wants
   two independent reviewers and I am one.
4. **The 30-pair worklist isn't labeled yet**, and it was generated from the
   *hashing* run, so its pairs no longer match the sentence-transformers need
   set. Regenerate it against whichever backend we ship before anyone labels.
5. **No live fabrication-test walkthrough has been rehearsed** — mechanism and
   a real `out/verification.json` exist; nobody has practiced reading one aloud
   under time pressure.
6. **Nobody has run the `--llm` path on the real corpus from this session.**
   REQ-C-02's central defence ("the model path has no WordPress prior") is
   currently an argument from code reading, not a measurement. It is the claim
   most worth verifying before stage, because it is what makes the offline
   path's product-tuning survivable.
