"""Read-only Streamlit explorer for cached Silent Stakeholder artifacts."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import streamlit as st

ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "out"
DEMO_OUTPUT = ROOT / "examples" / "demo"


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def records(payload: Any, keys: tuple[str, ...]) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        for key in keys:
            value = payload.get(key)
            if isinstance(value, list):
                return [item for item in value if isinstance(item, dict)]
    return []


def is_demo_manifest(directory: Path) -> bool:
    manifest = load_json(directory / "run_manifest.json", {})
    return not isinstance(manifest, dict) or manifest.get("mode") == "demo_fixture"


def artifact_dir() -> tuple[Path, bool]:
    """Pick which cached run to read. Provenance (real vs. demo) is decided ONLY by
    reading each candidate's run_manifest.json — never inferred from a file merely
    existing in a directory, which previously let stale fixtures pass as real."""
    configured_value = os.getenv("FIRECODE_OUTPUT_DIR")
    if configured_value:
        configured = Path(configured_value)
        if (configured / "top_gaps.json").exists():
            return configured, is_demo_manifest(configured)
        return DEMO_OUTPUT, True
    candidates = [DEFAULT_OUTPUT]
    if DEFAULT_OUTPUT.exists():
        candidates.extend(
            sorted(
                path
                for path in DEFAULT_OUTPUT.iterdir()
                if path.is_dir() and (path / "top_gaps.json").exists()
            )
        )
    candidates = [path for path in candidates if (path / "top_gaps.json").exists()]
    if len(candidates) > 1:
        configured = st.sidebar.selectbox(
            "Cached run",
            candidates,
            format_func=lambda path: "Demo fixture" if path == DEFAULT_OUTPUT else path.name,
        )
    else:
        configured = candidates[0] if candidates else DEFAULT_OUTPUT
    if (configured / "top_gaps.json").exists():
        return configured, is_demo_manifest(configured)
    return DEMO_OUTPUT, True


def verdict_color(verdict: str) -> str:
    return {
        "IGNORED": "#f05252",
        "UNDER-PRIORITIZED": "#f5a524",
        "MISUNDERSTOOD": "#8b5cf6",
        "COVERED": "#10b981",
        "REVIEW_REQUIRED": "#64748b",
    }.get(verdict, "#64748b")


def first(item: dict[str, Any], *names: str, default: Any = None) -> Any:
    for name in names:
        if item.get(name) is not None:
            return item[name]
    return default


def confidence_value(gap: dict[str, Any]) -> tuple[float, str]:
    calibrated = gap.get("calibrated_confidence")
    if calibrated is not None:
        return float(calibrated), "calibrated probability"
    metadata = gap.get("metadata") if isinstance(gap.get("metadata"), dict) else {}
    raw = first(gap, "confidence", "raw_confidence", default=metadata.get("raw_confidence", 0.0))
    status = str(
        first(
            gap,
            "confidence_kind",
            default=metadata.get("confidence_status", "uncalibrated_score_not_probability"),
        )
    ).replace("_", " ")
    return float(raw), status


st.set_page_config(
    page_title="The Silent Stakeholder",
    page_icon="◌",
    layout="wide",
)
st.markdown(
    """
    <style>
      .block-container {max-width: 1240px; padding-top: 2rem;}
      .eyebrow {letter-spacing:.14em; text-transform:uppercase; color:#64748b;
                font-size:.74rem; font-weight:700;}
      .hero {font-size:2.6rem; line-height:1.05; letter-spacing:-.04em; margin:.2rem 0 .5rem;}
      .subtle {color:#64748b; max-width:820px;}
      .gap-card {border:1px solid rgba(100,116,139,.28); border-radius:16px;
                 padding:1rem 1.1rem; margin:.7rem 0; background:rgba(15,23,42,.025);}
      .quote {border-left:3px solid #94a3b8; padding:.45rem .8rem; color:#334155;
              background:rgba(148,163,184,.09); border-radius:0 8px 8px 0;}
      .demo {background:#fff7ed; color:#9a3412; border:1px solid #fdba74;
             padding:.5rem .75rem; border-radius:10px; font-weight:650;}
      .mono {font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.85em;}
    </style>
    """,
    unsafe_allow_html=True,
)

base, demo_mode = artifact_dir()
top_payload = load_json(base / "top_gaps.json", [])
gap_payload = load_json(base / "gaps.json", top_payload)
signal_payload = load_json(base / "signals.json", [])
roadmap_payload = load_json(base / "roadmap.json", [])
manifest = load_json(base / "run_manifest.json", {})
demo_mode = demo_mode or manifest.get("mode") == "demo_fixture"

gaps = records(top_payload, ("gaps", "top_gaps", "items"))
all_gaps = records(gap_payload, ("gaps", "items")) or gaps
signals = records(signal_payload, ("signals", "items"))
roadmap = records(roadmap_payload, ("roadmap", "items"))
signals_by_id = {str(first(row, "id", "signal_id", default="")): row for row in signals}
roadmap_by_id = {str(first(row, "id", "roadmap_id", default="")): row for row in roadmap}

st.markdown('<div class="eyebrow">Evidence-grounded product intelligence</div>', unsafe_allow_html=True)
st.markdown('<div class="hero">The Silent Stakeholder</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtle">Latent user needs compared with the public engineering roadmap—'
    "ranked by a priority proxy and defensible evidence, not complaint volume alone.</div>",
    unsafe_allow_html=True,
)
if demo_mode:
    st.markdown(
        '<div class="demo">DEMO DATA — these are synthetic fixtures for interface and contract '
        "testing, not product findings.</div>",
        unsafe_allow_html=True,
    )

scope = manifest.get("scope", {})
cols = st.columns(4)
cols[0].metric("Candidate gaps", len(all_gaps))
cols[1].metric("Verified top gaps", len(gaps))
cols[2].metric("Signals inspected", len(signals))
cols[3].metric("Roadmap records", len(roadmap))
scope_values = [
    scope.get("product") or scope.get("repository") or scope.get("package_name"),
    scope.get("analysis_mode") or scope.get("signal_window"),
    scope.get("roadmap_snapshot"),
]
if isinstance(scope.get("evidence_window"), dict):
    window = scope["evidence_window"]
    scope_values.append(f"{window.get('start', '?')} → {window.get('end', '?')}")
if any(scope_values):
    st.caption(
        "Scope: "
        + " · ".join(str(value) for value in scope_values if value)
    )

overview_tab, evidence_tab, calibration_tab, challenge_tab, provenance_tab = st.tabs(
    ["Top gaps", "Evidence trace", "Confidence", "Challenge mode", "Provenance"]
)

with overview_tab:
    if not gaps:
        st.info("No ranked artifact found. Run `python -m src.run demo` or a production pipeline.")
    for index, gap in enumerate(gaps, start=1):
        rank = int(first(gap, "rank", default=index))
        title = str(first(gap, "latent_need", "need", "title", default="Untitled need"))
        verdict = str(first(gap, "verdict", default="REVIEW_REQUIRED")).upper()
        metadata = gap.get("metadata") if isinstance(gap.get("metadata"), dict) else {}
        public_state = str(metadata.get("public_planning_state") or verdict).upper()
        jtbd = str(first(gap, "jtbd", "jtbd_statement", default=""))
        opportunity = float(first(gap, "opportunity_score", default=0.0))
        confidence, confidence_kind = confidence_value(gap)
        score = float(first(gap, "rank_score", "score", default=confidence * opportunity))
        with st.container(border=True):
            left, middle, right = st.columns([6, 2, 2])
            left.markdown(f"### {rank}. {title}")
            if jtbd:
                left.write(jtbd)
            middle.markdown(
                f"<span style='color:{verdict_color(public_state)};font-weight:800'>"
                f"{public_state.replace('_', ' ')}</span>",
                unsafe_allow_html=True,
            )
            middle.metric("Priority proxy", f"{opportunity:.1f}/20")
            right.metric("Rank score", f"{score:.3f}")
            if "uncalibrated" in confidence_kind.casefold():
                right.caption(f"Evidence score: {confidence:.3f} (uncalibrated)")
            else:
                right.caption(f"{confidence_kind.title()}: {confidence:.3f}")

with evidence_tab:
    selected = st.selectbox(
        "Select a gap",
        options=list(range(len(gaps))),
        format_func=lambda idx: f"#{first(gaps[idx], 'rank', default=idx + 1)} — "
        f"{first(gaps[idx], 'latent_need', 'need', 'title', default='Untitled')}"
        if gaps
        else "No gaps",
        disabled=not gaps,
    )
    if gaps:
        gap = gaps[selected]
        evidence = gap.get("evidence", {}) if isinstance(gap.get("evidence"), dict) else {}
        signal_ids = first(
            evidence, "signal_ids", default=first(gap, "supporting_signal_ids", default=[])
        )
        quotes = evidence.get("quotes", [])
        quote_by_id = {
            str(first(quote, "id", "signal_id", default="")): first(
                quote, "span", "quote", default=""
            )
            for quote in quotes
            if isinstance(quote, dict)
        }
        st.markdown("#### Supporting user signals")
        for signal_id in signal_ids or []:
            source = signals_by_id.get(str(signal_id), {})
            quote = quote_by_id.get(str(signal_id)) or first(source, "text", "review", default="")
            rating = first(source, "rating", "star", default="—")
            st.markdown(
                f"<div class='quote'><span class='mono'>{signal_id}</span> · rating {rating}<br>"
                f"{quote}</div>",
                unsafe_allow_html=True,
            )
        roadmap_id = str(first(gap, "matched_roadmap_id", "roadmap_id", default=""))
        match = roadmap_by_id.get(roadmap_id, {})
        st.markdown("#### Closest public roadmap evidence")
        if roadmap_id:
            st.markdown(
                f"<div class='quote'><span class='mono'>{roadmap_id}</span><br>"
                f"{first(match, 'title', default='Roadmap record unavailable in artifact')}</div>",
                unsafe_allow_html=True,
            )
        st.caption(
            "Verified evidence means the IDs and quote spans exist in the cached input. It does not "
            "prove access to a product team's private intent."
        )

with calibration_tab:
    calibration = manifest.get("calibration", {})
    calibrated = bool(calibration.get("calibrated"))
    st.subheader("Probability status")
    if calibrated:
        st.success("This run reports cross-fitted calibrated probabilities.")
        c1, c2, c3 = st.columns(3)
        c1.metric("Human labels", calibration.get("label_count", "—"))
        c2.metric("Brier", f"{calibration.get('brier', 0):.3f}")
        c3.metric("ECE", f"{calibration.get('ece', 0):.3f}")
    else:
        st.warning(
            "This run contains ranking scores, not probability claims. Add independent human labels "
            "and run cross-fitted calibration before showing percentages."
        )
    image_path = base / "calibration.png"
    if image_path.exists():
        st.image(str(image_path), caption="Out-of-fold reliability diagram")
    if gaps:
        chart_rows = []
        for gap in gaps:
            features = gap.get("confidence_features") or gap.get("features", {})
            if isinstance(features, dict):
                chart_rows.append(
                    {
                        "gap": f"#{first(gap, 'rank', default='?')}",
                        **{str(k): float(v) for k, v in features.items()},
                    }
                )
        if chart_rows:
            st.bar_chart(chart_rows, x="gap", stack=False)

with challenge_tab:
    query = st.text_input("A judge proposes a missing need", placeholder="e.g. reliable offline editing")
    if query:
        terms = {term for term in query.lower().split() if len(term) > 2}
        scored: list[tuple[int, dict[str, Any]]] = []
        for gap in all_gaps:
            haystack = " ".join(
                str(first(gap, name, default="")) for name in ("latent_need", "need", "jtbd", "symptom")
            ).lower()
            scored.append((sum(term in haystack for term in terms), gap))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        matches = [gap for score, gap in scored if score > 0][:5]
        if matches:
            for gap in matches:
                st.write(
                    f"**Rank {first(gap, 'rank', default='outside top-k')}** · "
                    f"{first(gap, 'latent_need', 'need', default='Untitled')} · "
                    f"{first(gap, 'verdict', default='REVIEW_REQUIRED')}"
                )
        else:
            st.error(
                "No generated need matches this challenge. Record it as a measured recall miss; "
                "do not improvise an evidence trace."
            )

with provenance_tab:
    st.json(manifest or {"status": "No run manifest found", "artifact_directory": str(base)})
    st.caption(f"Artifact directory: {base}")
