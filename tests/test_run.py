from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.run import PipelineError, _calibration_labels, _rank_uncalibrated, main


def test_demo_copies_self_describing_artifacts(tmp_path: Path) -> None:
    assert main(["demo", "--out-dir", str(tmp_path)]) == 0
    manifest = json.loads((tmp_path / "run_manifest.json").read_text(encoding="utf-8"))
    gaps = json.loads((tmp_path / "top_gaps.json").read_text(encoding="utf-8"))
    assert manifest["mode"] == "demo_fixture"
    assert gaps["mode"] == "demo_fixture"


def test_uncalibrated_ranking_is_explicit() -> None:
    gap = {
        "id": "G0001",
        "verdict": "IGNORED",
        "critique": "DEFENSIBLE",
        "opportunity_score": 10.0,
        "metadata": {"raw_confidence": 0.7},
    }
    ranked = _rank_uncalibrated([gap], top_k=5)
    assert ranked[0]["rank_score"] == 7.0
    assert "not a probability" in ranked[0]["why_rank"]
    assert ranked[0]["metadata"]["rank_basis"] == "uncalibrated_score_not_probability"


def test_example_labels_cannot_calibrate(tmp_path: Path) -> None:
    label_path = tmp_path / "labels.json"
    label_path.write_text(
        json.dumps({"status": "EXAMPLE_ONLY_NOT_FOR_CALIBRATION", "labels": []}),
        encoding="utf-8",
    )
    with pytest.raises(PipelineError, match="example label"):
        _calibration_labels(label_path, [], minimum=1)

