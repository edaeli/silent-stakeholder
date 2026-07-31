from __future__ import annotations

from datetime import UTC, datetime

import numpy as np
import pytest

from src.confidence import (
    ConfidenceConfig,
    ProbabilityCalibrator,
    brier_score,
    calibration_metrics,
    confidence_features,
    cross_fitted_calibration,
    expected_calibration_error,
    plot_reliability,
    raw_confidence,
    score_gaps,
)


def _gap():
    return {
        "id": "G0001",
        "need_id": "N0001",
        "evidence": {"signal_ids": ["S0001", "S0002"], "quotes": []},
        "metadata": {},
    }


def _signals():
    return [
        {
            "id": "S0001",
            "source": "review",
            "rating": 1,
            "timestamp": "2026-01-01T00:00:00Z",
        },
        {
            "id": "S0002",
            "source": "ticket",
            "rating": 2,
            "timestamp": "2025-01-01T00:00:00Z",
        },
    ]


def _need():
    return {
        "id": "N0001",
        "metadata": {
            "mean_sentiment_intensity": 0.8,
            "self_consistency": 0.75,
            "llm_samples": 3,
        },
    }


def test_all_confidence_features_are_mechanistic_unit_values():
    features = confidence_features(
        _gap(),
        signals=_signals(),
        need=_need(),
        as_of=datetime(2026, 1, 1, tzinfo=UTC),
    )
    assert set(features) == {"vol", "div", "sent", "rec", "cons", "selfc", "agree"}
    assert all(0 <= value <= 1 for value in features.values())
    assert features["div"] > 0
    assert features["sent"] == 0.8
    assert features["selfc"] == 0.75
    assert features["cons"] == 0.75


def test_harmonic_fusion_penalizes_low_self_consistency():
    base = {name: 0.9 for name in ("vol", "div", "sent", "rec", "cons", "selfc", "agree")}
    high = raw_confidence(base, config=ConfidenceConfig(fusion="harmonic"))
    base["selfc"] = 0.1
    low = raw_confidence(base, config=ConfidenceConfig(fusion="harmonic"))
    assert low < high


def test_platt_and_isotonic_calibrators_return_probabilities():
    scores = np.linspace(0.05, 0.95, 40)
    labels = (scores > 0.55).astype(int)
    isotonic = ProbabilityCalibrator(method="auto", isotonic_min_samples=30).fit(
        scores, labels
    )
    assert isotonic.method_ == "isotonic"
    predicted = isotonic.predict([0.1, 0.9])
    assert predicted[0] <= predicted[1]
    assert np.all((predicted >= 0) & (predicted <= 1))

    platt = ProbabilityCalibrator(method="auto", isotonic_min_samples=100).fit(
        scores[10:30], labels[10:30]
    )
    assert platt.method_ == "platt"


def test_calibration_metrics_match_known_values_and_plot(tmp_path):
    labels = [0, 0, 1, 1]
    probabilities = [0.1, 0.2, 0.8, 0.9]
    assert brier_score(labels, probabilities) == np.mean([0.01, 0.04, 0.04, 0.01])
    assert expected_calibration_error(labels, probabilities, n_bins=2) == pytest.approx(0.15)
    metrics = calibration_metrics(labels, probabilities, n_bins=2)
    assert metrics["n"] == 4
    target = plot_reliability(labels, probabilities, tmp_path / "calibration.png", n_bins=2)
    assert target.exists()
    assert target.stat().st_size > 0


def test_reported_calibration_metrics_are_cross_fitted():
    scores = np.linspace(0.05, 0.95, 20)
    labels = (scores > 0.5).astype(int)
    probabilities, metrics, final_calibrator = cross_fitted_calibration(
        scores,
        labels,
        method="platt",
        n_splits=4,
        n_bins=4,
    )
    assert len(probabilities) == len(labels)
    assert metrics["evaluation"] == "cross-fitted"
    assert metrics["folds"] == 4
    assert final_calibrator.method_ == "platt"


def test_score_gaps_attaches_features_provenance_and_calibrated_value():
    gap = {
        **_gap(),
        "latent_need": "Reliable export",
        "jtbd": "Export safely",
        "kano_class": "basic",
        "verdict": "IGNORED",
        "matched_roadmap_id": "R0001",
        "similarity": 0.1,
        "symptom_similarity": 0.1,
        "latent_similarity": 0.1,
        "calibrated_confidence": None,
        "opportunity_score": 12,
        "rank_score": None,
        "critique": None,
        "why_rank": None,
    }
    scored = score_gaps([gap], signals=_signals(), needs=[_need()])
    assert len(scored) == 1
    assert scored[0]["calibrated_confidence"] is None
    assert set(scored[0]["features"]) == {
        "vol",
        "div",
        "sent",
        "rec",
        "cons",
        "selfc",
        "agree",
    }
    assert "raw_confidence" in scored[0]["metadata"]
    assert (
        scored[0]["metadata"]["confidence_status"]
        == "uncalibrated_evidence_score_not_probability"
    )
    assert scored[0]["metadata"]["evidence_score"] == scored[0]["metadata"]["raw_confidence"]
