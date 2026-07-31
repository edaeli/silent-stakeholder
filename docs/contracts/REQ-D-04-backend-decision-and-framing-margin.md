# REQ-D-04 — pin the release embedding backend, and report the framing margin

**Filed by:** block-d
**Date:** 2026-07-31
**Owner:** lead (`config/pipeline.json`, `src/gaps.py`, `src/confidence.py`)
**Severity:** decides the headline result; currently ambiguous in three documents

## 1. The backend is undecided, and it changes the answer

Measured today on the real corpus (2,974 signals / 774 roadmap items, offline,
identical thresholds, only `--embedding` differs):

| backend | needs | IGNORED | UNDER-PRIORITIZED | MISUNDERSTOOD |
|---|---|---|---|---|
| `hashing` | 5 | 2 | 3 | **0** |
| `sentence-transformers` (`BAAI/bge-small-en-v1.5`) | 6 | 0 | 4 | **2** |

Both MISUNDERSTOOD under sentence-transformers are framing-backed, deterministic,
`DEFENSIBLE`, non-borderline, with 139 and 398 verified quotes. Hand-reviewed in
`docs/MISUNDERSTOOD_REVIEW.md`.

Three documents currently disagree about which backend ships:

- `config/pipeline.json` — `"backend": "hashing"`, noted as *"Shipped runs use
  hashing so results are byte-reproducible with no model download."*
- `REQ-main-4` — *"the shipped run … pins `embedding.model =
  BAAI/bge-small-en-v1.5`"*, and its sensitivity table is built on
  sentence-transformers being the reference.
- `review/TECHNIQUES.md` — *"We have the real embedder — demo it, never the
  fallback."*

**The decision must be recorded, and it must not be made by looking at which
backend produces MISUNDERSTOOD.** `review/gpt_rewews/integration-backlog.md`
prohibits exactly that: *"Do not choose a threshold, merge, or exclusion after
seeing which value creates a nicer result."* Whichever way it goes, the
sensitivity table above is the honest artifact and should be presented.

> **Correction (same day).** An earlier revision of this file claimed
> `sentence-transformers` was not a pinned dependency. **That was wrong.** It is
> declared as `sentence-transformers>=3.3,<6` in both the `nlp` and `all` extras
> of `pyproject.toml`, and `requirements.txt` is `-e .[all]`. Block-d's
> environment was built with `pip install -e .` (base dependencies only) and then
> patched package-by-package as each import failed, so the real embedder was
> absent from every block-d run until it was noticed. **The dependency
> declaration was correct; the environment was not.** No pyproject change is
> required.
>
> Operational note that does stand: the release machine must have the
> `BAAI/bge-small-en-v1.5` weights **cached before the demo**. The model
> downloads from the HF Hub on first use, so a cold machine on conference wifi
> is a live failure. Setup is `pip install -r requirements.txt`, not
> `pip install -e .`.

## 2. `verdict_stability` measures the wrong margin for MISUNDERSTOOD

Both sentence-transformers MISUNDERSTOOD rows report `verdict_stability.borderline:
false`, because that field measures distance to the `low` **similarity** gate.

But MISUNDERSTOOD is not decided by similarity. It is decided by one-sided
coverage against `framing_coverage = 0.5`. For `G3775ca1ab59e`:

```
symptom_coverage 0.517   (needs >= 0.50)
job_coverage     0.469   (needs <  0.50)   <- 0.031 from failing the test
```

That verdict is one small vocabulary change away from disappearing, and every
stability field on the row says `stable`. A judge who asks *"how close is this to
not being MISUNDERSTOOD?"* would get a misleading answer from the artifact.

**Asked for:** when the framing gate decides the verdict, report the coverage
margins — `symptom_coverage - framing_coverage` and
`framing_coverage - job_coverage` — and let `borderline` reflect the smaller of
them. The governing gate should be named `framing_coverage`, not `low`.

The data is already computed in `evaluate_framing`; only the stability summary
needs to consume it.

## Why this matters for the defense

The current UI warns "borderline" on rows whose *ranking* could shift, and stays
silent on rows whose *verdict* could vanish. That is backwards for the verdict
the whole method exists to produce.
