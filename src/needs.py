"""Stage 1: deterministic latent-need inference plus an optional Gemini lift.

The offline path is intentionally modest but complete: stable clustering,
lexicon/rating sentiment, an explicit JTBD reframe, Kano classification, and
ODI opportunity scoring.  A structured LLM extractor can replace only the
second-order reframe; cluster membership and citation validation remain code.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any, Protocol

import numpy as np

try:  # Support both ``python -m src.needs`` and direct module imports.
    from .embedding import Embedder, HashingEmbedder, cosine_similarity_matrix
except ImportError:  # pragma: no cover - direct script compatibility
    from embedding import Embedder, HashingEmbedder, cosine_similarity_matrix


_TOKEN_RE = re.compile(r"[^\W_]+(?:['’-][^\W_]+)?", re.UNICODE)
_NEGATIVE = {
    "bad",
    "broken",
    "bug",
    "buggy",
    "cannot",
    "can't",
    "crash",
    "crashes",
    "difficult",
    "error",
    "fail",
    "fails",
    "failed",
    "hate",
    "impossible",
    "missing",
    "never",
    "not",
    "problem",
    "slow",
    "terrible",
    "unusable",
    "worse",
    "worst",
}
_POSITIVE = {
    "amazing",
    "excellent",
    "fast",
    "good",
    "great",
    "helpful",
    "love",
    "perfect",
    "reliable",
    "smooth",
    "useful",
    "works",
}
_INTENSIFIERS = {"absolutely", "always", "extremely", "really", "totally", "very"}
_STOPWORDS = {
    "a",
    "about",
    "after",
    "again",
    "all",
    "also",
    "am",
    "an",
    "and",
    "app",
    "are",
    "as",
    "at",
    "be",
    "because",
    "been",
    "but",
    "by",
    "can",
    "could",
    "do",
    "does",
    "for",
    "from",
    "get",
    "had",
    "has",
    "have",
    "how",
    "i",
    "if",
    "in",
    "is",
    "it",
    "just",
    "me",
    "my",
    "need",
    "no",
    "not",
    "of",
    "on",
    "or",
    "please",
    "so",
    "that",
    "the",
    "their",
    "this",
    "to",
    "too",
    "update",
    "use",
    "very",
    "want",
    "was",
    "we",
    "when",
    "will",
    "with",
    "work",
    "works",
    "would",
    "you",
}


class StructuredNeedExtractor(Protocol):
    def extract(
        self,
        *,
        cluster_texts: Sequence[str],
        allowed_signal_ids: Sequence[str],
        aspects: Sequence[str],
        temperature: float,
    ) -> Mapping[str, Any]:
        """Return a schema-like latent need grounded in allowed IDs."""


@dataclass(slots=True)
class NeedConfig:
    cluster_similarity: float = 0.26
    min_cluster_size: int = 2
    include_singletons: bool = False
    max_signals_per_cluster: int = 40
    max_needs: int | None = None
    llm_samples: int = 3
    llm_temperature: float = 0.7
    random_seed: int = 42

    def __post_init__(self) -> None:
        if not -1.0 <= self.cluster_similarity <= 1.0:
            raise ValueError("cluster_similarity must be in [-1, 1]")
        if self.min_cluster_size < 1:
            raise ValueError("min_cluster_size must be positive")
        if self.max_signals_per_cluster < 1:
            raise ValueError("max_signals_per_cluster must be positive")
        if self.llm_samples < 1:
            raise ValueError("llm_samples must be positive")


class GeminiNeedExtractor:
    """Thin adapter for native Gemini JSON-schema output.

    The client is injected, which keeps credentials, networking, retries, and
    SDK version choices outside the deterministic core.
    """

    def __init__(self, client: Any, model: str, *, max_output_tokens: int = 1200):
        self.client = client
        self.model = model
        self.max_output_tokens = max_output_tokens

    def extract(
        self,
        *,
        cluster_texts: Sequence[str],
        allowed_signal_ids: Sequence[str],
        aspects: Sequence[str],
        temperature: float,
    ) -> Mapping[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "latent_need": {"type": "string"},
                "jtbd_statement": {"type": "string"},
                "kano_class": {
                    "type": "string",
                    "enum": ["basic", "performance", "excitement"],
                },
                "root_cause_hypothesis": {"type": "string"},
                "symptom": {"type": "string"},
                "supporting_signal_ids": {
                    "type": "array",
                    "items": {"type": "string", "enum": list(allowed_signal_ids)},
                },
            },
            "required": [
                "latent_need",
                "jtbd_statement",
                "kano_class",
                "root_cause_hypothesis",
                "symptom",
                "supporting_signal_ids",
            ],
            "additionalProperties": False,
        }
        evidence = "\n".join(
            f"{signal_id}: {text}"
            for signal_id, text in zip(
                allowed_signal_ids, cluster_texts, strict=True
            )
        )
        prompt = (
            "Infer one latent user need from this evidence. Reframe the surface "
            "complaint as a job-to-be-done. Cite only the supplied IDs, avoid "
            "inventing product facts, and make the root cause explicitly a "
            "hypothesis.\n"
            f"Candidate aspects: {', '.join(aspects)}\nEvidence:\n{evidence}"
        )
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "temperature": temperature,
                "max_output_tokens": self.max_output_tokens,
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


def _tokens(text: str) -> list[str]:
    return [token.casefold() for token in _TOKEN_RE.findall(text or "")]


def _stable_id(prefix: str, *parts: str) -> str:
    payload = "\x1e".join(parts).encode("utf-8")
    return prefix + hashlib.sha256(payload).hexdigest()[:12]


def _parse_timestamp(value: Any) -> datetime | None:
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        parsed = value
    else:
        try:
            parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def analyze_sentiment(signal: Mapping[str, Any] | Any) -> dict[str, float | str]:
    """Return deterministic aspect sentiment in [-1,1] and intensity in [0,1]."""

    row = _mapping(signal)
    text = str(row.get("text") or "")
    tokens = _tokens(text)
    negative = sum(token in _NEGATIVE for token in tokens)
    positive = sum(token in _POSITIVE for token in tokens)
    intensifiers = sum(token in _INTENSIFIERS for token in tokens)

    lexical_count = negative + positive
    lexical = (positive - negative) / lexical_count if lexical_count else 0.0
    rating = row.get("rating")
    rating_sentiment: float | None = None
    try:
        if rating is not None:
            rating_sentiment = max(-1.0, min(1.0, (float(rating) - 3.0) / 2.0))
    except (TypeError, ValueError):
        rating_sentiment = None

    if lexical_count and rating_sentiment is not None:
        sentiment = 0.7 * lexical + 0.3 * rating_sentiment
    elif lexical_count:
        sentiment = lexical
    elif rating_sentiment is not None:
        sentiment = rating_sentiment
    else:
        sentiment = 0.0
    intensity = min(
        1.0,
        abs(sentiment) * 0.65
        + min(1.0, lexical_count / 3.0) * 0.25
        + min(1.0, intensifiers / 2.0) * 0.1,
    )

    candidates = [
        token
        for token in tokens
        if token not in _STOPWORDS
        and token not in _NEGATIVE
        and token not in _POSITIVE
        and len(token) > 2
    ]
    aspect = Counter(candidates).most_common(1)[0][0] if candidates else "product use"
    return {
        "aspect": aspect,
        "sentiment": round(max(-1.0, min(1.0, sentiment)), 6),
        "intensity": round(intensity, 6),
    }


def cluster_signals(
    signals: Sequence[Mapping[str, Any] | Any],
    *,
    embedder: Embedder | None = None,
    similarity_threshold: float = 0.26,
    random_seed: int = 42,
) -> list[list[dict[str, Any]]]:
    """Cluster signals with a deterministic large-corpus baseline.

    Large corpora use MiniBatchKMeans only as a credential-free fallback. The
    production path should use the configured density-based topic pipeline and
    report its outlier/stability metrics.
    """

    rows = sorted((_mapping(signal) for signal in signals), key=lambda item: str(item["id"]))
    if not rows:
        return []
    texts = [str(row.get("text") or "") for row in rows]
    vectors = (embedder or HashingEmbedder()).encode(texts)
    if len(rows) >= 100:
        try:
            from sklearn.cluster import MiniBatchKMeans
        except ImportError:
            pass
        else:
            cluster_count = max(8, min(80, round(math.sqrt(len(rows) / 2))))
            model = MiniBatchKMeans(
                n_clusters=cluster_count,
                random_state=random_seed,
                batch_size=min(1024, len(rows)),
                n_init=5,
            )
            labels = model.fit_predict(vectors)
            members: dict[int, list[int]] = {}
            for index, label in enumerate(labels):
                members.setdefault(int(label), []).append(index)
            ordered = sorted(members.values(), key=lambda group: str(rows[group[0]]["id"]))
            return [[rows[index] for index in group] for group in ordered]

    clusters: list[list[int]] = []
    centroids: list[np.ndarray] = []

    for index, vector in enumerate(vectors):
        if not clusters:
            clusters.append([index])
            centroids.append(vector.copy())
            continue
        similarities = cosine_similarity_matrix(vector, np.vstack(centroids))[0]
        best = int(np.argmax(similarities))
        if float(similarities[best]) >= similarity_threshold:
            clusters[best].append(index)
            centroid = np.mean(vectors[clusters[best]], axis=0)
            norm = float(np.linalg.norm(centroid))
            centroids[best] = centroid / norm if norm else centroid
        else:
            clusters.append([index])
            centroids.append(vector.copy())
    return [[rows[index] for index in members] for members in clusters]


def _cluster_aspects(cluster: Sequence[dict[str, Any]], limit: int = 3) -> list[str]:
    term_counts: Counter[str] = Counter()
    document_counts: Counter[str] = Counter()
    for signal in cluster:
        tokens = {
            token
            for token in _tokens(str(signal.get("text") or ""))
            if token not in _STOPWORDS
            and token not in _NEGATIVE
            and token not in _POSITIVE
            and len(token) > 2
        }
        document_counts.update(tokens)
        term_counts.update(
            token
            for token in _tokens(str(signal.get("text") or ""))
            if token in tokens
        )
    count = max(1, len(cluster))
    scored = [
        (
            term_counts[token] * (1.0 + math.log((1.0 + count) / (1.0 + docs))),
            token,
        )
        for token, docs in document_counts.items()
    ]
    scored.sort(key=lambda pair: (-pair[0], pair[1]))
    return [token for _, token in scored[:limit]] or ["product use"]


def opportunity_score(importance: float, satisfaction: float) -> float:
    """Review-derived priority proxy using the ODI-shaped 0–20 formula.

    The inputs are inferred from reviews, not measured by an ODI customer
    survey, so downstream artifacts must not describe this as validated ODI.
    """

    importance = max(0.0, min(10.0, float(importance)))
    satisfaction = max(0.0, min(10.0, float(satisfaction)))
    return importance + max(importance - satisfaction, 0.0)


_OFFLINE_DOMAINS: dict[str, tuple[set[str], str, str, str]] = {
    "media": (
        {"upload", "uploads", "photo", "photos", "image", "images", "picture", "gallery", "media"},
        "Recoverable media uploads",
        "upload media in the background and recover individual failures without restarting",
        "Media uploads fail, stall, or block the publishing workflow.",
    ),
    "access": (
        {"login", "log", "password", "account", "username", "access", "signin", "hosted"},
        "Dependable account and self-hosted access",
        "open every authorized site without repeated authentication failures",
        "Users cannot reliably sign in or connect self-hosted sites.",
    ),
    "drafting": (
        {
            "draft",
            "drafts",
            "edit",
            "edits",
            "editor",
            "post",
            "posts",
            "page",
            "pages",
            "sync",
            "save",
            "saved",
            "publish",
        },
        "Lossless drafting and publishing",
        "preserve edits across drafting, syncing, and publishing transitions",
        "Draft or page changes fail to save, sync, or publish reliably.",
    ),
    "engagement": (
        {"notification", "notifications", "comment", "comments", "reply", "replies"},
        "Actionable engagement notifications",
        "review and respond to audience activity without losing context",
        "Comment and notification workflows are incomplete or hard to act on.",
    ),
    "sites": (
        {"site", "sites", "blog", "blogs", "dashboard", "stats", "multiple"},
        "Unambiguous multi-site management",
        "identify and manage the correct site before changing content",
        "Site selection and management are unreliable or ambiguous.",
    ),
    "performance": (
        {"crash", "crashes", "slow", "freeze", "freezes", "loading", "open", "opening"},
        "Responsive, crash-free mobile work",
        "complete time-sensitive work without waiting for or restarting the app",
        "The app crashes, freezes, loads slowly, or fails to open.",
    ),
    "customization": (
        {
            "theme",
            "themes",
            "custom",
            "customize",
            "design",
            "html",
            "format",
            "formatting",
            "font",
            "layout",
        },
        "Flexible mobile formatting and customization",
        "shape content and site presentation without leaving the mobile workflow",
        "Mobile editing lacks needed formatting, theme, or layout controls.",
    ),
    "analytics": (
        {"stats", "statistics", "analytics", "views", "traffic", "visitors"},
        "Trustworthy mobile performance insights",
        "understand site activity and content performance from the mobile dashboard",
        "Site statistics are missing, unclear, or unreliable on mobile.",
    ),
}


def _offline_need_frame(
    cluster: Sequence[dict[str, Any]], aspects: Sequence[str]
) -> tuple[str, str, str]:
    tokens = Counter(
        token
        for signal in cluster
        for token in _tokens(str(signal.get("text") or ""))
    )
    candidates: list[tuple[int, str, str, str, str]] = []
    for domain, (keywords, title, job, symptom) in _OFFLINE_DOMAINS.items():
        score = sum(tokens[keyword] for keyword in keywords)
        candidates.append((score, domain, title, job, symptom))
    score, _, title, job, symptom = max(candidates, key=lambda item: (item[0], item[1]))
    if score >= max(2, len(cluster) // 8):
        return title, job, symptom
    primary = next(
        (aspect.replace("_", " ") for aspect in aspects if aspect not in {"it's", "working"}),
        "product workflow",
    )
    return (
        f"Reliable {primary}",
        f"complete {primary} reliably so they can finish their work without interruption",
        f"Users report problems with {primary}.",
    )


def _offline_extract(
    cluster: Sequence[dict[str, Any]],
    aspects: Sequence[str],
    analyses: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    title, job, symptom = _offline_need_frame(cluster, aspects)
    primary = aspects[0].replace("_", " ")
    mean_sentiment = float(np.mean([float(row["sentiment"]) for row in analyses]))
    mean_intensity = float(np.mean([float(row["intensity"]) for row in analyses]))
    negative_share = float(
        np.mean([1.0 if float(row["sentiment"]) < -0.05 else 0.0 for row in analyses])
    )
    if negative_share >= 0.6 or mean_intensity >= 0.65:
        kano = "basic"
    elif negative_share >= 0.25:
        kano = "performance"
    else:
        kano = "excitement"
    return {
        "latent_need": title,
        "jtbd_statement": (
            f"When using the product, users need to {job}."
        ),
        "kano_class": kano,
        "root_cause_hypothesis": (
            f"Repeated evidence around {primary} suggests an unreliable or "
            "incomplete workflow; product telemetry is needed to confirm the cause."
        ),
        "symptom": symptom,
        "supporting_signal_ids": [str(signal["id"]) for signal in cluster],
        "_mean_sentiment": mean_sentiment,
        "_mean_intensity": mean_intensity,
        "_negative_share": negative_share,
    }


def _validate_extraction(
    result: Mapping[str, Any], allowed_ids: Sequence[str]
) -> dict[str, Any]:
    required = {
        "latent_need",
        "jtbd_statement",
        "kano_class",
        "root_cause_hypothesis",
        "symptom",
        "supporting_signal_ids",
    }
    missing = sorted(required.difference(result))
    if missing:
        raise ValueError(f"need extraction missing fields: {', '.join(missing)}")
    allowed = set(allowed_ids)
    cited = list(dict.fromkeys(map(str, result["supporting_signal_ids"])))
    if not cited:
        raise ValueError("need extraction cited no supporting signals")
    unknown = sorted(set(cited).difference(allowed))
    if unknown:
        raise ValueError(f"need extraction cited unknown IDs: {', '.join(unknown)}")
    kano = str(result["kano_class"]).casefold()
    if kano not in {"basic", "performance", "excitement"}:
        raise ValueError(f"invalid Kano class: {kano!r}")
    cleaned = dict(result)
    cleaned["kano_class"] = kano
    cleaned["supporting_signal_ids"] = cited
    for key in required.difference({"supporting_signal_ids"}):
        cleaned[key] = str(cleaned[key]).strip()
        if not cleaned[key]:
            raise ValueError(f"need extraction field {key!r} is empty")
    return cleaned


def _signature(result: Mapping[str, Any]) -> str:
    text = f"{result.get('latent_need', '')} {result.get('jtbd_statement', '')}"
    return " ".join(_tokens(text))


def _select_consensus(results: Sequence[dict[str, Any]]) -> tuple[dict[str, Any], float]:
    signatures = [_signature(result) for result in results]
    counts = Counter(signatures)
    best_signature, best_count = sorted(
        counts.items(), key=lambda pair: (-pair[1], pair[0])
    )[0]
    chosen = next(
        result
        for result, signature in zip(results, signatures, strict=True)
        if signature == best_signature
    )
    return chosen, best_count / len(results)


def infer_needs(
    signals: Sequence[Mapping[str, Any] | Any],
    *,
    embedder: Embedder | None = None,
    extractor: StructuredNeedExtractor | None = None,
    config: NeedConfig | None = None,
) -> list[dict[str, Any]]:
    """Infer stable, ID-grounded latent needs.

    LLM failures never make the offline pipeline fail: the deterministic
    extraction is retained and the failure count is exposed in metadata.
    """

    settings = config or NeedConfig()
    signal_rows = [_mapping(signal) for signal in signals]
    ids = [str(row.get("id") or "") for row in signal_rows]
    if any(not signal_id for signal_id in ids):
        raise ValueError("every signal must have a non-empty id")
    if len(ids) != len(set(ids)):
        raise ValueError("signal ids must be unique")
    clusters = cluster_signals(
        signal_rows,
        embedder=embedder,
        similarity_threshold=settings.cluster_similarity,
        random_seed=settings.random_seed,
    )

    eligible = [
        cluster
        for cluster in clusters
        if len(cluster) >= settings.min_cluster_size
        or (settings.include_singletons and len(cluster) == 1)
    ]
    eligible.sort(key=lambda cluster: (-len(cluster), str(cluster[0]["id"])))
    if settings.max_needs is not None:
        eligible = eligible[: settings.max_needs]

    total = max(1, len(signal_rows))
    needs: list[dict[str, Any]] = []
    for cluster in eligible:
        cluster = cluster[: settings.max_signals_per_cluster]
        analyses = [analyze_sentiment(signal) for signal in cluster]
        aspects = _cluster_aspects(cluster)
        offline = _offline_extract(cluster, aspects, analyses)
        chosen: dict[str, Any] = offline
        self_consistency = 1.0
        failures = 0
        if extractor is not None:
            candidates: list[dict[str, Any]] = []
            allowed_ids = [str(signal["id"]) for signal in cluster]
            for _ in range(settings.llm_samples):
                try:
                    candidate = extractor.extract(
                        cluster_texts=[str(signal.get("text") or "") for signal in cluster],
                        allowed_signal_ids=allowed_ids,
                        aspects=aspects,
                        temperature=settings.llm_temperature,
                    )
                    candidates.append(_validate_extraction(candidate, allowed_ids))
                except (ValueError, TypeError, KeyError, json.JSONDecodeError, RuntimeError):
                    failures += 1
            if candidates:
                chosen, agreement = _select_consensus(candidates)
                self_consistency = agreement * (len(candidates) / settings.llm_samples)
            else:
                self_consistency = 0.0

        chosen = _validate_extraction(
            chosen, [str(signal["id"]) for signal in cluster]
        )
        supporting_ids = chosen["supporting_signal_ids"]
        selected_analyses = [
            analysis
            for signal, analysis in zip(cluster, analyses, strict=True)
            if str(signal["id"]) in set(supporting_ids)
        ]
        mean_sentiment = float(
            np.mean([float(row["sentiment"]) for row in selected_analyses])
        )
        mean_intensity = float(
            np.mean([float(row["intensity"]) for row in selected_analyses])
        )
        importance = min(
            10.0,
            3.5
            + 4.0 * (math.log1p(len(supporting_ids)) / math.log1p(total))
            + 2.5 * mean_intensity,
        )
        satisfaction = max(0.0, min(10.0, 5.0 * (mean_sentiment + 1.0)))
        opportunity = opportunity_score(importance, satisfaction)
        cluster_id = _stable_id("C", *sorted(supporting_ids))
        need_id = _stable_id(
            "N",
            str(chosen["latent_need"]).casefold(),
            *sorted(supporting_ids),
        )
        selected_timestamps = [
            parsed
            for parsed in (
                _parse_timestamp(signal.get("timestamp"))
                for signal in cluster
                if str(signal["id"]) in set(supporting_ids)
            )
            if parsed is not None
        ]
        needs.append(
            {
                "id": need_id,
                "latent_need": chosen["latent_need"],
                "jtbd_statement": chosen["jtbd_statement"],
                "kano_class": chosen["kano_class"],
                "root_cause_hypothesis": chosen["root_cause_hypothesis"],
                "symptom": chosen["symptom"],
                "supporting_signal_ids": supporting_ids,
                "cluster_id": cluster_id,
                "importance": round(importance, 6),
                "satisfaction": round(satisfaction, 6),
                "opportunity_score": round(opportunity, 6),
                "metadata": {
                    "aspects": aspects,
                    "support_count": len(supporting_ids),
                    "mean_sentiment": round(mean_sentiment, 6),
                    "mean_sentiment_intensity": round(mean_intensity, 6),
                    "negative_share": round(
                        float(
                            np.mean(
                                [
                                    1.0 if float(row["sentiment"]) < -0.05 else 0.0
                                    for row in selected_analyses
                                ]
                            )
                        ),
                        6,
                    ),
                    "self_consistency": round(self_consistency, 6),
                    "llm_samples": settings.llm_samples if extractor else 0,
                    "llm_failures": failures,
                    "inference": "gemini" if extractor and self_consistency > 0 else "offline",
                    "priority_score_semantics": (
                        "review-derived priority proxy; not survey-validated ODI"
                    ),
                    "temporal_scope": {
                        "evidence_start": (
                            min(selected_timestamps).isoformat()
                            if selected_timestamps
                            else None
                        ),
                        "evidence_end": (
                            max(selected_timestamps).isoformat()
                            if selected_timestamps
                            else None
                        ),
                    },
                },
            }
        )
    needs.sort(key=lambda need: (-float(need["opportunity_score"]), str(need["id"])))
    return needs
