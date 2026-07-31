# Demo dress rehearsal — first time the explorer has been run against real data

**2026-08-01, block-e.** Checked against `.claude/skills/demo-ui`'s five
invariants. Nobody had launched `app.py` against a real run before this;
`streamlit` was not even installed in this clone.

## Passes — the demo surface works

| | result |
|---|---|
| App starts and serves | **HTTP 200 in ~1 s**, no errors in the startup log |
| Invariant 1 — provenance read from `run_manifest.json`, never inferred from a missing file | **correctly implemented** (`app.py:37-39`); all five cached runs declare `deterministic_baseline`, so no real run is falsely banner-flagged and no fixture could pass as real |
| **Invariant 4 — live re-run under 30 s** | **PASS, measured:** `hashing` **4 s**, `sentence-transformers` **20 s** (warm model cache) |

The invariant-4 numbers are the first real measurement of the *"here's a gap you
missed"* flow. Both are comfortably inside budget, so that answer is genuinely
available on stage rather than aspirational. Caveat: the 20 s assumes the
`bge-small` model is already cached locally — a cold clone pays the download
first, so warm the cache before presenting.

## 🔴 Finding 1 — the run picker will happily show a withheld run

`artifact_dir()` (`app.py:42-72`) scans `out/` and offers **every** subdirectory
containing a `top_gaps.json`. In this clone that is five:

| picker entry | what it is |
|---|---|
| `out/` (**the default**) | WordPress, `hashing` — what `docs/SLIDES.md` presents |
| `out/wp-st/` | WordPress, `sentence-transformers`, pre-`REQ-E-03` (2 MISUNDERSTOOD) |
| `out/wp-st2/` | WordPress, `sentence-transformers`, current (**1 MISUNDERSTOOD — the hardened headline gap**) |
| `out/ppsspp/` | **PPSSPP — withheld by `REQ-E-01`** |
| `out/ppsspp-st/` | **PPSSPP — withheld by `REQ-E-01`** |

Selecting `ppsspp-st` renders, with no warning:

> **UNDER-PRIORITIZED** — *Lossless drafting and publishing* ·
> *"users need to preserve edits across drafting, syncing, and publishing
> transitions"*

on a corpus of **PlayStation Portable emulator** reviews. Full verified evidence
trace attached, because the evidence *is* real — it is the need statement that is
fabricated from the WordPress domain table (`REQ-E-01`).

**Invariant 1 does not catch this, and cannot.** It distinguishes *synthetic data*
from real data. This is real data with fabricated labels — a run that is
`deterministic_baseline` by every check the app makes, and unpresentable by our
own documented decision. The banner correctly does not fire.

**My fault, partly:** `out/wp-st`, `out/wp-st2`, `out/ppsspp`, `out/ppsspp-st`
are all audit scratch runs I created this session. They should not be sitting
where the demo picks them up. Moving them under `data/` (also gitignored) would
clear the picker without deleting anything — not done unilaterally, since they are
the artifacts several audits reference.

**Mitigation that needs no code and no file moves:** `FIRECODE_OUTPUT_DIR` pins
the app to one directory and bypasses the picker entirely. It was implemented in
`app.py` and **documented nowhere** — not in `README.md`, not in any doc. Now
documented in `README.md`, with the rehearsal numbers.

## 🔴 Finding 2 — the deck, the default UI view, and the audits point at three different runs

This was inferred before; the rehearsal confirms it empirically.

| | run shown | MISUNDERSTOOD verdicts |
|---|---|---|
| `docs/SLIDES.md` §4 top-5 | `hashing` | **0** |
| `app.py` default (`out/`) | `hashing` | **0** |
| every audit this session (`HEADLINE_GAP_REDTEAM`, `EVIDENCE_TRACE_AUDIT`, `CLOSED_ISSUE_AUDIT`, `CLUSTER_COHESION_AUDIT`) | `sentence-transformers` | **1** — `Ge8ce84f342e3` |

So the gap that survived four red-team attacks, whose 398 quotes were verified
against the original corpus, whose closed-history blind spot was closed, and whose
cluster cohesion was measured — **does not appear in the deck or in the app's
default view.** A judge following the deck would never reach it.

This is not a docs nit. It is the difference between *"here is our strongest
finding and the four ways we tried to break it"* and *"here are five gaps, none of
which is the one our appendix defends."*

The blocker is unchanged and still the lead's: **decide the shipping
configuration.** `REQ-E-02` carries the deck corrections; `docs/SLIDES.md` is
block-d's lane.

## Not verified in this rehearsal

- **Invariants 2, 3, 5** (never render an unverified quote; keep the full ranked
  list; state claim scope beside verdicts) — these need eyes on rendered pages,
  not an HTTP 200. `tests/test_app_safety.py` exists upstream and may already
  cover some; not audited here.
- **The offline path with networking physically off**, which the skill explicitly
  asks for. The app was started on a live machine.
- **The actual judge walkthrough** — nobody has read the five-minute script aloud
  against the live UI with a timer. That remains the single unrehearsed thing, and
  it is the half of the score that cannot be fixed by a document.
