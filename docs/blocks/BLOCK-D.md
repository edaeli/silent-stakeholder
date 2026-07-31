# BLOCK D — Verification, demo, and the live defense

**Branch:** `block-d` · **Repo:** https://github.com/GEV44/silent-stakeholder

You own, and may write, **only** these:

- `src/verify.py`, `src/rank.py`, `src/run.py`
- `app.py`
- `examples/demo/` (you regenerate the stale fixture — it is yours)
- `tests/test_verify.py`, `tests/test_rank.py`, `tests/test_run.py`
- `docs/status/BLOCK-D.md` (yours alone)

Everything else belongs to another agent. `src/schema.py`, `src/config.py`,
`src/llm.py`, `src/io_utils.py`, `pyproject.toml` are **frozen** — if you need a
change there, write `docs/contracts/REQ-D-<n>-<slug>.md` and work around it. A
pre-commit hook will block out-of-lane commits.

---

## Mission

The demo is the half of the score that is not correctness. Judges will ask *"why
this one?"*, *"defend that number"*, and *"here's a gap you missed"* — and the UI
is what you answer with. There is also one bug here that is a genuine
credibility risk.

Read first: `.claude/skills/demo-ui/SKILL.md` and
`.claude/skills/defense-drill/SKILL.md`.

## Do these in order

1. **Fix the dangerous bug first.** `app.py` `artifact_dir()` sets `demo_mode`
   only when `out/top_gaps.json` is **absent**. But `scripts/verify.ps1` copies
   the synthetic 8-signal fixtures *into* `out/` — so the app happily renders 3
   fabricated gaps with **no warning at all**. We could show judges synthetic data
   as if it were real. That is not a UI nit; it is the kind of thing that ends a
   review.
   **Fix:** read `run_manifest.json` and show an unmissable DEMO banner whenever
   `mode == "demo_fixture"`. Do not infer demo state from file absence.
2. **Fix the empty scope caption.** `app.py` reads `scope["product"]`,
   `scope["signal_window"]`, `scope["roadmap_snapshot"]` — but
   `run.py:_artifact_scope` emits `package_name`, `repository`, `evidence_window`,
   `analysis_as_of`. Those three keys exist only in the *synthetic* manifest, so on
   a real run the caption renders blank. Read the real keys.
3. **Get Streamlit running** against real artifacts:
   `streamlit run app.py --server.port 8501`
4. **Build the <30-second live re-run.** When a judge names a gap we "missed", we
   must show it inside the **full ranked list** with its `s*`, its confidence, and
   which lens failed to fire. Keep COVERED rows reachable (`--include-covered`)
   for exactly this. A principled cut beats a claim of omniscience — but only if
   you can show it in under half a minute.
5. **Guarantee the offline path.** `python -m src.run demo` must work with the
   network **physically unplugged**. Test it that way on purpose, not in theory.
   It is the safety net if conference wifi dies mid-presentation.

## Never render an unverified quote

Every quote shown in the UI must carry a verified match against immutable source
text. If verification failed, show the failure — never the quote. The evidence
trace is the thing judges follow by hand; one unverified span visible on screen
undoes the whole anti-hallucination story.

## Definition of done

- DEMO banner is impossible to miss when fixtures are loaded
- Real runs render a correct scope caption
- Streamlit runs against the real WordPress artifacts
- The "gap you missed" flow takes <30s, rehearsed
- `python -m src.run demo` works with the network unplugged
- `$env:FIRECODE_OFFLINE="true"; python -m pytest -q` green; `ruff` clean

## What you must be able to defend on stage

The **whole system** — including stages you did not build — plus *"here's a gap
you missed."* You are the one holding the mouse, so every number on screen has to
be one you can decompose.

## Claim scope

Reviews are **2016–17**; the roadmap snapshot is **2026**; public issues are a
*planning proxy*, not proof of intent. The UI must say so where a verdict is
displayed. Phrase findings as "no matching artifact in the inspected public
scope", never "the team ignored this."
