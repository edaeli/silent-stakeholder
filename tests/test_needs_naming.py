"""Titles must name a product need, or the cluster must not become a need.

On the real WordPress corpus the offline labeller emitted "Reliable its",
"Reliable more" and "Reliable kadang" — titles built from whatever token was
most frequent after stopword filtering. The clusters behind them were residue:
one-word verdicts, stray names, and unfocused praise. A title is an assertion
about users, so inventing one for evidence that supports none is the failure
these tests exist to prevent.
"""

from __future__ import annotations

from src.needs import (
    NeedConfig,
    _cluster_aspects,
    _offline_need_frame,
    infer_needs,
    is_unnameable_cluster,
)


def _signals(texts, rating=2, start=1):
    return [
        {"id": f"S{start + i:06d}", "source": "review", "text": text, "rating": rating}
        for i, text in enumerate(texts)
    ]


RESIDUE = [
    "Bs",
    "Best Best",
    "Very bad Very bad",
    "Nyz Ryt",
    "Usefull",
    "It OK New in it but love it and expect better performance from it",
]

MEDIA = [
    "Photo upload fails every time",
    "Photo upload keeps failing on my phone",
    "Media gallery attach is broken",
    "Image upload stalls forever",
]


def test_residue_cluster_is_not_nameable():
    cluster = _signals(RESIDUE)
    assert is_unnameable_cluster(cluster, _cluster_aspects(cluster))


def test_product_cluster_is_nameable():
    cluster = _signals(MEDIA)
    assert not is_unnameable_cluster(cluster, _cluster_aspects(cluster))


def test_residue_never_reaches_the_output():
    needs = infer_needs(
        _signals(RESIDUE),
        config=NeedConfig(cluster_similarity=0.0, min_cluster_size=2, llm_samples=1),
    )
    assert needs == []


def test_dropped_count_is_reported_on_every_need():
    # One nameable cluster and one cohesive residue cluster. The surviving need
    # must carry the *final* count, not the value the counter happened to hold
    # when that need was built.
    signals = _signals(
        ["Photo upload fails often", "Photo upload fails again", "Photo upload fails badly"]
    ) + _signals(
        ["Nice more some better", "Nice more some worse", "Nice more some okay"], start=500
    )
    needs = infer_needs(
        signals,
        config=NeedConfig(cluster_similarity=0.2, min_cluster_size=2, llm_samples=1),
    )
    assert [need["latent_need"] for need in needs] == ["Recoverable media uploads"]
    assert needs[0]["metadata"]["unnameable_clusters_dropped"] == 1


def test_gate_can_be_disabled():
    needs = infer_needs(
        _signals(RESIDUE),
        config=NeedConfig(
            cluster_similarity=0.0,
            min_cluster_size=2,
            llm_samples=1,
            drop_unnameable_clusters=False,
        ),
    )
    assert needs, "residue should survive when the gate is off"


def test_title_never_uses_an_unrecognised_token():
    # "kadang" is a real cluster aspect from the corpus; a length check cannot
    # tell it from a product noun, so only known domain nouns may name a need.
    cluster = _signals(["kadang error", "kadang nice", "kadang some"])
    title, _job, _symptom = _offline_need_frame(cluster, ["kadang", "nice", "some"])
    assert "kadang" not in title
    assert title == "Reliable product workflow"


def test_title_prefers_a_recognised_product_noun():
    # Cluster text matches no domain strongly enough to be framed directly, so
    # the fallback runs and must pick the product noun over the frequent filler.
    cluster = _signals(["nice more some", "more some nice"])
    title, _job, _symptom = _offline_need_frame(cluster, ["more", "theme", "nice"])
    assert title == "Reliable theme"


def test_weak_tokens_never_become_titles():
    for weak in ("its", "more", "nice", "better", "some"):
        cluster = _signals([f"{weak} thing", f"{weak} stuff"])
        title, _job, _symptom = _offline_need_frame(cluster, [weak, "thing"])
        assert weak not in title.split(), f"{weak!r} leaked into {title!r}"
