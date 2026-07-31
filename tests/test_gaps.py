from __future__ import annotations

from datetime import UTC, datetime

import numpy as np

from src.gaps import (
    GapThresholds,
    detect_gaps,
    deterministic_verdict,
    priority_is_low,
    tune_thresholds,
)


class KeywordEmbedder:
    vocabulary = ("export", "crash", "notification", "search")

    def encode(self, texts):
        rows = []
        for text in texts:
            lowered = text.lower()
            row = np.asarray([lowered.count(token) for token in self.vocabulary], dtype=float)
            norm = np.linalg.norm(row)
            rows.append(row / norm if norm else row)
        return np.asarray(rows, dtype=np.float32)


def _roadmap():
    return [
        {
            "id": "R0001",
            "type": "issue",
            "title": "Export crash fix",
            "body": "Stop a crash in export.",
            "state": "open",
            "labels": ["bug"],
            "milestone": "Backlog",
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z",
            "priority": {
                "tier": "backlog",
                "score": 0.2,
                "is_low_priority": True,
                "has_explicit_priority": False,
            },
        },
        {
            "id": "R0002",
            "type": "issue",
            "title": "Notification settings",
            "body": "Committed notification controls.",
            "state": "open",
            "labels": ["high priority"],
            "milestone": "7.0",
            "created_at": "2025-12-01T00:00:00Z",
            "updated_at": "2026-01-02T00:00:00Z",
            "priority": {
                "tier": "high",
                "score": 0.9,
                "is_low_priority": False,
                "has_explicit_priority": True,
            },
        },
    ]


def test_verdict_tree_has_deterministic_boundaries():
    thresholds = GapThresholds(low=0.3, high=0.7, misunderstood_delta=0.15)
    assert deterministic_verdict(
        similarity=0.29,
        symptom_similarity=0.9,
        latent_similarity=0.1,
        low_priority=True,
        thresholds=thresholds,
    )[0] == "IGNORED"
    assert deterministic_verdict(
        similarity=0.8,
        symptom_similarity=0.9,
        latent_similarity=0.7,
        low_priority=False,
        thresholds=thresholds,
    )[0] == "MISUNDERSTOOD"
    assert deterministic_verdict(
        similarity=0.8,
        symptom_similarity=0.8,
        latent_similarity=0.8,
        low_priority=True,
        thresholds=thresholds,
    )[0] == "UNDER-PRIORITIZED"
    assert deterministic_verdict(
        similarity=0.8,
        symptom_similarity=0.8,
        latent_similarity=0.8,
        low_priority=False,
        thresholds=thresholds,
    )[0] == "COVERED"


def test_detect_gaps_matches_ids_and_preserves_exact_signal_quotes():
    needs = [
        {
            "id": "N0001",
            "latent_need": "Reliable export",
            "jtbd_statement": "export without a crash",
            "symptom": "export crash",
            "kano_class": "basic",
            "supporting_signal_ids": ["S0001", "S0002"],
            "opportunity_score": 15,
        }
    ]
    signals = [
        {"id": "S0001", "text": "Export crashed and lost my post."},
        {"id": "S0002", "text": "Export crashes every time."},
    ]
    gaps = detect_gaps(
        needs,
        _roadmap(),
        signals=signals,
        embedder=KeywordEmbedder(),
        thresholds=GapThresholds(low=0.1, high=0.6, misunderstood_delta=0.05),
        as_of=datetime(2026, 1, 2, tzinfo=UTC),
    )
    assert len(gaps) == 1
    gap = gaps[0]
    assert gap["matched_roadmap_id"] == "R0001"
    assert gap["verdict"] in {"MISUNDERSTOOD", "UNDER-PRIORITIZED"}
    assert gap["evidence"]["signal_ids"] == ["S0001", "S0002"]
    assert gap["evidence"]["quotes"][0]["span"] == signals[0]["text"]
    assert gap["id"].startswith("G")


def test_priority_gate_reports_reasons():
    low, reasons = priority_is_low(
        _roadmap()[0],
        as_of=datetime(2026, 1, 2, tzinfo=UTC),
        thresholds=GapThresholds(),
    )
    assert low
    assert any("tier" in reason for reason in reasons)


def test_thresholds_are_tunable_from_labeled_examples():
    examples = [
        {"similarity": 0.1, "label": "IGNORED"},
        {
            "similarity": 0.8,
            "symptom_similarity": 0.8,
            "latent_similarity": 0.8,
            "priority_is_low": True,
            "label": "UNDER-PRIORITIZED",
        },
        {
            "similarity": 0.8,
            "symptom_similarity": 0.95,
            "latent_similarity": 0.7,
            "label": "MISUNDERSTOOD",
        },
    ]
    tuned, metrics = tune_thresholds(
        examples,
        low_grid=[0.2],
        high_grid=[0.6],
        delta_grid=[0.1],
    )
    assert tuned.low == 0.2
    assert metrics["accuracy"] == 1.0

