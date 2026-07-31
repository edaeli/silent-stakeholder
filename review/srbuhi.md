# Srbuhi01/horizonai-silent-stakeholder

**Threat: LOW (early)** — the most *ambitious* framing in the field, the least built.

- Target: **no fixed app** — a resolver takes a free-text query and finds the app + repo
- Stack: Python; `src/ingest`, `src/processor`, `src/analyzer`, `src/models`
- 3 commits, 2 contributors (Srbuhi Pupuyan, Alina Virabyan), **298 LOC**, **zero tests**
- Started 15:20, last commit 20:14

## Approach — genuinely different from everyone else

The other four (and we) pick one app and hardcode it. This team built a **resolver**:

```
AppResolver.resolve(user_query)          src/ingest/resolver.py
SmartDatasetManager.find_best_match(q)   src/ingest/reviews_fetcher.py
fetch_all_reviews(query, fallback_package)
fetch_github_roadmap(repo_path)          src/ingest/github_fetcher.py
```

Type a product name, it searches `data/dataset_links.txt`, picks the best-matching dataset, finds
the GitHub repo, and falls back to scraping the Play Store when the dataset has no match.

That is a **product** rather than an analysis. If a judge says "now run it on my app," this is the
only entry that could. It is also the highest-variance bet: they are spending their build time on
resolution, which the rubric probably does not grade, instead of on the gap analysis, which it
certainly does.

## What is good

- **Cleanest module layout of any entry** — `ingest` / `processor` / `analyzer` / `models` with
  `schemas.py` separate. Better separation than several teams with 5× the code.
- **Generality is a real differentiator** and nobody else has it.
- **Graceful source fallback** (dataset → Play Store) shows they thought about missing data.
- Fixed circular imports early rather than living with them (commit 2).

## What is bad

- **`gap_engine.py` is the whole product and it is barely started.** 298 LOC total across ingest,
  processing, models *and* analysis. No output artifact exists.
- **Zero tests.**
- **No verdict taxonomy, no confidence, no evidence trace** visible yet — the three things the brief
  actually asks for.
- **`.env` is tracked in git.** It is currently **0 bytes**, so nothing has leaked. But the file is
  committed, so the next person to fill it in and run `git add -A` publishes their key. They do have
  a `.gitignore`; `.env` needs to be in it, and the file untracked.
- **Two contributors, three commits** — for a timed build, that is very little integrated work.

## Attack lines

1. "Show me a gap with its evidence IDs." — no such artifact exists yet.
2. "What decides IGNORED versus UNDER-PRIORITIZED?" — not implemented.
3. "Your `.env` is in the repo. What is your plan when someone commits a key into it?"

## What to take

- **The resolver idea**, if there is spare time — a `--app` that accepts a name and resolves the
  package and repo would answer "run it on my product" better than our `config/apps.json` join.
  Realistically this is post-hackathon work.
