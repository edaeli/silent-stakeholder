"""Build a human-labeling worklist from a gap run, per the labeling-protocol skill.

Reads gaps.json (+ roadmap.json, + optionally needs.json for the `symptom` field)
and emits a flat CSV that a human can label without ever seeing the model's own
verdict or confidence -- reading the prediction first is what silently ruins a
reliability curve (see eval/CLAUDE.md and docs/labeling-protocol).

Each need is paired with its model-matched roadmap item, plus a few random
*unmatched* roadmap items ("distractors") so the labeled set also covers the
low-similarity end of the range, not just confident rows.

Usage:
    python -m eval.build_worklist \
        --gaps out/gaps.json --roadmap out/roadmap.json --needs out/needs.json \
        --out eval/labeling_worklist.csv --target 30

With no arguments it falls back to examples/demo/{gaps,roadmap}.json -- the only
data on disk before a real ingest + pipeline run exists. Re-run this exact
command against the real out/*.json once M1-M3 have produced one.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path
from typing import Any

VISIBLE_COLUMNS = [
    "pair_id",
    "need_id",
    "latent_need",
    "jtbd",
    "symptom",
    "roadmap_id",
    "roadmap_title",
    "roadmap_body",
    "roadmap_labels",
    "roadmap_milestone",
    "roadmap_priority",
    # Two independent reviewers per docs/ANNOTATION_GUIDE.md -- fill both before
    # comparing. Never overwrite an original label; the adjudicated_* columns are
    # a separate, later step.
    "reviewer1_need_supported",
    "reviewer1_public_artifact_match",
    "reviewer1_public_claim_defensible",
    "reviewer1_verdict",
    "reviewer1_notes",
    "reviewer2_need_supported",
    "reviewer2_public_artifact_match",
    "reviewer2_public_claim_defensible",
    "reviewer2_verdict",
    "reviewer2_notes",
    "adjudicated_verdict",
    "adjudicated_notes",
]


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
        "roadmap_labels": ", ".join(item.get("labels") or []),
        "roadmap_milestone": item.get("milestone") or "(none)",
        "roadmap_priority": _priority_str(item),
    }


def build_pairs(
    gaps: list[dict[str, Any]],
    roadmap_by_id: dict[str, dict[str, Any]],
    needs_by_id: dict[str, dict[str, Any]],
    rng: random.Random,
    distractors_per_need: int,
) -> list[dict[str, Any]]:
    pairs: list[dict[str, Any]] = []
    all_roadmap_ids = list(roadmap_by_id)

    for gap in gaps:
        need_id = gap["need_id"]
        latent_need = gap.get("latent_need", "")
        jtbd = gap.get("jtbd", "")
        symptom = needs_by_id.get(need_id, {}).get("symptom") or gap.get("symptom", "")
        matched_id = gap.get("matched_roadmap_id")

        if matched_id and matched_id in roadmap_by_id:
            pairs.append(
                {
                    "need_id": need_id,
                    "latent_need": latent_need,
                    "jtbd": jtbd,
                    "symptom": symptom,
                    **roadmap_summary(roadmap_by_id[matched_id]),
                    "_model_verdict": gap.get("verdict"),
                    "_model_confidence": gap.get("calibrated_confidence", gap.get("confidence")),
                    "_pair_kind": "model_matched",
                }
            )

        distractor_candidates = [rid for rid in all_roadmap_ids if rid != matched_id]
        rng.shuffle(distractor_candidates)
        for rid in distractor_candidates[:distractors_per_need]:
            pairs.append(
                {
                    "need_id": need_id,
                    "latent_need": latent_need,
                    "jtbd": jtbd,
                    "symptom": symptom,
                    **roadmap_summary(roadmap_by_id[rid]),
                    "_model_verdict": None,
                    "_model_confidence": None,
                    "_pair_kind": "distractor_unscored",
                }
            )

    return pairs


def default_gaps_path() -> Path:
    for candidate in (Path("out/gaps.json"), Path("examples/demo/gaps.json")):
        if candidate.exists():
            return candidate
    raise SystemExit("No gaps.json found on disk; pass --gaps explicitly.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--gaps", type=Path, default=None)
    parser.add_argument("--roadmap", type=Path, default=None)
    parser.add_argument("--needs", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=Path("eval/labeling_worklist.csv"))
    parser.add_argument(
        "--answer-key",
        type=Path,
        default=Path("eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json"),
    )
    parser.add_argument("--target", type=int, default=30)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--distractors-per-need", type=int, default=2)
    args = parser.parse_args()

    gaps_path = args.gaps or default_gaps_path()
    roadmap_path = args.roadmap or gaps_path.parent / "roadmap.json"
    needs_path = args.needs

    gaps_doc = load_json(gaps_path)
    roadmap_doc = load_json(roadmap_path)
    needs_doc = load_json(needs_path) if needs_path and needs_path.exists() else None

    gaps = gaps_doc.get("gaps", gaps_doc if isinstance(gaps_doc, list) else [])
    roadmap_by_id = index_roadmap(roadmap_doc)
    needs_by_id = index_needs(needs_doc)

    rng = random.Random(args.seed)
    pairs = build_pairs(gaps, roadmap_by_id, needs_by_id, rng, args.distractors_per_need)
    rng.shuffle(pairs)  # never leave "matched" pairs grouped -- that itself leaks the prediction

    if len(pairs) > args.target:
        pairs = pairs[: args.target]

    answer_key: dict[str, Any] = {}
    rows: list[dict[str, str]] = []
    for i, pair in enumerate(pairs, start=1):
        pair_id = f"P{i:03d}"
        answer_key[pair_id] = {
            "need_id": pair["need_id"],
            "roadmap_id": pair["roadmap_id"],
            "model_verdict": pair["_model_verdict"],
            "model_confidence": pair["_model_confidence"],
            "pair_kind": pair["_pair_kind"],
            "source_gaps_file": str(gaps_path),
        }
        row = {col: "" for col in VISIBLE_COLUMNS}
        row.update(
            {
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
            }
        )
        rows.append(row)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=VISIBLE_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    args.answer_key.write_text(json.dumps(answer_key, indent=2, sort_keys=True) + "\n")

    print(f"Wrote {len(rows)} pairs to {args.out}")
    print(f"Wrote hidden answer key to {args.answer_key} -- do not open before labeling.")
    if len(rows) < args.target:
        print(
            f"WARNING: only {len(rows)} pairs available from {gaps_path} (target was "
            f"{args.target}). This source has too few needs/roadmap items for a full "
            "30-pair set. Re-run this command against a real out/gaps.json once "
            "ingestion (M1) and a real M2/M3 run exist."
        )


if __name__ == "__main__":
    main()
