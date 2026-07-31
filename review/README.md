# Competitor review

Per-repo teardowns of the other Silent Stakeholder hackathon entries — approach,
techniques, skill level, and what is worth taking or avoiding.

**Snapshot:** 2026-07-31 ~19:45 +04 (second pass)
**Hackathon window:** 2026-07-31 11:40 → 2026-08-01 12:00

| File | Repo | Target | Threat |
|---|---|---|---|
| [arsengspeyan.md](arsengspeyan.md) | `arsengspeyan/Silent-Stakeholder` | PPSSPP | **High** |
| [lilit.md](lilit.md) | `lilitkarapetyanofficial/silent-stakeholder-hackathon` | **WordPress Android** | Low ↓ |
| [nshany.md](nshany.md) | `nshany/silent-stakeholder` | any repo | Low |
| [TECHNIQUES.md](TECHNIQUES.md) | — | cross-cutting catalogue | — |

## Movement since 17:40

- **lilit: downgraded MEDIUM-HIGH → LOW.** 3 → 10 commits, but their tracked
  `output/analysis.json` is produced by a hardcoded fallback: five pre-written
  gaps with literal confidence values (88/82/78/75/70) in
  `latent-need-detector.ts`. Output topics are a strict subset of the source
  constants. Corpus still committed, and now ~29k lines larger.
- **arsengspeyan: unchanged since 17:28** (~2h). Still the top threat.
- **nshany: unchanged since 12:41** (~7h). Effectively stalled.

The narrative comparison lives in [`../docs/COMPETITOR_REVIEW.md`](../docs/COMPETITOR_REVIEW.md).
These files are the detailed backing.

## At a glance

| | nshany | arsengspeyan | lilit | **us** |
|---|---|---|---|---|
| Language | Python | Python | TypeScript | Python |
| LLM | Claude opus-5 | Claude sonnet-4-6 | **Gemini** | **Gemini** |
| Commits | 8 | 10 | 3 | 40 |
| Last commit | 12:41 *(stalled)* | 17:28 | 17:25 | 16:14 |
| LOC | 438 | 1,596 | 1,456 | 8,286 |
| Tests | ~155 LOC | **0** | **0** | **82 passing** |
| Clustering | none | ST + UMAP + HDBSCAN | Jaccard, greedy | embeddings + fallback |
| Confidence from | LLM | formula | **LLM** | features + calibration |
| Dedup | n/a | **hardcoded** | none | algorithmic |
| Ships raw corpus | no | no | **yes** | no |

## How to read the threat column

Threat is *velocity × method soundness × overlap with our story*, not polish.
nshany has the most finished product and the lowest threat, because they are
answering a different question. arsengspeyan is the highest threat because they
are on our exact method and shipped four pipeline stages in one afternoon.

## Fairness note

Everything here is read from public repositories at the snapshot time above.
Every criticism cites a file and line so it can be checked, and where I got
something wrong on a first pass I have said so rather than quietly fixing it.
Several of these teams are ahead of us on specific techniques; those are marked
**Take this** and are the most useful part of the review.
