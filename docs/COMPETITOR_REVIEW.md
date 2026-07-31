# Competitor review — Silent Stakeholder hackathon

Running assessment of other teams' public repos. Append new entries to the
registry, then add a section. Snapshots are point-in-time; re-clone before
relying on any claim here.

**Last updated:** 2026-07-31 15:55 +04
**Hackathon window** (per nshany's `DESIGN.md`): 2026-07-31 11:40 → 2026-08-01 12:00

## Registry

| # | Repo | Owner | Reviewed | Same brief as us? |
|---|---|---|---|---|
| 1 | https://github.com/nshany/silent-stakeholder.git | nshany | 2026-07-31 | **No** — different problem |
| 2 | https://github.com/arsengspeyan/Silent-Stakeholder.git | arsengspeyan, sophie-dasmeta-com | 2026-07-31 | **Yes** — direct competitor |

## Snapshot at review time

| | nshany | arsengspeyan | us |
|---|---|---|---|
| Commits | 8 | 4 | 8 |
| Last commit | 12:41 | 15:10 | 15:5x |
| Contributors | 1 | 2 | 1 + 4 agent lanes |
| Python LOC | 438 (incl. tests) | 576 | ~7,000 |
| Tests | 5 files, ~155 LOC | **none** | 75 passing |
| Runs end to end? | **Yes** (with `--mock`) | **No** — `make run` prints a placeholder | Yes |
| LLM | Anthropic, `claude-opus-5` | Anthropic, `claude-sonnet-4-6` | Gemini |
| Embeddings | none | `sentence-transformers` (local) | local + hashing fallback |

---

## 1. nshany/silent-stakeholder — *answering a different question*

**What they built.** A "digital shareholder": point it at a GitHub repo, it clones
the repo, reads `ROADMAP.md`, builds a token-budgeted digest of the code, asks
Claude for a structured verdict, and optionally **files GitHub issues** for each
gap it finds. FastAPI backend with a job queue, polling endpoint, and a static
dashboard.

**The headline finding: they are not solving our problem.** Their axis is
*roadmap vs. code* — "is the dev team actually delivering what they promised?"
Their stakeholder is a **non-technical investor**. Ours (and arsengspeyan's) is
the **user**, and the axis is *user reviews vs. roadmap*. There is not a single
user review anywhere in their repo — no dataset, no clustering, no sentiment.

Whether that sinks them depends entirely on how the brief is worded. If the
rubric says "latent user needs," they have answered a different exam question
with a well-built product. Worth watching whether they pivot: their last commit
was 12:41, roughly three hours before this snapshot.

**Genuine strengths — do not underestimate these:**

- **It actually runs, today.** Scaffold → digest → analyze → tickets → web UI, all
  wired. That is a demo they can give right now.
- **`--mock` mode** (`shareholder/analyzer.py:41`) replays a canned report so the
  dashboard survives a dead network on stage. That is real demo discipline and
  it is a lesson worth copying.
- **They file tickets back into GitHub**, with dedupe against existing open
  issues. Closing the loop from analysis to action is a strong demo beat that
  neither we nor arsengspeyan have.
- **They have tests.** Five files covering schema, repo, analyzer, tickets, app.

**Where they are attackable:**

- **One LLM call decides everything.** `analyzer.py` makes a single
  `claude-opus-5` call with `max_tokens=16000` that returns the whole report.
  The `Gap` model (`shareholder/schema.py`) carries `severity` as a
  `Literal["critical","high","medium","low"]` — **assigned by the model** — and
  the gap list is ranked by the model too (`gaps: List[Gap]  # ranked, most
  important first`).
- **No evidence IDs, no confidence number.** `Gap` has `title`, `severity`,
  `rationale`, `acceptance_criteria`. `RoadmapItem.evidence` is a free-text
  string. Nothing is traceable to a stable ID, so a judge cannot audit a claim
  back to a source. This is precisely the ground our evidence contract is built
  on.
- **No calibration, no quote verification, no fabrication defense.**

---

## 2. arsengspeyan/Silent-Stakeholder — *our real competition*

**What they built.** The same pipeline we did. Their `CLAUDE.md` reads almost
like ours: same `sealuzh/app_reviews` dataset, same three verdicts
(`IGNORED | UNDER-PRIORITIZED | MISUNDERSTOOD`), same "confidence comes from a
FORMULA, never from the LLM's opinion," same "LLM is a helper, not the brain,"
same evidence-trace requirement. The convergence is close enough that we are
almost certainly working from the same brief.

**They chose PPSSPP** (`org.ppsspp.ppsspp`, `hrydgard/ppsspp`) — our documented
scale appendix. 9,771 reviews, 70 milestones. They switched to it at commit
`e9d8320`. So we are not competing head-on for the same product story: we own
WordPress, they own PPSSPP.

**Where they are genuinely ahead of us — take this seriously:**

- **Their clustering is better than our default path.** `sentence-transformers`
  → UMAP (384→10 dims) → HDBSCAN with cosine distance, `random_state=42`, and
  noise preserved as `-1` rather than force-assigned. The comments explaining
  *why* UMAP precedes HDBSCAN (density estimation collapses in 384 dims) are
  the kind of reasoning a judge rewards.
- This is exactly what our own `cluster-quality` skill tells us to do, and it is
  what our `HashingEmbedder` fallback cannot do — feature hashing matches
  surface tokens, so "can't upload" and "media fails to attach" land far apart.

**Where they are behind — badly:**

- **Four of six stages are empty.** `label.py` (12 lines), `match.py` (12),
  `score.py` (14), `pipeline.py` (18) are docstrings and `TODO` comments. No LLM
  call exists yet. No matching. No scoring. No `gaps.json`. Their own README
  says: *"Pipeline not yet implemented. `make run` currently prints a
  placeholder."*
- **Zero tests.** Nothing in the repo verifies any behavior.
- **Latent ID collision.** `src/ingest.py` assigns issues `"id": item["number"]`
  and milestones `"id": m["number"]` — both raw GitHub integers in the same
  namespace. Issue #42 and milestone #42 are both `42`. They are in separate
  files today, so it is not yet a live bug, but the moment both land in one
  evidence trace the reference is ambiguous. Our prefixed `R000001` scheme is a
  concrete, demonstrable advantage — and their own ingest docstring says *"IDs
  are the evidence currency for the entire pipeline — never drop them."*
- **Review IDs are positional.** `f"rev_{i+1:04d}"` over a sorted list. They do
  sort deterministically first, which is careful, but the ID encodes rank rather
  than identity — re-ingest with one new review and every downstream ID shifts.

---

## Where we stand

**Our edge:** we are the only one of the three with a complete, running,
tested pipeline. 75 passing offline tests, enum-constrained evidence IDs with
code-side revalidation, quote verification against immutable source text,
feature-derived confidence with calibration honesty, and a verdict tree with
tested boundaries. Neither competitor has any of the verification layer.

**Our exposure, in priority order:**

1. **Embedding quality.** arsengspeyan's UMAP+HDBSCAN stack beats our hashing
   fallback on exactly the axis the judges will probe — "are these clusters real
   themes or token coincidences?" We have the real embedder path; it needs to be
   the one demoed, not the fallback.
2. **The eight-title labelling menu.** `_offline_need_frame` in `src/needs.py`
   can only emit ~9 distinct titles offline, which is why distinct clusters
   collapse. See `docs/contracts/REQ-main-2-friction-and-merge-thresholds.md`.
   If a judge opens `needs.json` and sees repeated titles, that is the same
   defect arsengspeyan would be criticized for — we just hid it better.
3. **No loop closure.** nshany files real GitHub issues from their findings. We
   emit a report. "So what do I do with this?" is a fair judge question and they
   have a better answer.

**Worth copying:** nshany's `--mock` demo mode. Our demo already runs from cached
fixtures, but their framing — *the dashboard survives a dead network* — is the
right thing to say out loud during the defense.

---

## Adding repos next time

Append a row to the registry, then add a `## N. owner/repo` section. Useful
survey commands (clone into a scratch dir, never into this tree):

```bash
git clone --depth 50 <url> /tmp/comp-<owner>      # note: macOS FS is case-insensitive,
                                                  # so name dirs by owner, not repo
cd /tmp/comp-<owner>
git log --format="%ci  %s" | head -20             # momentum
git shortlog -sne HEAD                            # team size
find . -name "*.py" -not -path "./.git/*" | xargs wc -l
grep -rn "TODO\|NotImplemented\|placeholder" --include="*.py" .   # what is real vs. stubbed
```

The `TODO` grep is the highest-value check: both repos here look far more
complete in their READMEs than in their source.
