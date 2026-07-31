# Release checklist

## Automated

- [ ] `scripts/verify.ps1` passes.
- [ ] Real ingest records API version, retrieval time, scope, hashes, and dropped PR count.
- [ ] Every top-gap ID and quote passes validation.
- [ ] Streamlit opens cached artifacts with networking disabled.
- [ ] Secret scan is clean.

## Research claim

- [ ] Run mode is explicit.
- [ ] Current mode uses recent evidence.
- [ ] Historical archive mode uses all-state GitHub data.
- [ ] Public states are used in the presentation; internal intent is not claimed.
- [ ] Dataset license/reuse decision is documented.
- [ ] Raw reviews and processed artifacts containing verbatim reviews are not redistributed.
- [ ] “Shipped” claims have implementation/release proof.

## Models and scoring

- [ ] Model, SDK, API, location, sampling count, seed, input/config hashes, and
  prompt/schema adapter source hash are pinned in the manifest.
- [ ] Live structured-output smoke test passes.
- [ ] Need and roadmap-match evaluation sets are held out.
- [ ] Threshold sensitivity and cluster stability are reported.
- [ ] Evidence score is not shown as a percentage.
- [ ] Probability language is backed by cross-fitted/held-out calibration metrics and enough labels.

## Demo

- [ ] Synthetic demo is visibly marked.
- [ ] Real exploratory output is visibly scoped and called uncalibrated.
- [ ] Top results are distinct.
- [ ] Evidence, confidence, challenge, and provenance tabs work.
- [ ] The team rehearses `docs/DEFENSE_PLAYBOOK.md`.
