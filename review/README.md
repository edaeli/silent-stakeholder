# Competitor review

Per-repo teardowns of the other Silent Stakeholder hackathon entries — approach,
techniques, skill level, and what is worth taking or avoiding.

**Snapshot:** 2026-07-31 ~21:00 +04 (third pass, five competitors)
**Hackathon window:** 2026-07-31 11:40 → 2026-08-01 12:00

| File | Repo | Target | Threat |
|---|---|---|---|
| [arsengspeyan.md](arsengspeyan.md) | `arsengspeyan/Silent-Stakeholder` | PPSSPP | **HIGH** |
| [lilit.md](lilit.md) | `lilitkarapetyanofficial/silent-stakeholder-hackathon` | **WordPress Android** | Low |
| [nshany.md](nshany.md) | `nshany/silent-stakeholder` | any repo | Low |
| [srbuhi.md](srbuhi.md) | `Srbuhi01/horizonai-silent-stakeholder` | resolver (any) | Low |
| [animika.md](animika.md) | `animikaeliann/Silent-stakeholder-Fire` | Bluesky | Low (method: high) |
| [TECHNIQUES.md](TECHNIQUES.md) | — | cross-cutting catalogue | — |

## Five-way scoreboard

| | nshany | arsengspeyan | lilit | srbuhi | animika | **us** |
|---|---|---|---|---|---|---|
| Commits | 8 | 13 | 10 | 3 | 3 | 45+ |
| Last commit | 12:41 | 20:27 | 19:39 | 20:14 | **20:45** | 20:5x |
| LOC | 438 | ~1,800 | 1,456 | 298 | 89 | **8,286** |
| Tests | ~155 LOC | **0** | **0** | **0** | **0** | **122** |
| Pipeline complete | yes* | **yes** | yes† | no | no | **yes** |
| Real ranked output | yes* | **yes** | hardcoded | no | no | **yes** |
| Confidence from | LLM | formula | **source literals** | — | rubric (spec only) | features, uncalibrated |
| Evidence IDs | none | review + issue | review + issue | — | spec'd | enum-constrained + revalidated |
| Quote verification | no | no | re-fetches source | — | — | **875/875 exact** |
| Independent audit run | no | no | no | no | no | **2 gates** |
| Ships raw corpus | no | no | **yes** | no | **yes** | no |

\* different problem (roadmap-vs-code, no user reviews) †output produced by a hardcoded fallback

## Who leads, by aspect

| Aspect | Leader | Why |
|---|---|---|
| **Demo readiness** | **arsengspeyan** | Full 5-stage pipeline, real `gaps.json`, viewer, and a `DEFENSE.md` cheat sheet with exact numbers. Closest to a finished submission. |
| **Engineering rigor** | **us** | 122 tests, 875/875 quote verification, enum-constrained evidence, two independent audit gates actually run. Nobody else has a test file. |
| **Method/spec design** | **animika** | `SPEC.md` is change-controlled and requires 2-source corroboration, a rejection log, and `rejected_alternative_explanations`. Better designed than ours — attached to 89 LOC. |
| **Presentation** | **lilit**, arsengspeyan closing | Best UI, though the numbers behind it are literals in TypeScript source. |
| **Generality** | **srbuhi** | The only entry that resolves an arbitrary app from a free-text query. |
| **Loop closure** | **nshany** | The only entry that files real GitHub issues from its findings. Off-brief and stalled. |

**Overall: arsengspeyan leads.** They are the only competitor with a complete, honestly-derived,
demonstrable pipeline. Their weaknesses are real but narrow — hardcoded `MERGE_GROUPS`, a
"calibrated" score with no labels, and zero tests.

**We lead on rigor and are behind on story.** Our pipeline is deeper and audited; our *narrative*
is the weak part — `docs/SLIDES.md` still describes an earlier run and contradicts our own shipped
artifacts. That is a self-inflicted wound the others do not have, because most of them have no deck
at all.

## Movement log

- **21:00** — srbuhi and animika added. arsengspeyan → 13 commits (DEFENSE.md, milestone verdicts,
  viewer redesign); still hardcoded merges, still no tests. lilit unchanged since 19:39. nshany
  unchanged since 12:41 (~8h).
- **19:45** — lilit downgraded MEDIUM-HIGH → LOW: their tracked `output/analysis.json` is produced
  by a hardcoded fallback, `[88, 82, 78, 70]` matching source constants.
- **17:40** — first pass, three competitors.

## Fairness note

Everything here is read from public repositories at the snapshot time. Every criticism cites a file
and line so it can be checked, and where a first pass got something wrong it is corrected in place
rather than quietly fixed. Several teams are ahead of us on specific techniques; those are marked
**Take this** and are the most useful part of this review.
