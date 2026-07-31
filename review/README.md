# Competitor review

Per-repo teardowns of the other Silent Stakeholder hackathon entries — approach,
techniques, skill level, and what is worth taking or avoiding.

**Snapshot:** 2026-07-31 ~22:45 +04 (fourth pass, five competitors)
**Hackathon window:** 2026-07-31 11:40 → 2026-08-01 12:00

| File | Repo | Target | Threat |
|---|---|---|---|
| [animika.md](animika.md) | `animikaeliann/Silent-stakeholder-Fire` | Bluesky | **HIGH** ↑ |
| [arsengspeyan.md](arsengspeyan.md) | `arsengspeyan/Silent-Stakeholder` | PPSSPP | **HIGH** |
| [lilit.md](lilit.md) | `lilitkarapetyanofficial/silent-stakeholder-hackathon` | **WordPress Android** | Low |
| [nshany.md](nshany.md) | `nshany/silent-stakeholder` | any repo | Low |
| [srbuhi.md](srbuhi.md) | `Srbuhi01/horizonai-silent-stakeholder` | resolver (any) | Low |
| [TECHNIQUES.md](TECHNIQUES.md) | — | cross-cutting catalogue | — |

## Five-way scoreboard

| | nshany | arsengspeyan | lilit | srbuhi | **animika** | **us** |
|---|---|---|---|---|---|---|
| Commits | 8 | 16 | 14 | 3 | 11 | 55+ |
| Last commit | 12:41 *(10h idle)* | 22:30 | 22:35 | 20:14 | 22:35 | 22:38 |
| LOC | 438 | ~1,800 | ~1,500 | 298 | **1,160** | **8,286** |
| Tests | ~155 LOC | **0** | **0** | **0** | **13 passing** | **122** |
| Pipeline complete | yes* | **yes** | **yes** | no | **yes** | **yes** |
| Real ranked output | yes* | **yes** | yes† | no | **yes** | **yes** |
| Confidence from | LLM | formula | **LLM** | — | rubric | features, uncalibrated |
| Cross-source evidence | n/a | review+issue | review+issue | — | **enforced, 3/3** | **div = 0.0** |
| Quote verification | no | no | re-fetches source | — | no | **875/875 exact** |
| Falsification log | no | no | no | — | **yes, with reasons** | counts only |
| Verdict variety | n/a | 4 UP + 1 MIS | 1 MIS + 2 UP + 1 IGN | — | **3× UP only** | 2 MIS + 3 UP |
| Independent audit run | no | no | no | no | no | **2 gates** |
| Ships raw corpus | no | no | **yes** | no | **yes** | no |

\* different problem (roadmap-vs-code, no user reviews) †artifact still carries the previously-hardcoded confidence set

## Who leads, by aspect

| Aspect | Leader | Why |
|---|---|---|
| **Method discipline** | **animika** | Change-controlled spec, 2-source corroboration enforced, falsification log with real reasons, `rejected_alternative_explanations` per gap. Executed, not just specified. |
| **Need-statement quality** | **animika** | Specific user situations. Ours are categories from an eight-entry menu. |
| **Engineering rigor** | **us** | 122 tests, 875/875 quote verification, enum-constrained evidence, reproducibility proven byte-identical, two audit gates run and their failures published. |
| **Demo readiness** | **arsengspeyan** | Full pipeline, viewer, `DEFENSE.md` with exact numbers. |
| **Presentation** | **lilit** | Best UI; the number behind it is still the model's. |
| **Generality** | **srbuhi** | Only entry resolving an arbitrary app from a free-text query. |
| **Loop closure** | **nshany** | Only entry filing real tickets. Off-brief and idle 10h. |

**Overall: it is now a three-way race — animika, arsengspeyan, us.** animika made the largest jump of
the night (89 → 1,160 LOC in ~2h, with tests) and is the only competitor whose *method* is stricter
than ours. arsengspeyan remains the most demo-ready. We remain the most rigorously verified.

**What separates us:** verification nobody else has (875/875 quote spans, enum-constrained IDs,
two published audits) versus a narrative that still contradicts our own artifacts. Our machinery is
the best in the field; our story is the worst-maintained.

## Movement log

- **22:45** — **animika upgraded LOW → HIGH.** Shipped the entire spec in ~2h: 4-stage pipeline,
  13 passing tests, rejection log, API, dashboard. Only competitor with tests besides nshany.
  lilit → 14 commits: removed `analyzeLocally()`, but confidence is the model's again and the
  artifact still carries the old hardcoded numbers. arsengspeyan → 16 commits, all polish; still
  hardcoded merges, still zero tests. srbuhi idle since 20:14; nshany idle since 12:41.
- **21:00** — srbuhi and animika added. arsengspeyan → 13 commits (DEFENSE.md, viewer redesign).
- **19:45** — lilit downgraded MEDIUM-HIGH → LOW: tracked output produced by a hardcoded fallback.
- **17:40** — first pass, three competitors.

## Fairness note

Everything here is read from public repositories at the snapshot time. Every criticism cites a file
and line so it can be checked, and where a first pass got something wrong it is corrected in place
rather than quietly fixed. Several teams are ahead of us on specific techniques; those are marked
**Take this** and are the most useful part of this review.
