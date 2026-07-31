# BLOCK B — Latent need quality

> ## ⚡ STATUS UPDATE (lead, after merge `26f172f`)
>
> The **admissibility gate and redundant-cluster merge already landed on `main`**
> (commit `824853e` + `tests/test_needs_friction.py`). Measured result on the
> real corpus: 34 needs → **6 needs, 6 distinct titles**, top gaps 4 → **5**, and
> a new need surfaced ("Flexible mobile formatting and customization").
> **Run `git fetch origin && git merge origin/main` FIRST, then verify instead of
> re-implementing.** Your remaining work:
>
> 1. One junk survivor still passes the gate: **"Reliable more"**. Kill the cause,
>    not the name.
> 2. Titles are still categories, not jobs — step 3 below is still open.
> 3. The `_OFFLINE_DOMAINS` expansion (step 4) is still open and is now the
>    highest-value item: more domains → richer symptom/job text → directly
>    improves the MISUNDERSTOOD verdict the lead is building.

**Branch:** `block-b` · **Repo:** https://github.com/GEV44/silent-stakeholder

You own, and may write, **only** these:

- `src/needs.py`
- `src/embedding.py`
- `tests/test_needs.py`
- `docs/status/BLOCK-B.md` (yours alone — update it as you go)

Everything else belongs to another agent. `src/schema.py`, `src/config.py`,
`src/llm.py`, `src/io_utils.py`, `pyproject.toml` are **frozen** — if you need a
change there, write `docs/contracts/REQ-B-<n>-<slug>.md` and work around it. A
pre-commit hook will block out-of-lane commits.

---

## Mission

You own the question that decides whether we win: **"is this a summarizer?"**

**Verified state as of the `a625923` run** (2,974 signals, deterministic backend).
Titles have improved a lot — the old "Reliable posts / Reliable upload" bag-of-words
labels are gone. But the duplication **moved rather than disappeared**:

```
34 needs  ->  only ~4 distinct titles
  "Lossless drafting and publishing"      x3
  "Recoverable media uploads"             x2
  "Unambiguous multi-site management"     x2
  "Dependable account and self-hosted access"
```

Two problems follow from that. First, 34 needs collapsing to 4 concepts means
clustering is over-fragmenting and the titles are being templated onto many
distinct clusters — a judge who opens `needs.json` sees the repetition
immediately. Second, four near-identical concepts cannot fill a top-5, which is
why the last run produced only **4** top gaps.

Your job is to make 34 clusters yield genuinely *distinct* needs, each phrased as
a job — and to prove each one is latent rather than merely frequent.

Read first: `.claude/skills/latent-need-method/SKILL.md` and
`.claude/skills/cluster-quality/SKILL.md`.

## Do these in order

1. **Switch to real semantic embeddings.** `sentence-transformers` is in
   `pyproject [all]`; use `BAAI/bge-small-en-v1.5`. Feature hashing cannot
   produce semantic clusters — it is the root cause of the labels above. Keep the
   `HashingEmbedder` fallback working so offline tests still pass.
2. **Switch clustering to `sklearn.cluster.HDBSCAN`.** It is already installed.
   **Do not install the standalone `hdbscan` package** — it needs a C compiler on
   Windows and will cost you an hour. Noise must stay noise; never force-assign a
   point to a cluster.
3. **Implement the seven latent lenses** from the `latent-need-method` skill as
   deterministic, inspectable rules. Record which fired for each need. These are
   what let us prove a need is *unspoken* rather than merely frequent — and they
   are what you will be asked to defend.
4. **Fix the 34-needs-to-4-titles collapse.** Two distinct fixes, do both:
   - *Merge* genuinely duplicate clusters by centroid cosine similarity, so 34
     clusters become the number of real concepts.
   - *Differentiate* the survivors. If two clusters are distinct enough to keep,
     their titles must differ. Identical titles on different clusters means the
     title is being generated from too little cluster-specific signal.
5. **Make titles real JTBD statements, not noun phrases.** "Recoverable media
   uploads" is a category, not a job. It should read like *"Finish a media upload
   on an unreliable connection without losing the post."* If a title could be
   pasted into a bug tracker as-is, it is a complaint — reframe it.
6. **Aim for 5 distinct top needs**, not 4. The brief asks for 3–5 and the last
   run could only produce 4 because so many concepts were duplicates.

## Working against real data

2,974 real signals and the baseline run are already in your clone:

```powershell
python -m src.run analyze --input-dir out/wordpress-open --out-dir out/block-b
```

Write your outputs to `out/block-b/` so you never collide with anyone.

## Definition of done

- `out/block-b/needs.json` has **no near-duplicate needs**
- Every top need reads as a **job**, not a complaint
- **≥2 lenses fire** on each of your top 5
- `$env:FIRECODE_OFFLINE="true"; python -m pytest -q` is green
- `python -m ruff check .` is clean

## What you must be able to defend on stage

> "Why is this a **latent** need and not just a frequent complaint?"

Write your answer as you go in `docs/status/BLOCK-B.md`. Include one need that is
**low frequency but high rank** — that single example is the most persuasive
evidence we are not a summarizer.

## Claim scope — applies to everything you write

Reviews are from **2016–17**; the roadmap snapshot is **2026**. Public issues are
a *planning proxy*, not proof of intent. Never phrase a finding as "the team
ignored this." Phrase it as what we actually observed in the inspected public
scope.
