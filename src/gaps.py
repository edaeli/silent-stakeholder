"""Stage 2: deterministic roadmap matching and gap verdicts."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from typing import Any, Protocol

import numpy as np

try:
    from .embedding import Embedder, HashingEmbedder, cosine_similarity_matrix
except ImportError:  # pragma: no cover
    from embedding import Embedder, HashingEmbedder, cosine_similarity_matrix


GAP_VERDICTS = {
    "IGNORED",
    "UNDER-PRIORITIZED",
    "MISUNDERSTOOD",
    "COVERED",
}


class GapAdjudicator(Protocol):
    def adjudicate(
        self,
        *,
        need: Mapping[str, Any],
        roadmap_item: Mapping[str, Any],
        allowed_roadmap_id: str,
        similarity: float,
        symptom_similarity: float,
        latent_similarity: float,
    ) -> Mapping[str, Any]:
        """Return ``verdict``, ``roadmap_id``, ``roadmap_quote``, and rationale."""


@dataclass(slots=True)
class GapThresholds:
    low: float = 0.25
    high: float = 0.50
    misunderstood_delta: float = 0.12
    low_priority_age_days: int = 365
    distant_due_days: int = 183
    # Framing-coverage gate for MISUNDERSTOOD.  See ThresholdSettings in
    # src/config.py for why a similarity difference cannot work here.
    framing_coverage: float = 0.5
    min_probe_terms: int = 3
    candidate_pool: int = 10

    def __post_init__(self) -> None:
        if not -1.0 <= self.low < self.high <= 1.0:
            raise ValueError("thresholds must satisfy -1 <= low < high <= 1")
        if not 0.0 <= self.misunderstood_delta <= 2.0:
            raise ValueError("misunderstood_delta must be in [0, 2]")
        if self.low_priority_age_days < 0 or self.distant_due_days < 0:
            raise ValueError("day thresholds cannot be negative")
        if not 0.0 < self.framing_coverage <= 1.0:
            raise ValueError("framing_coverage must be in (0, 1]")
        if self.min_probe_terms < 1:
            raise ValueError("min_probe_terms must be positive")
        if self.candidate_pool < 1:
            raise ValueError("candidate_pool must be positive")


class GeminiGapAdjudicator:
    """Optional native-JSON Gemini adjudicator for the ambiguous similarity band."""

    def __init__(self, client: Any, model: str, *, temperature: float = 0.1):
        self.client = client
        self.model = model
        self.temperature = temperature

    def adjudicate(
        self,
        *,
        need: Mapping[str, Any],
        roadmap_item: Mapping[str, Any],
        allowed_roadmap_id: str,
        similarity: float,
        symptom_similarity: float,
        latent_similarity: float,
    ) -> Mapping[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "verdict": {
                    "type": "string",
                    "enum": sorted(GAP_VERDICTS),
                },
                "roadmap_id": {"type": "string", "enum": [allowed_roadmap_id]},
                "roadmap_quote": {"type": "string"},
                "rationale": {"type": "string"},
            },
            "required": ["verdict", "roadmap_id", "roadmap_quote", "rationale"],
            "additionalProperties": False,
        }
        prompt = (
            "Adjudicate whether the roadmap covers the latent user need. Quote an "
            "exact substring from the roadmap item. IGNORED means absent, "
            "UNDER-PRIORITIZED means acknowledged but deferred/low priority, "
            "MISUNDERSTOOD means the symptom is addressed but not the underlying "
            "job, and COVERED means adequately planned.\n"
            f"Need: {json.dumps(dict(need), default=str)}\n"
            f"Roadmap item: {json.dumps(dict(roadmap_item), default=str)}\n"
            f"similarity={similarity:.6f}, symptom={symptom_similarity:.6f}, "
            f"latent={latent_similarity:.6f}"
        )
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "temperature": self.temperature,
                "response_mime_type": "application/json",
                "response_json_schema": schema,
            },
        )
        return json.loads(response.text)


def _mapping(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return dict(value)
    dump = getattr(value, "model_dump", None)
    if callable(dump):
        return dump(mode="json")
    if hasattr(value, "__dict__"):
        return dict(vars(value))
    raise TypeError(f"expected mapping or model, got {type(value).__name__}")


def _nested_mapping(value: Any) -> dict[str, Any]:
    if value is None:
        return {}
    return _mapping(value)


def _stable_id(prefix: str, *parts: str) -> str:
    payload = "\x1e".join(parts).encode("utf-8")
    return prefix + hashlib.sha256(payload).hexdigest()[:12]


def _parse_datetime(value: Any) -> datetime | None:
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        parsed = value
    else:
        text = str(value).strip().replace("Z", "+00:00")
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def roadmap_text(item: Mapping[str, Any] | Any) -> str:
    row = _mapping(item)
    labels = row.get("labels") or []
    normalized_labels = [
        str(_mapping(label).get("name") or "") if not isinstance(label, str) else label
        for label in labels
    ]
    milestone = row.get("milestone")
    if isinstance(milestone, Mapping) or hasattr(milestone, "model_dump"):
        milestone = _mapping(milestone).get("title")
    parts = [
        str(row.get("title") or ""),
        str(row.get("body") or ""),
        " ".join(normalized_labels),
        str(milestone or ""),
    ]
    return "\n".join(part for part in parts if part.strip())


def need_latent_text(need: Mapping[str, Any] | Any) -> str:
    row = _mapping(need)
    return "\n".join(
        str(row.get(field) or "")
        for field in ("latent_need", "jtbd_statement")
        if str(row.get(field) or "").strip()
    )


def need_symptom_text(need: Mapping[str, Any] | Any) -> str:
    row = _mapping(need)
    symptom = str(row.get("symptom") or "").strip()
    return symptom or str(row.get("latent_need") or "")


def _snapshot_time(roadmap: Sequence[dict[str, Any]]) -> datetime | None:
    candidates: list[datetime] = []
    for item in roadmap:
        # Due dates describe planned future state and must never advance the
        # observation cutoff used for age/priority judgments.
        for key in ("updated_at", "created_at"):
            parsed = _parse_datetime(item.get(key))
            if parsed is not None:
                candidates.append(parsed)
    return max(candidates) if candidates else None


def priority_is_low(
    item: Mapping[str, Any] | Any,
    *,
    as_of: datetime | None = None,
    thresholds: GapThresholds | None = None,
) -> tuple[bool, list[str]]:
    """Return an inspectable low-priority decision and its contributing reasons."""

    settings = thresholds or GapThresholds()
    row = _mapping(item)
    priority = _nested_mapping(row.get("priority"))
    reasons: list[str] = []

    if priority.get("is_low_priority") is True:
        reasons.append("ingest priority metadata marks the item low")
    tier = str(priority.get("tier") or "").casefold()
    if tier in {"low", "backlog"}:
        reasons.append(f"priority tier is {tier}")
    try:
        score = float(priority["score"]) if priority.get("score") is not None else None
    except (TypeError, ValueError):
        score = None
    if score is not None and score <= 0.35:
        reasons.append("priority score is at most 0.35")

    milestone = row.get("milestone")
    if milestone is None or str(milestone).casefold() in {"", "none", "backlog", "future"}:
        reasons.append("no committed release milestone")

    reference = _parse_datetime(as_of)
    if reference is not None:
        due = _parse_datetime(row.get("milestone_due"))
        if due is not None and (due - reference).days > settings.distant_due_days:
            reasons.append("milestone is more than the configured horizon away")
        created = _parse_datetime(row.get("created_at"))
        if (
            str(row.get("state") or "").casefold() == "open"
            and created is not None
            and (reference - created).days > settings.low_priority_age_days
            and not priority.get("has_explicit_priority")
        ):
            reasons.append("old open item has no explicit priority")
    return bool(reasons), reasons


def deterministic_verdict(
    *,
    similarity: float,
    symptom_similarity: float,
    latent_similarity: float,
    low_priority: bool,
    thresholds: GapThresholds,
) -> tuple[str, str]:
    """The complete offline verdict tree, including the ambiguous-band fallback."""

    difference = symptom_similarity - latent_similarity
    if similarity < thresholds.low:
        return "IGNORED", "best roadmap similarity is below the low threshold"
    if difference > thresholds.misunderstood_delta:
        return (
            "MISUNDERSTOOD",
            "roadmap matches the reported symptom more than the underlying job",
        )
    if low_priority:
        return "UNDER-PRIORITIZED", "best roadmap match is explicitly or implicitly low priority"
    if similarity >= thresholds.high:
        return "COVERED", "high-similarity roadmap item has committed priority"

    midpoint = (thresholds.low + thresholds.high) / 2.0
    if similarity < midpoint:
        return "IGNORED", "ambiguous similarity falls on the ignored side of the midpoint"
    return "COVERED", "ambiguous similarity falls on the covered side of the midpoint"


def _validate_adjudication(
    result: Mapping[str, Any], item: Mapping[str, Any], allowed_id: str
) -> dict[str, str]:
    verdict = str(result.get("verdict") or "").upper()
    roadmap_id = str(result.get("roadmap_id") or "")
    quote = str(result.get("roadmap_quote") or "")
    rationale = str(result.get("rationale") or "")
    if verdict not in GAP_VERDICTS:
        raise ValueError(f"invalid gap verdict: {verdict!r}")
    if roadmap_id != allowed_id:
        raise ValueError(f"adjudicator cited {roadmap_id!r}, expected {allowed_id!r}")
    if not quote or quote not in roadmap_text(item):
        raise ValueError("adjudicator roadmap quote is not an exact substring")
    if not rationale:
        raise ValueError("adjudicator rationale is empty")
    return {
        "verdict": verdict,
        "roadmap_id": roadmap_id,
        "roadmap_quote": quote,
        "rationale": rationale,
    }


def detect_gaps(
    needs: Sequence[Mapping[str, Any] | Any],
    roadmap: Sequence[Mapping[str, Any] | Any],
    *,
    signals: Sequence[Mapping[str, Any] | Any] | None = None,
    embedder: Embedder | None = None,
    thresholds: GapThresholds | None = None,
    adjudicator: GapAdjudicator | None = None,
    include_covered: bool = False,
    as_of: datetime | None = None,
) -> list[dict[str, Any]]:
    """Match every need to its closest roadmap item and apply the verdict gate."""

    settings = thresholds or GapThresholds()
    need_rows = [_mapping(need) for need in needs]
    roadmap_rows = [_mapping(item) for item in roadmap]
    if not roadmap_rows:
        raise ValueError("roadmap cannot be empty")
    need_ids = [str(row.get("id") or "") for row in need_rows]
    roadmap_ids = [str(row.get("id") or "") for row in roadmap_rows]
    if any(not value for value in need_ids + roadmap_ids):
        raise ValueError("needs and roadmap items must have non-empty IDs")
    if len(need_ids) != len(set(need_ids)):
        raise ValueError("need IDs must be unique")
    if len(roadmap_ids) != len(set(roadmap_ids)):
        raise ValueError("roadmap IDs must be unique")

    backend = embedder or HashingEmbedder()
    roadmap_vectors = backend.encode([roadmap_text(item) for item in roadmap_rows])
    latent_vectors = backend.encode([need_latent_text(need) for need in need_rows])
    symptom_vectors = backend.encode([need_symptom_text(need) for need in need_rows])
    overall = cosine_similarity_matrix(latent_vectors, roadmap_vectors)
    symptoms = cosine_similarity_matrix(symptom_vectors, roadmap_vectors)

    signal_lookup = {
        str(row["id"]): row for row in (_mapping(signal) for signal in (signals or []))
    }
    reference = _parse_datetime(as_of) if as_of is not None else _snapshot_time(roadmap_rows)
    gaps: list[dict[str, Any]] = []
    for index, need in enumerate(need_rows):
        best_index = int(np.argmax(overall[index]))
        item = roadmap_rows[best_index]
        matched_id = str(item["id"])
        similarity = max(0.0, min(1.0, float(overall[index, best_index])))
        symptom_similarity = max(
            0.0, min(1.0, float(symptoms[index, best_index]))
        )
        # Overall is the latent need + JTBD embedding and is the roadmap coverage
        # score; keeping it separately named makes the delta auditable.
        latent_similarity = similarity
        is_low, low_reasons = priority_is_low(
            item, as_of=reference, thresholds=settings
        )
        verdict, rationale = deterministic_verdict(
            similarity=similarity,
            symptom_similarity=symptom_similarity,
            latent_similarity=latent_similarity,
            low_priority=is_low,
            thresholds=settings,
        )
        roadmap_quote: str | None = None
        used_adjudicator = False
        if settings.low <= similarity < settings.high and adjudicator is not None:
            try:
                adjudicated = _validate_adjudication(
                    adjudicator.adjudicate(
                        need=need,
                        roadmap_item=item,
                        allowed_roadmap_id=matched_id,
                        similarity=similarity,
                        symptom_similarity=symptom_similarity,
                        latent_similarity=latent_similarity,
                    ),
                    item,
                    matched_id,
                )
                verdict = adjudicated["verdict"]
                rationale = adjudicated["rationale"]
                roadmap_quote = adjudicated["roadmap_quote"]
                used_adjudicator = True
            except (ValueError, TypeError, KeyError, json.JSONDecodeError, RuntimeError):
                # The deterministic decision remains the safe baseline.
                pass
        if verdict == "COVERED" and not include_covered:
            continue

        supporting_ids = list(dict.fromkeys(map(str, need.get("supporting_signal_ids") or [])))
        quotes = []
        for signal_id in supporting_ids:
            signal = signal_lookup.get(signal_id)
            if signal is None:
                continue
            text = str(signal.get("text") or "")
            if text:
                quotes.append(
                    {
                        "id": signal_id,
                        "span": text[:280],
                        "start": 0,
                        "end": min(280, len(text)),
                    }
                )
        evidence: dict[str, Any] = {
            "signal_ids": supporting_ids,
            "quotes": quotes,
        }
        if roadmap_quote is not None:
            evidence["roadmap_quote"] = {
                "id": matched_id,
                "span": roadmap_quote,
            }
        gap_id = _stable_id("G", str(need["id"]), matched_id, verdict)
        gaps.append(
            {
                "id": gap_id,
                "need_id": str(need["id"]),
                "latent_need": str(need.get("latent_need") or ""),
                "jtbd": str(need.get("jtbd_statement") or need.get("jtbd") or ""),
                "kano_class": str(need.get("kano_class") or "performance"),
                "verdict": verdict,
                "matched_roadmap_id": matched_id,
                "similarity": round(similarity, 6),
                "symptom_similarity": round(symptom_similarity, 6),
                "latent_similarity": round(latent_similarity, 6),
                "calibrated_confidence": None,
                "opportunity_score": need.get("opportunity_score"),
                "rank_score": None,
                "evidence": evidence,
                "critique": None,
                "why_rank": None,
                "features": {},
                "metadata": {
                    "rationale": rationale,
                    "priority_is_low": is_low,
                    "priority_reasons": low_reasons,
                    "thresholds": {
                        "low": settings.low,
                        "high": settings.high,
                        "misunderstood_delta": settings.misunderstood_delta,
                    },
                    "adjudication": "llm" if used_adjudicator else "deterministic",
                    "as_of": reference.isoformat() if reference else None,
                },
            }
        )
    gaps.sort(
        key=lambda gap: (
            -float(gap.get("opportunity_score") or 0.0),
            str(gap["id"]),
        )
    )
    return gaps


def tune_thresholds(
    labeled_pairs: Sequence[Mapping[str, Any]],
    *,
    base: GapThresholds | None = None,
    low_grid: Sequence[float] = (0.15, 0.20, 0.25, 0.30, 0.35),
    high_grid: Sequence[float] = (0.40, 0.45, 0.50, 0.55, 0.60, 0.65),
    delta_grid: Sequence[float] = (0.05, 0.10, 0.15, 0.20),
) -> tuple[GapThresholds, dict[str, float]]:
    """Grid-tune the inspectable decision gate against hand-labeled pairs."""

    if not labeled_pairs:
        raise ValueError("at least one labeled pair is required")
    current = base or GapThresholds()
    best: tuple[float, float, float, float, float] | None = None
    for low in sorted(set(map(float, low_grid))):
        for high in sorted(set(map(float, high_grid))):
            if low >= high:
                continue
            for delta in sorted(set(map(float, delta_grid))):
                candidate = replace(
                    current, low=low, high=high, misunderstood_delta=delta
                )
                correct = 0
                for pair in labeled_pairs:
                    predicted, _ = deterministic_verdict(
                        similarity=float(pair["similarity"]),
                        symptom_similarity=float(
                            pair.get("symptom_similarity", pair["similarity"])
                        ),
                        latent_similarity=float(
                            pair.get("latent_similarity", pair["similarity"])
                        ),
                        low_priority=bool(pair.get("priority_is_low", False)),
                        thresholds=candidate,
                    )
                    correct += predicted == str(pair["label"]).upper()
                accuracy = correct / len(labeled_pairs)
                # Deterministic tie-break: highest accuracy, then narrowest
                # ambiguous band, then lexicographically smallest parameters.
                key = (accuracy, -(high - low), -low, -high, -delta)
                if best is None or key > (best[0], best[1], best[2], best[3], best[4]):
                    best = (accuracy, -(high - low), -low, -high, -delta)
                    best_settings = candidate
    assert best is not None
    return best_settings, {
        "accuracy": best[0],
        "examples": float(len(labeled_pairs)),
    }
