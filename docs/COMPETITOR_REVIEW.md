# Competitor review — Silent Stakeholder hackathon

Running assessment of other teams' public repos. Append new entries to the
registry, then add a section. Snapshots are point-in-time; re-clone before
relying on any claim here.

**Last updated:** 2026-07-31 ~17:35 +04 (second pass)
**Hackathon window** (per nshany's `DESIGN.md`): 2026-07-31 11:40 → 2026-08-01 12:00

## Registry

| # | Repo | Owner | Target app | Same brief? |
|---|---|---|---|---|
| 1 | https://github.com/nshany/silent-stakeholder.git | nshany | any GitHub repo | **No** — different problem |
| 2 | https://github.com/arsengspeyan/Silent-Stakeholder.git | arsengspeyan, sophie-dasmeta-com | PPSSPP | **Yes** |
| 3 | https://github.com/lilitkarapetyanofficial/silent-stakeholder-hackathon.git | lilitkarapetyan | **WordPress Android** | **Yes** |

## Head to head

| | nshany | arsengspeyan | lilit | **us** |
|---|---|---|---|---|
| Commits | 8 | 10 | 3 | **40** |
| Last commit | 12:41 **(stalled ~5h)** | 17:28 | 17:25 | 16:14 |
| LOC | 438 py | 1,596 py | 1,456 ts | **8,286 py** |
| Tests | 5 files, ~155 LOC | **none** | **none** | **82 passing** |
| Runs end to end | yes (+ mock) | yes | yes | yes |
| Clustering | n/a | ST + UMAP + HDBSCAN | **Jaccard on keywords** | embeddings + fallback |
| Confidence from | LLM severity | formula | **LLM (0–100)** | features + calibration |
| Evidence IDs | **none** | review + issue | review + issue | enum-constrained + revalidated |
| Quote verification | no | no | re-fetches source | fuzzy vs immutable text |
| Calibration | no | **claims it, absent** | no | implemented, unrun; labelled uncalibrated |
| Need dedup | n/a | **hardcoded constants** | none | algorithmic |

**Threat order: arsengspeyan > lilit > nshany.**

---

## 1. nshany — off-brief and stalled

Unchanged since 12:41; no new commits in ~5 hours. A "digital shareholder" that
reads a repo's `ROADMAP.md`, digests the code, asks Claude for a verdict, and
files GitHub issues. Their stakeholder is a **non-technical investor**; the axis
is roadmap-vs-**code**. There is not one user review in the repo.

Still the only team that **closes the loop** by filing real tickets, and their
`--mock` replay mode (`shareholder/analyzer.py:41`) is genuine demo discipline.
They also have tests, which two of three rivals do not.

Attackable: one `claude-opus-5` call produces the whole report, with `severity`
as a model-assigned `Literal` and the gap list ranked by the model
(`gaps: List[Gap]  # ranked, most important first`). No IDs, no confidence
number, no verification. If the rubric says "latent user needs," they answered a
different question — well.

---

## 2. arsengspeyan — the strongest competitor

**They finished the pipeline while we were writing the first draft of this
file.** At 15:10 four of six stages were TODO stubs; by 17:28 they had stages
3, 4, 5, cluster merging, a viewer, and a real `gaps.json`. 576 → 1,596 LOC in
~2.5 hours. Treat their velocity as the main threat.

Their `gaps.json` is a strong deliverable: 5 headline gaps, 19 total, verdict
spread including a `MISUNDERSTOOD`, and evidence carrying **both** review IDs and
`matched_issue_numbers` (513 reviews / 13 issues on the top gap). Their verdict
tree is rule-based with the LLM confined to the genuinely ambiguous
`MISUNDERSTOOD`-vs-`addressed` branch — close to our own design.

Their best move is the confidence breakdown, which prints the arithmetic:

```
(0.35 × 1.0000) + (0.2 × 0.5189) + (0.45 × 0.8000) = 0.8138
```

A judge can audit that in one glance. We should make sure ours is equally legible.

**Three real weaknesses:**

1. **`MERGE_GROUPS` is hardcoded.** `src/score.py:57` is a literal Python
   constant listing `["c_18","c_06"]` and `["c_09","c_20","c_22"]` with
   hand-written reasons. Their dedup is editorial curation for this one run — it
   does not survive a re-cluster, a new seed, or a different app. They frame it
   as auditable, which is honest, but "re-run it on WordPress" breaks it. Our
   `merge_redundant_needs` is algorithmic (cosine + union-find, order-independent).
2. **They say "calibrated" and are not.** `src/score.py:4` — *"Assigns each gap a
   calibrated confidence score from an explicit formula."* A weighted formula is
   not calibration; there are no held-out labels and no reliability check. This
   is precisely the claim our own contract forbids without labels.
3. **`gap_clarity` is derived from the verdict** (IGNORED 1.00 /
   UNDER-PRIORITIZED 0.80 / MISUNDERSTOOD 0.60) at weight 0.45. So nearly half
   the confidence score restates the verdict — the number is partly circular.

Still **zero tests**, and no quote verification.

---

## 3. lilit — same app, same LLM, weakest method

**Our most direct collision: WordPress for Android, on Gemini.** A judge may
compare us side by side. Next.js 15 / React 19 / Tailwind, three agents
(Preprocessor → LatentNeedDetector → EvidenceVerifier), 1,456 LOC TypeScript,
polished UI with theme toggle, stat bar, filter bar.

**The fatal flaw: Gemini writes the confidence number.**
`lib/agents/latent-need-detector.ts:82` seeds `"confidence": 85` in the prompt
and line 101 instructs *"confidence MUST be an integer from 0-100."*
`evidence-verifier.ts:50` merely clamps it into range, and line 69 multiplies a
degraded case by `0.8`. That is a model's verbalized percentage presented as a
confidence score — the exact thing our invariant 5 prohibits and the single
most attackable line in any of the three repos.

**Credit where due — their evidence layer is better than it first looks.** The
verifier maps IDs against real `reviewMap`/`issueMap` and drops what does not
resolve; a gap with zero verifiable reviews is removed outright ("no evidence,
no gap"). Critically it re-fetches review text **from the source record**
(`r.content.slice(0,300)`) instead of trusting a model-supplied quote, which
sidesteps quote fabrication by construction. That is a legitimately clean idea.

**Other weaknesses:**

- **Clustering is Jaccard similarity over extracted keywords**
  (`preprocessor.ts:31`) — surface-token overlap, no embeddings. Weakest of the
  three. "Can't upload" and "media fails to attach" will not group.
- **Sample is small:** "500+ reviews and 1,000+ issues" against our 3,200
  WordPress reviews and arsengspeyan's 9,771.
- **No tests.**
- **They committed raw data**: `data/raw/reviews.json` (174K) and
  `issues.json` (858K), plus `.cache/gemini/` responses. We deliberately do not,
  because the corpus has no confirmed redistribution licence. If a judge asks
  about data provenance, we have an answer and they have a liability.
- Model chain is `gemini-3.5-flash` → `gemini-2.0-flash` fallback; worth
  checking whether the primary ID actually resolves or silently degrades.

---

## Where we stand

**Our moat is the verification layer, and nobody else has one.** 122 passing
offline tests, enum-constrained evidence IDs revalidated in code, quote
verification against immutable source text (875/875 spans exact on the real
run), a tested verdict tree, and algorithmic need merging. Confidence is
feature-derived and the run marks itself **uncalibrated** — the Platt/isotonic
and ECE/Brier code in `src/confidence.py` exists but has never run on real
labels, because `eval/dev_labels.json` does not exist yet. Three rivals, two
with zero tests, and none that admits what its number is not.

**Our exposure, honestly:**

1. **The eight-title labelling menu.** `_offline_need_frame` in `src/needs.py`
   emits ~9 distinct titles offline, so distinct clusters collapse into
   identical names. This is the same defect I criticised arsengspeyan for — we
   just hide it better. If a judge opens `needs.json` and sees repeated titles
   while we are claiming method superiority, that is the worst possible moment.
   Fix tracked in `docs/contracts/REQ-main-2-friction-and-merge-thresholds.md`;
   owner is block-b.
2. **Embedding path.** arsengspeyan's ST+UMAP+HDBSCAN beats our hashing fallback
   on exactly the axis judges probe. Demo the real embedder, never the fallback.
3. **No loop closure.** nshany files real issues; we emit a report.
4. **Velocity.** Both live competitors committed at ~17:25; our last was 16:14.

**Two things to say out loud in the defense**, because they separate us from all
three: *our confidence number is not a model's opinion — it is feature-derived,
and the run labels it uncalibrated rather than dressing it up as a probability*
— and — *we do not redistribute the review corpus, because its licence is
unresolved.*

> **Corrected 2026-07-31.** This line previously read "and here is the
> calibration that proves it". `artifact-red-team` flagged it as a scripted
> false claim: the run reports `calibrated: false, label_count: 0`, there is no
> `eval/dev_labels.json`, and no reliability plot exists. That is the same
> defect this document attacks arsengspeyan for. The artifacts, `top_gaps.json`
> and `app.py` were always honest — only this prose was not.

---

## Adding repos next time

Append a registry row, then add a `## N. owner` section. Survey commands (clone
to scratch, never into this tree):

```bash
git clone --depth 50 <url> /tmp/comp-<owner>    # name by OWNER: macOS FS is
                                                # case-insensitive and will collide
cd /tmp/comp-<owner>
git log --format="%ci  %s" | head -20           # momentum, and whether they stalled
git shortlog -sne HEAD                          # team size
find . \( -name "*.py" -o -name "*.ts" -o -name "*.tsx" \) -not -path "./.git/*" | xargs wc -l | tail -1
grep -rn "TODO\|NotImplemented\|placeholder" --include="*.py" --include="*.ts" .
find . -name "*test*" -not -path "./.git/*" | head            # tests, or absence
grep -rn "confidence" --include="*.py" --include="*.ts" . | head  # who writes the number
```

The last two are the highest-value checks. Every repo here looks more complete
in its README than in its source, and **where the confidence number comes from**
has separated the field more sharply than anything else.
