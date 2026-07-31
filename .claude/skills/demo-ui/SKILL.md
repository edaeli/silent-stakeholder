---
name: demo-ui
description: Streamlit explorer conventions for this repo — the DEMO banner invariant, never rendering unverified quotes, the full ranked list, and the sub-30-second live re-run. Load before editing app.py or preparing the demo surface. Triggers: "app.py", "streamlit", "demo", "UI", "banner", "explorer", "dashboard", "live re-run", "gap you missed".
---

# Demo UI conventions

The explorer is what judges actually touch. It has to answer *"why this one?"*,
*"defend that number"*, and *"here's a gap you missed"* without you retreating to
a terminal.

## Invariant 1 — synthetic data must be impossible to mistake for real

The app has shipped a version where fixtures rendered with **no warning**,
because demo state was inferred from a file being *absent*. Anything that copies
fixtures into `out/` then silently looks real.

**Read the mode from `run_manifest.json`** and show an unmissable banner whenever
`mode == "demo_fixture"`. Never infer provenance from file absence. Showing
judges fabricated gaps as real findings is unrecoverable — it is worse than
having no demo.

## Invariant 2 — never render an unverified quote

Every visible quote must carry a verified match against immutable source text. If
verification failed, show the failure, not the text. The evidence trace is the
thing judges follow by hand; one unverified span on screen undoes the entire
anti-hallucination argument.

## Invariant 3 — always keep the full ranked list

The top-5 is the answer; the rest of the list is the *defense*. When a judge says
"you missed X", the winning move is to show X at rank #7 with its `s*`, its
confidence, and which lens failed to fire. That converts an attack into a
demonstration that the cut was principled.

Keep COVERED rows reachable (`--include-covered`) for exactly this. Never let the
UI imply the top-5 is everything considered.

## Invariant 4 — the live re-run is under 30 seconds

Rehearse it. If it takes two minutes, it will not happen on stage and the answer
becomes "we'd have to check", which reads as "we don't know".

## Invariant 5 — state the claim scope where verdicts appear

Reviews are 2016–17, the roadmap snapshot is 2026, and public issues are a
planning proxy. The UI must say so next to the verdict. Render
*"no matching artifact in the inspected public scope"* — never *"the team ignored
this."* Displaying the stronger claim is how you lose the rigor score.

## Show mechanism, not just output

Every number on screen should be decomposable in one click: confidence into its
features, rank into `confidence × priority proxy`, verdict into the similarity
values and the priority reasons that produced it. If a panel shows a number with
no way to open it, a judge will ask about exactly that number.

## Freeze before presenting

Generate artifacts with a pinned `--as-of` timestamp and commit them. Otherwise
recency-sensitive scores drift and yesterday's slide stops matching today's run —
in front of the judges.

And test the offline path with the network **physically unplugged**, not in
theory. It is the safety net when conference wifi fails.
