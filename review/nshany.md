# nshany/silent-stakeholder

**Threat: LOW** — most finished product in the field, aimed at a different question,
and stalled.

- Target: any GitHub repo (no fixed product)
- Stack: Python, FastAPI, uvicorn, httpx, pydantic; Anthropic `claude-opus-5`
- 8 commits, 1 contributor, 438 LOC **including ~155 LOC of tests**
- Last commit 12:41 — no activity in ~5 hours

## Approach

A "digital shareholder". Point it at a repo URL and it clones the repo, reads
`ROADMAP.md` (falling back to README-derived scope), builds a token-budgeted
digest of the code, sends one structured Claude call, and optionally **files a
GitHub issue per gap**. FastAPI job API with polling, plus a static dashboard.

**They are answering a different question.** Their axis is roadmap-vs-**code** —
*"is the dev team actually delivering what they promised?"* — and their
stakeholder is a **non-technical investor**. There is not one user review in the
repo: no dataset, no clustering, no sentiment, no app store.

If the rubric says "latent user needs from user feedback", they have built a good
product for a different exam. If the rubric is looser about what a "silent
stakeholder" is, they have the most demoable artifact here.

## Techniques

### Priority-budgeted repo digest — **take this**

`repo.py:build_digest` is the best single technique in this repo. Given a
60,000-char budget:

- Skip noise directories (`.git`, `node_modules`, `vendor`, `dist`, `.venv`, …)
  and lockfiles (`package-lock.json`, `poetry.lock`, `Cargo.lock`, …)
- Rank every file: config `0` → markdown `1` → source `2` → everything else `3`
- Fill the budget in priority order, capping each file at 6,000 chars
- Cap the tree listing at 400 entries
- `git clone --depth 1` with a 120s timeout

That is a disciplined answer to "how do I fit a repo into a context window
without losing the important parts". Directly reusable anywhere we summarize a
large artifact for a model.

### Mock replay mode — **take this**

`analyzer.py:41` — with `--mock`, the analyzer loads `mock_report.json` and
returns it as a validated `Report`. The dashboard demo therefore survives a dead
network or an API outage on stage. Our demo already runs from cached fixtures;
their **framing** is what to borrow — say out loud that the demo cannot be killed
by the venue wifi.

### Loop closure — the one thing nobody else does

`tickets.py` creates a GitHub issue per gap, labelled `digital-shareholder`, with
rationale and acceptance criteria. This is the only entry that turns analysis
into action. "So what do I do with this?" is a fair judge question and they have
the best answer.

## What is good

- **It runs today**, end to end: scaffold → digest → analyze → tickets → web UI.
- **They have tests** — five files covering schema, repo, analyzer, tickets, app.
  Two of three rivals have none.
- **Typed contracts** via pydantic (`RoadmapItem`, `Gap`, `Report`) with
  `Literal` enums for status and severity.
- **Honest error handling** documented in `DESIGN.md`: missing `ROADMAP.md`,
  oversized repo, API failure — each has a defined degradation, and the UI never
  goes blank.

## What is bad

### 1. One LLM call decides everything

`analyzer.py` makes a single `claude-opus-5` call with `max_tokens=16000` that
returns the whole report — statuses, gaps, ranking, risks, next steps.

### 2. The model assigns severity *and* ranks

`schema.py`:

```python
class Gap(BaseModel):
    title: str
    severity: Literal["critical", "high", "medium", "low"]   # model-assigned
    ...

class Report(BaseModel):
    gaps: List[Gap]   # ranked, most important first   ← by the model
```

Both the priority label and the ordering are the model's opinion. There is no
formula, no feature, nothing reproducible.

### 3. No evidence IDs, no confidence number

`RoadmapItem.evidence` is a free-text string. Nothing is traceable to a stable
ID, so a judge cannot audit any claim back to a source line. There is no
confidence value at all — just a severity word.

### 4. Ticket dedupe is exact-title match

`tickets.py:40` builds `{i["title"]: i["html_url"]}` from open issues carrying
their label, then checks `if gap.title in existing`. Any rewording of the same
gap — which a non-zero-temperature model will produce on the next run — creates a
duplicate issue. Writing to someone's public repo makes that failure mode
expensive.

### 5. No verification of any kind

No quote checking, no ID revalidation, no critique pass, no calibration.

### 6. Stalled

Nothing since 12:41. Either they are heads-down off-repo, or they are stuck.
Worth re-checking before the demo — a late pivot toward reviews would move them
into direct competition.

## Attack lines

1. "Your severity and ranking come from one model call. What makes that
   reproducible?"
2. "Show me the evidence for gap #1 — which lines of code, which roadmap item?"
3. "You file issues into real repos. What stops a reworded gap creating a
   duplicate?"

## What to take

- **Priority-budgeted digest** for fitting large artifacts into a context window.
- **Mock replay mode**, and the demo framing around it.
- **Closing the loop** — turning findings into filed, actionable tickets. This is
  the capability gap most worth considering for us, since a report that ends at
  "here is a gap" is weaker than one that ends at "here is the ticket".
