# How to label `eval/labeling_worklist.json`

One paragraph first: you are looking at a **need** (a latent job a user is
trying to do, inferred from a cluster of reviews) next to one **candidate
roadmap item** (a real GitHub issue). Decide whether the cited need is
actually supported and whether this roadmap item materially covers it. You do
**not** see the model's own verdict or confidence anywhere in this file --
that's deliberate. Reading the model's guess first is what quietly inflates a
calibration curve into meaning nothing (`.claude/skills/labeling-protocol`).

Block-e's lane is `docs/` and `eval/*.json` **data** only -- no `.py`
(`docs/blocks/BLOCK-E.md`) -- so this worklist ships as JSON, not a
spreadsheet. Open it in any editor or a JSON-aware viewer; each entry under
`"pairs"` is one row.

## Fields you fill in

For each pair, fill your own `reviewer1` **or** `reviewer2` object (agree
ahead of time who is reviewer 1 and who is reviewer 2 -- both must label every
row independently, so don't split the list in half):

| Field | Values | Meaning |
|---|---|---|
| `need_supported` | `true` / `false` | Do `latent_need`/`jtbd`/`symptom` plausibly reflect a real, coherent need (not mixed praise, not two unrelated complaints mashed together)? |
| `public_artifact_match` | `"none"` / `"partial"` / `"material"` | How much does *this* roadmap item actually cover that need -- judged from its title/body/labels, not its milestone. |
| `public_claim_defensible` | `true` / `false` | If we said "the public roadmap does X about this need" on stage, could we defend it from this item's text alone? |
| `verdict` | `"IGNORED"` / `"UNDER-PRIORITIZED"` / `"MISUNDERSTOOD"` / `"COVERED"` | Your own independent verdict guess -- not a copy of anything, there is nothing to copy from. |
| `notes` | free text | Required on any row that isn't obvious. These notes become the live-defense answer for that pair. |

Leave `adjudicated_verdict` / `adjudicated_notes` at `null` -- that's filled in
afterward, together, only after both reviewers have labeled independently and
compared.

## Process (`docs/blocks/BLOCK-E.md`, `.claude/skills/labeling-protocol`)

1. Both reviewers label all pairs independently. Do not discuss while labeling.
2. Compare. Calculate raw agreement (rows where `verdict` matches) before any discussion.
3. High disagreement doesn't mean either of you was careless -- it means a
   verdict definition is ambiguous. Fix the definition, then keep going;
   don't silently paper over it row by row.
4. For disagreements, adjudicate together and fill `adjudicated_verdict` +
   `adjudicated_notes`. Never overwrite `reviewer1` / `reviewer2` -- the
   original independent labels must stay visible.
5. Some pairs are `"_pair_kind": "distractor_unscored"` in the *hidden* answer
   key only (a need next to a roadmap item the model never matched it to) --
   you can't tell which from the worklist itself, which is the point: label
   every row the same way. These exist to cover the low-similarity end of the
   range; expect several of them to land on `IGNORED` / `public_artifact_match: "none"`.

## The must-ship: 100% MISUNDERSTOOD adjudication

> **The blank sheet for this now exists: `eval/misunderstood_adjudication_blind.json`.**
> Three rows ready to adjudicate, coverage numbers / verdict mechanism / both AI
> pre-reviews deliberately withheld. Three more rows are blocked on block-d
> handing over their `--llm` run's gap objects. Start there rather than here — it
> is ~20 minutes and it is the deliverable the project calls a must-ship.


Separate from the 30-pair worklist above, **every shipped MISUNDERSTOOD
verdict** gets one additional, blind question (`docs/blocks/BLOCK-E.md`):

> "Does this issue address what the user is trying to DO, or only what they
> reported happening?" -> `job` / `symptom_only` / `neither`

This is the higher-priority deliverable -- bulk calibration is the
nice-to-have, 100%-adjudicated MISUNDERSTOOD verdicts is the must-ship. See
`docs/MISUNDERSTOOD_REVIEW.md` for the hand-check done so far.

## v2 — distractors are now near-misses, not gimmes (2026-08-01)

**v1 was a bad labelling set and hand-running three rows proved it.** Distractors
were sampled uniformly from all 774 roadmap items, so nearly every one landed at
near-zero similarity and was trivially `none`. Six real matches, twenty-four
gimmes. The `labeling-protocol` skill warns about exactly that: *"a label set
drawn only from confident, obvious rows teaches you nothing about the 0.5 bucket
— which is exactly where a judge will probe."*

**v2 draws each need's distractors from cosine ranks 2–50**, using the pipeline's
own `need_latent_text` / `roadmap_text` and the same embedder, so every row is a
pairing the retrieval considered plausible. Measured spread: **cosine 0.548–0.749,
median 0.622** — against v1's near-zero.

The model's own match now sits camouflaged among near-misses, so there is no
pattern to game. Example of an informative row: *"recover individual failures
without restarting"* against *"Media — make sure errors are **reported** as we
expect"*. Reporting is not recovery — that is the symptom-versus-job judgement
this project rests on, and a human answering it tells us something.

⚠️ **The answer key now lives outside the repository.** `eval/STATUS.md` was right
that a filename is not an access control. The stale v1 key
(`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json`) is **still committed and now
also wrong** — it answers a worklist that no longer exists. It should be removed;
block-e has not deleted it because deletions are the repo owner's call.

## Current status of `eval/labeling_worklist.json`

**9 pairs**, generated from `examples/demo/gaps.json` -- a synthetic fixture
(`"mode": "demo_fixture"`), not real WordPress review/roadmap data. It proves
the process works end to end and gives something concrete to practice on. It
is **not** a 30-label calibration set and nothing labeled from it should be
merged into a real `eval/dev_labels.json`.

Regenerate it once a real `out/gaps.json` + `out/roadmap.json` exist. The
generator is intentionally **not** committed to this repo (block-e may not
commit `.py`); it's reproduced in full below so anyone can run or re-derive it
-- save it locally and run:

```
python3 build_worklist.py \
  --gaps out/gaps.json --roadmap out/roadmap.json --needs out/needs.json \
  --out eval/labeling_worklist.json \
  --answer-key eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json \
  --target 30
```

This overwrites `eval/labeling_worklist.json` and
`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` (a separate file --
literally don't open it until after you've labeled; it holds the model's own
verdict/confidence per pair for later agreement scoring).

<details>
<summary><code>build_worklist.py</code> (reference implementation, not committed)</summary>

```python
"""Reads gaps.json (+ roadmap.json, + optionally needs.json for `symptom`) and
emits a blind worklist: no model verdict/confidence visible on any pair
(labeling-protocol skill's contamination rule). Each need is paired with its
model-matched roadmap item plus a few random unmatched roadmap items
("distractors") to cover the low-similarity end of the range too.
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any


def load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def index_roadmap(roadmap_doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {item["id"]: item for item in roadmap_doc.get("roadmap", [])}


def index_needs(needs_doc: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    if not needs_doc:
        return {}
    items = needs_doc.get("needs", needs_doc.get("latent_needs", []))
    return {item["id"]: item for item in items}


def _priority_str(item: dict[str, Any]) -> str:
    priority = item.get("priority")
    if isinstance(priority, dict):
        return priority.get("tier", "unspecified")
    return priority or "unspecified"


def roadmap_summary(item: dict[str, Any]) -> dict[str, str]:
    return {
        "roadmap_id": item.get("id", ""),
        "roadmap_title": item.get("title", ""),
        "roadmap_body": (item.get("body") or "")[:400],
        "roadmap_labels": item.get("labels") or [],
        "roadmap_milestone": item.get("milestone") or "(none)",
        "roadmap_priority": _priority_str(item),
    }


def build_pairs(gaps, roadmap_by_id, needs_by_id, rng, distractors_per_need):
    pairs = []
    all_roadmap_ids = list(roadmap_by_id)
    for gap in gaps:
        need_id = gap["need_id"]
        latent_need = gap.get("latent_need", "")
        jtbd = gap.get("jtbd", "")
        symptom = needs_by_id.get(need_id, {}).get("symptom") or gap.get("symptom", "")
        matched_id = gap.get("matched_roadmap_id")

        if matched_id and matched_id in roadmap_by_id:
            pairs.append({
                "need_id": need_id, "latent_need": latent_need, "jtbd": jtbd,
                "symptom": symptom, **roadmap_summary(roadmap_by_id[matched_id]),
                "_model_verdict": gap.get("verdict"),
                "_model_confidence": gap.get("calibrated_confidence", gap.get("confidence")),
                "_pair_kind": "model_matched",
            })

        distractor_candidates = [rid for rid in all_roadmap_ids if rid != matched_id]
        rng.shuffle(distractor_candidates)
        for rid in distractor_candidates[:distractors_per_need]:
            pairs.append({
                "need_id": need_id, "latent_need": latent_need, "jtbd": jtbd,
                "symptom": symptom, **roadmap_summary(roadmap_by_id[rid]),
                "_model_verdict": None, "_model_confidence": None,
                "_pair_kind": "distractor_unscored",
            })
    return pairs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gaps", type=Path, required=True)
    parser.add_argument("--roadmap", type=Path, required=True)
    parser.add_argument("--needs", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=Path("eval/labeling_worklist.json"))
    parser.add_argument(
        "--answer-key", type=Path,
        default=Path("eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json"),
    )
    parser.add_argument("--target", type=int, default=30)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--distractors-per-need", type=int, default=2)
    args = parser.parse_args()

    gaps_doc = load_json(args.gaps)
    roadmap_doc = load_json(args.roadmap)
    needs_doc = load_json(args.needs) if args.needs and args.needs.exists() else None

    gaps = gaps_doc.get("gaps", gaps_doc if isinstance(gaps_doc, list) else [])
    roadmap_by_id = index_roadmap(roadmap_doc)
    needs_by_id = index_needs(needs_doc)

    rng = random.Random(args.seed)
    pairs = build_pairs(gaps, roadmap_by_id, needs_by_id, rng, args.distractors_per_need)
    rng.shuffle(pairs)

    if len(pairs) > args.target:
        pairs = pairs[: args.target]

    answer_key = {}
    worklist = {
        "schema_version": "1.0",
        "instructions": "See docs/LABELING_INSTRUCTIONS.md before filling this in.",
        "pairs": [],
    }
    for i, pair in enumerate(pairs, start=1):
        pair_id = f"P{i:03d}"
        answer_key[pair_id] = {
            "need_id": pair["need_id"], "roadmap_id": pair["roadmap_id"],
            "model_verdict": pair["_model_verdict"],
            "model_confidence": pair["_model_confidence"],
            "pair_kind": pair["_pair_kind"], "source_gaps_file": str(args.gaps),
        }
        worklist["pairs"].append({
            "pair_id": pair_id,
            "need_id": pair["need_id"],
            "latent_need": pair["latent_need"],
            "jtbd": pair["jtbd"],
            "symptom": pair["symptom"],
            "roadmap_id": pair["roadmap_id"],
            "roadmap_title": pair["roadmap_title"],
            "roadmap_body": pair["roadmap_body"],
            "roadmap_labels": pair["roadmap_labels"],
            "roadmap_milestone": pair["roadmap_milestone"],
            "roadmap_priority": pair["roadmap_priority"],
            "reviewer1": {
                "need_supported": None, "public_artifact_match": None,
                "public_claim_defensible": None, "verdict": None, "notes": "",
            },
            "reviewer2": {
                "need_supported": None, "public_artifact_match": None,
                "public_claim_defensible": None, "verdict": None, "notes": "",
            },
            "adjudicated_verdict": None,
            "adjudicated_notes": "",
        })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(worklist, indent=2) + "\n")
    args.answer_key.write_text(json.dumps(answer_key, indent=2, sort_keys=True) + "\n")

    print(f"Wrote {len(worklist['pairs'])} pairs to {args.out}")
    print(f"Wrote hidden answer key to {args.answer_key}")
    if len(worklist["pairs"]) < args.target:
        print(
            f"WARNING: only {len(worklist['pairs'])} pairs available from {args.gaps} "
            f"(target was {args.target}). Re-run against a real out/gaps.json."
        )


if __name__ == "__main__":
    main()
```

</details>

## Why this file is safe to hand around / commit

It only contains paraphrased `latent_need` / `jtbd` / `symptom` text (never a
verbatim review quote) plus public GitHub issue title/body/labels. No raw
review text crosses into this file, so it doesn't trip the redistribution
concern in the root `CLAUDE.md` even once it's built from real data, and it
stays inside `docs/`'s rule 3 (no raw review text beyond short verified spans).
