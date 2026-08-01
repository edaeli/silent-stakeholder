"""Read-only Streamlit explorer for cached Silent Stakeholder artifacts."""

from __future__ import annotations

import hashlib
import html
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


def load_manifest(directory: Path) -> dict[str, Any]:
    """Read a run manifest, treating unreadable as *unknown* rather than raising.

    Provenance is a safety signal, so it has to degrade instead of crashing: a
    live re-run interrupted mid-write leaves truncated JSON, and the explorer
    must then show the DEMO banner rather than a traceback in front of judges.

    Deliberately NOT applied to data artifacts. A corrupt `gaps.json` must fail
    loudly — silently rendering "no gaps" would be a false statement about the
    run, which is worse than an error page.

    Returns `{}` for missing, unparseable, or wrongly-shaped manifests; callers
    read an empty manifest as unknown provenance, which resolves to demo.
    """

    try:
        payload = load_json(directory / "run_manifest.json", {})
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def is_demo_manifest(directory: Path) -> bool:
    """Unknown provenance resolves to demo, so the banner shows rather than hides."""

    manifest = load_manifest(directory)
    return not manifest or manifest.get("mode") == "demo_fixture"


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


# Two parallel vocabularies reach this function and BOTH must be handled.
# `verdict` is src/schema.py's GapVerdict. `public_planning_state` is the
# cautious public-scope wording the cards actually display, and it is what the
# overview tab passes in. Dropping the planning-state keys once made every row
# on every artifact render grey, because real gaps always carry that metadata.
VERDICT_COLORS = {
    # GapVerdict
    "IGNORED": "#f05252",
    "UNDER-PRIORITIZED": "#f5a524",
    "MISUNDERSTOOD": "#8b5cf6",
    "COVERED": "#10b981",
    "REVIEW_REQUIRED": "#64748b",
    # public_planning_state, aligned with the verdict it narrates
    "NO_PUBLIC_MATCH": "#f05252",
    "ACKNOWLEDGED_UNSCHEDULED": "#f5a524",
    "PARTIAL_COVERAGE_HYPOTHESIS": "#8b5cf6",
    "PUBLIC_MATCH": "#10b981",
}


def verdict_color(verdict: str) -> str:
    return VERDICT_COLORS.get(str(verdict).upper(), "#64748b")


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
      /* .gap-card/.quote/.mono were dropped with the raw-HTML evidence
         rendering; quotes now use native Streamlit components. */
      .demo {background:#fff7ed; color:#9a3412; border:1px solid #fdba74;
             padding:.5rem .75rem; border-radius:10px; font-weight:650;}
    </style>
    """,
    unsafe_allow_html=True,
)

base, demo_mode = artifact_dir()
top_payload = load_json(base / "top_gaps.json", [])
gap_payload = load_json(base / "gaps.json", top_payload)
signal_payload = load_json(base / "signals.json", [])
roadmap_payload = load_json(base / "roadmap.json", [])
manifest = load_manifest(base)
verification_payload = load_json(base / "verification.json", [])
demo_mode = demo_mode or manifest.get("mode") == "demo_fixture"

gaps = records(top_payload, ("gaps", "top_gaps", "items"))
all_gaps = records(gap_payload, ("gaps", "items")) or gaps
signals = records(signal_payload, ("signals", "items"))
roadmap = records(roadmap_payload, ("roadmap", "items"))
verifications = records(verification_payload, ("verification", "items"))
signals_by_id = {str(first(row, "id", "signal_id", default="")): row for row in signals}
roadmap_by_id = {str(first(row, "id", "roadmap_id", default="")): row for row in roadmap}
verification_by_gap = {str(row.get("gap_id") or ""): row for row in verifications}


def stale_artifact_reasons(manifest: dict[str, Any]) -> list[str]:
    """Compare the manifest's recorded hashes against the checked-out code.

    A cached artifact can outlive the code that produced it. Rendering it as
    current is how a demo ends up defending numbers the pipeline no longer
    produces, so the mismatch is surfaced rather than silently tolerated.
    """
    repro = manifest.get("reproducibility")
    if not isinstance(repro, dict):
        return []
    reasons: list[str] = []

    # This is a safety gate, so it fails CLOSED: anything that prevents the
    # comparison is reported, never silently treated as a pass. A contract file
    # that cannot be read is itself evidence the artifact predates the current
    # tree -- a renamed or deleted stage is exactly the case that must warn.
    config_path = ROOT / "config" / "pipeline.json"
    recorded_config = repro.get("pipeline_config_sha256")
    if recorded_config:
        try:
            current = hashlib.sha256(config_path.read_bytes()).hexdigest()
        except OSError:
            reasons.append("`config/pipeline.json` is unreadable, so this run cannot be verified")
        else:
            if current != recorded_config:
                reasons.append("`config/pipeline.json` changed since this run")

    files = repro.get("inference_contract_files")
    recorded_contract = repro.get("inference_contract_sha256")
    if recorded_contract and isinstance(files, list) and files:
        digest = hashlib.sha256()
        unreadable: list[str] = []
        for name in sorted(str(item) for item in files):
            digest.update(name.encode("utf-8"))
            digest.update(b"\0")
            try:
                digest.update((ROOT / name).read_bytes())
            except OSError:
                unreadable.append(name)
            digest.update(b"\0")
        if unreadable:
            reasons.append(
                "pipeline source is missing or unreadable, so this run cannot be verified: "
                + ", ".join(f"`{name}`" for name in unreadable)
            )
        elif digest.hexdigest() != recorded_contract:
            reasons.append("pipeline code (`needs`/`gaps`/`verify`) changed since this run")
    return reasons


def evidence_identity(gap: dict[str, Any]) -> str:
    """A dedupe key derived from the evidence, not the wording.

    Titles get reworded, and title-matching then files a second copy of the same
    finding into someone's real repository. The set of cited signal IDs is the
    stable identity of a finding: rephrase the need all you like, it is the same
    gap if it rests on the same evidence.
    """
    evidence = gap.get("evidence") if isinstance(gap.get("evidence"), dict) else {}
    ids = evidence.get("signal_ids") or gap.get("supporting_signal_ids") or []
    canonical = ",".join(sorted(str(item) for item in ids))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]


def ticket_draft(gap: dict[str, Any]) -> str:
    """Render a gap as a human-reviewable issue draft.

    Deliberately a draft and never a filed issue: nothing here writes to an
    external repository. Only verification-valid spans are quoted, so a draft
    cannot carry text the pipeline could not prove came from a real review.
    """
    metadata = gap.get("metadata") if isinstance(gap.get("metadata"), dict) else {}
    need = str(first(gap, "latent_need", "need", "title", default="Untitled need"))
    jtbd = str(first(gap, "jtbd", "jtbd_statement", default="")).strip()
    verdict = str(first(gap, "verdict", default="REVIEW_REQUIRED"))
    roadmap_id = str(first(gap, "matched_roadmap_id", "roadmap_id", default=""))
    spans, has_record = verified_spans(str(gap.get("id") or ""))

    lines = [
        f"# {need}",
        "",
        "> **DRAFT — not filed.** Generated by The Silent Stakeholder from user-signal "
        "evidence. Requires human review before it becomes an issue.",
        "",
        "## The job users are trying to do",
        jtbd or "_Not recorded for this gap._",
        "",
        "## Why this is a gap",
        f"Verdict: **{verdict}**"
        + (f" against the closest public roadmap record `{roadmap_id}`." if roadmap_id else "."),
    ]

    match = roadmap_by_id.get(roadmap_id, {})
    if match:
        lines += ["", f"Closest existing record: {first(match, 'title', default=roadmap_id)}"]

    lines += ["", "## Acceptance criteria"]
    if jtbd:
        lines.append(f"- A user can complete this without a workaround: {jtbd}")
    lines += [
        "- The behaviour holds for the cited scenarios below, not only the reported symptom.",
        "- Regression coverage references at least one cited signal ID.",
    ]

    # Two constraints shape this section. A gap can cite hundreds of signals
    # (398 on the strongest real one), which is unusable in an issue tracker;
    # and the review corpus has an unresolved redistribution licence, so a
    # downloadable file is a distribution vector in a way an on-screen view is
    # not. IDs are the durable reference and travel freely; the verbatim text
    # stays in the restricted artifact.
    quote_budget = 8
    lines += ["", "## Evidence (verified spans only)"]
    if not has_record:
        lines.append(
            "_No verification record for this gap. Quotes withheld — re-run the pipeline._"
        )
    elif not spans:
        lines.append("_No span passed verification._")
    else:
        ordered = sorted(spans.items())
        for signal_id, span in ordered[:quote_budget]:
            excerpt = " ".join(span.split())
            if len(excerpt) > 220:
                excerpt = excerpt[:217].rstrip() + "…"
            lines.append(f'- `{signal_id}` — "{excerpt}"')
        remaining = len(ordered) - quote_budget
        if remaining > 0:
            lines.append(
                f"- _…and {remaining} further verified signal(s). All {len(ordered)} IDs are "
                "recorded in the run artifact; excerpts are capped here because the review "
                "corpus has an unresolved redistribution licence._"
            )

    weakest = metadata.get("weakest_assumption")
    if isinstance(weakest, dict) and weakest.get("factor"):
        lines += [
            "",
            "## Risk / weakest assumption",
            f"{weakest.get('factor')} — {weakest.get('why', '')}",
        ]
        if weakest.get("what_would_change_it"):
            lines.append(f"What would change it: {weakest['what_would_change_it']}")

    counter = metadata.get("counterevidence")
    if isinstance(counter, dict) and int(counter.get("count") or 0):
        lines += [
            "",
            "## Counterevidence",
            f"{counter['count']} cited signal(s) read as positive about this area "
            f"({counter.get('basis', 'n/a')}).",
        ]

    scope = manifest.get("scope") if isinstance(manifest.get("scope"), dict) else {}
    lines += [
        "",
        "## Provenance",
        f"- Gap ID: `{gap.get('id', '?')}`",
        f"- Evidence identity (dedupe key): `{evidence_identity(gap)}`",
        f"- Product/scope: {scope.get('product', 'unrecorded')}",
        f"- Analysis as-of: {scope.get('analysis_as_of', 'unrecorded')}",
        f"- Produced at commit: `{manifest.get('code_version', 'unrecorded')}`",
        "- Confidence: "
        + (
            "uncalibrated evidence score, not a probability"
            if not manifest.get("calibration", {}).get("calibrated")
            else "calibrated probability"
        ),
        "",
        "_Public roadmap records are a planning proxy. Absence from them is "
        '"no matching artifact in the inspected public scope", not evidence of intent._',
    ]
    if not demo_mode:
        lines += [
            "",
            "_Quoted review text is licence-restricted and excerpt-capped. Do not "
            "redistribute this draft outside the team; cite signal IDs instead._",
        ]
    return "\n".join(lines)


def verified_spans(gap_id: str) -> tuple[dict[str, str], bool]:
    """Return {signal_id: verified span} and whether a verification record exists.

    Only spans the verifier confirmed against immutable source text are
    returned. The UI must never fall back to raw signal text: an unverified
    quote on screen undoes the entire anti-hallucination argument, and the
    fallback is indistinguishable from a verified quote once rendered.
    """
    record = verification_by_gap.get(str(gap_id))
    if not record:
        return {}, False
    spans: dict[str, str] = {}
    for report in record.get("quote_reports") or []:
        if not isinstance(report, dict) or not report.get("valid"):
            continue
        signal_id = str(report.get("id") or "")
        span = str(report.get("matched_span") or "")
        if signal_id and span:
            spans[signal_id] = span
    return spans, True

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

_stale = stale_artifact_reasons(manifest if isinstance(manifest, dict) else {})
if _stale:
    st.error(
        "**Stale artifact.** These results were produced by code or configuration that no "
        "longer matches this checkout, so the numbers on screen may not be what the pipeline "
        "would produce now: "
        + "; ".join(_stale)
        + ". Re-run before presenting."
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

(
    overview_tab,
    evidence_tab,
    rank_tab,
    calibration_tab,
    challenge_tab,
    provenance_tab,
) = st.tabs(
    ["Top gaps", "Evidence trace", "Why this rank", "Confidence", "Challenge mode", "Provenance"]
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
            # `public_state` originates in the artifact, so it is escaped before
            # reaching raw HTML. The colour comes from a fixed lookup. This is
            # the only site where non-literal content is interpolated into
            # markup anywhere in the app.
            middle.markdown(
                f"<span style='color:{verdict_color(public_state)};font-weight:800'>"
                f"{html.escape(public_state.replace('_', ' '))}</span>",
                unsafe_allow_html=True,
            )
            middle.metric("Priority proxy", f"{opportunity:.1f}/20")
            right.metric("Rank score", f"{score:.3f}")
            if "uncalibrated" in confidence_kind.casefold():
                right.caption(f"Evidence score: {confidence:.3f} (uncalibrated)")
            else:
                right.caption(f"{confidence_kind.title()}: {confidence:.3f}")

            stability = metadata.get("verdict_stability")
            if isinstance(stability, dict) and stability.get("borderline"):
                margin = stability.get("margin_to_flip")
                # An absent margin is unknown, not zero. Coercing it to 0.0000
                # would read as "already flipped", which is a stronger claim
                # than the artifact supports.
                margin_text = (
                    f"moved by {float(margin):.4f}"
                    if isinstance(margin, (int, float))
                    else "moved (margin not recorded for this gap)"
                )
                st.warning(
                    f"**Borderline verdict.** Flips to "
                    f"{stability.get('flips_to', '?')} if the "
                    f"`{stability.get('governing_gate', '?')}` gate {margin_text}. "
                    "That gate is an unfitted default — treat this as a soft label."
                )

            # Every number on a card must be openable in one click, or a judge
            # will ask about exactly the one that is not.
            with st.expander("Why this verdict — open the arithmetic"):
                if isinstance(stability, dict):
                    st.markdown("**Verdict stability**")
                    st.caption(str(stability.get("note") or ""))

                breakdown = metadata.get("score_breakdown")
                if isinstance(breakdown, dict):
                    st.markdown("**Score arithmetic**")
                    st.caption(str(breakdown.get("formula") or ""))
                    caveat = breakdown.get("not_a_probability")
                    if caveat:
                        st.info(str(caveat))
                    terms = breakdown.get("terms") or breakdown.get("contributions")
                    if isinstance(terms, list) and terms:
                        st.dataframe(terms, use_container_width=True, hide_index=True)
                    else:
                        st.json(
                            {
                                k: v
                                for k, v in breakdown.items()
                                if k not in {"formula", "not_a_probability", "terms"}
                            }
                        )

                weakest = metadata.get("weakest_assumption")
                if isinstance(weakest, dict) and weakest.get("factor"):
                    st.markdown("**Weakest assumption** (stated by us, not left to be found)")
                    st.write(f"{weakest.get('factor')} — {weakest.get('why', '')}")
                    if weakest.get("what_would_change_it"):
                        st.caption(f"What would change it: {weakest['what_would_change_it']}")

                counter = metadata.get("counterevidence")
                if isinstance(counter, dict):
                    count = int(counter.get("count") or 0)
                    st.markdown("**Counterevidence**")
                    if count:
                        st.write(
                            f"{count} cited signal(s) read as positive about this area "
                            f"({float(counter.get('share_of_evidence') or 0):.0%} of evidence)."
                        )
                        for row in counter.get("detail") or []:
                            if isinstance(row, dict):
                                sentiment = row.get("sentiment")
                                shown = f"{float(sentiment):+.2f}" if isinstance(
                                    sentiment, (int, float)
                                ) else "—"
                                st.caption(f"{row.get('id', '?')} · sentiment {shown}")
                            else:
                                st.caption(str(row))
                    else:
                        st.caption(
                            "No cited signal contradicts this need "
                            f"({counter.get('basis', 'n/a')})."
                        )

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
        spans, has_record = verified_spans(str(gap.get("id") or ""))

        st.markdown("#### Supporting user signals")
        if not has_record:
            st.error(
                "**No verification record for this gap.** Quotes are hidden. A quote is "
                "only shown after `src/verify.py` matches it against the immutable source "
                "text; without that record there is nothing to prove it was not fabricated. "
                "Re-run the pipeline so `verification.json` is written."
            )
        else:
            shown = hidden = 0
            for signal_id in signal_ids or []:
                source = signals_by_id.get(str(signal_id), {})
                rating = first(source, "rating", "star", default="—")
                span = spans.get(str(signal_id))
                if span:
                    shown += 1
                    # Native components only: model- and user-authored text is
                    # never interpolated into raw HTML.
                    st.caption(f"{signal_id} · rating {rating} · verified")
                    st.markdown(f"> {span}")
                else:
                    hidden += 1
                    st.caption(f"{signal_id} · rating {rating}")
                    st.warning("Quote failed verification and is not displayed.")
            if hidden:
                st.warning(
                    f"{hidden} of {shown + hidden} cited signals have no verified span. "
                    "Treat this gap's evidence as incomplete."
                )

        roadmap_id = str(first(gap, "matched_roadmap_id", "roadmap_id", default=""))
        match = roadmap_by_id.get(roadmap_id, {})
        st.markdown("#### Closest public roadmap evidence")
        if roadmap_id:
            st.caption(roadmap_id)
            st.markdown(
                f"> {first(match, 'title', default='Roadmap record unavailable in artifact')}"
            )
        st.caption(
            "A displayed quote is an exact span matched against the cached source text. "
            "Absence from the inspected public scope is not proof of a team's private intent."
        )

        st.markdown("#### Turn this into work")
        st.caption(
            "A reviewable issue draft carrying the verified evidence, acceptance criteria, "
            "the weakest assumption and full provenance. Nothing is filed: this app never "
            "writes to an external repository. Duplicates are keyed on the cited-evidence "
            f"set (`{evidence_identity(gap)}`), not the title, so rewording the need does "
            "not create a second issue."
        )
        draft = ticket_draft(gap)
        st.download_button(
            "Download issue draft (.md)",
            data=draft,
            file_name=f"gap-{gap.get('id', 'draft')}.md",
            mime="text/markdown",
        )
        with st.expander("Preview the draft"):
            st.code(draft, language="markdown")

with rank_tab:
    # "Why rank this #1?" is a question the brief promises judges will ask.
    # The rank is a product of two recorded numbers, so the answer is
    # arithmetic that decomposes -- not a model's opinion about importance.
    st.caption(
        "Rank score = evidence score × priority proxy. Both are recorded per gap, so any "
        "ordering decomposes into the factor that decided it. Nothing here is a model's "
        "judgement about importance."
    )
    if len(gaps) < 2:
        st.info("At least two ranked gaps are needed to compare an ordering.")
    else:
        def _label(index: int) -> str:
            gap = gaps[index]
            return (
                f"#{first(gap, 'rank', default=index + 1)} — "
                f"{first(gap, 'latent_need', 'need', default='Untitled')[:60]}"
            )

        pick = st.columns(2)
        a_index = pick[0].selectbox("Higher-ranked", range(len(gaps)), 0, format_func=_label)
        b_index = pick[1].selectbox("Compared with", range(len(gaps)), 1, format_func=_label)

        if a_index == b_index:
            st.info("Pick two different gaps.")
        else:
            def _parts(gap: dict[str, Any]) -> tuple[float, float, float, list[dict[str, Any]]]:
                metadata = gap.get("metadata") if isinstance(gap.get("metadata"), dict) else {}
                breakdown = metadata.get("score_breakdown") or {}
                evidence = float(breakdown.get("evidence_score") or confidence_value(gap)[0])
                priority = float(first(gap, "opportunity_score", default=0.0))
                total = float(first(gap, "rank_score", "score", default=evidence * priority))
                terms = breakdown.get("terms")
                return evidence, priority, total, terms if isinstance(terms, list) else []

            a_gap, b_gap = gaps[a_index], gaps[b_index]
            a_ev, a_pr, a_total, a_terms = _parts(a_gap)
            b_ev, b_pr, b_total, b_terms = _parts(b_gap)

            cols = st.columns(3)
            cols[0].markdown("**Evidence score**")
            cols[0].write(f"{a_ev:.4f} vs {b_ev:.4f}")
            cols[0].caption(f"Δ {a_ev - b_ev:+.4f}")
            cols[1].markdown("**Priority proxy**")
            cols[1].write(f"{a_pr:.3f} vs {b_pr:.3f}")
            cols[1].caption(f"Δ {a_pr - b_pr:+.3f}")
            cols[2].markdown("**Rank score**")
            cols[2].write(f"{a_total:.4f} vs {b_total:.4f}")
            cols[2].caption(f"Δ {a_total - b_total:+.4f}")

            # Naming the deciding factor is the point. The interesting case is
            # disagreement: the lower-ranked gap can hold the better evidence
            # and still lose on priority, and that must be said out loud.
            evidence_favours_a = a_ev > b_ev
            priority_favours_a = a_pr > b_pr
            if evidence_favours_a and priority_favours_a:
                st.success(
                    "**Both factors agree.** The higher-ranked gap has both the stronger "
                    "evidence score and the higher priority proxy — the ordering is not "
                    "resting on one number."
                )
            elif not evidence_favours_a and priority_favours_a:
                st.warning(
                    f"**The factors disagree, and priority decided it.** "
                    f"`{first(b_gap, 'latent_need', default='the lower-ranked gap')}` actually "
                    f"holds the *stronger evidence score* ({b_ev:.4f} vs {a_ev:.4f}); it ranks "
                    f"lower because its priority proxy is {b_pr:.3f} against {a_pr:.3f}. "
                    "Say this before a judge finds it."
                )
            elif evidence_favours_a and not priority_favours_a:
                st.warning(
                    "**The factors disagree, and evidence decided it.** The higher-ranked gap "
                    "wins on evidence score despite the lower priority proxy."
                )
            else:
                st.error(
                    "**Both factors favour the lower-ranked gap.** That should be impossible "
                    "under `evidence × priority` — treat this artifact as suspect."
                )

            weights = {str(t.get("feature")): t for t in a_terms if isinstance(t, dict)}
            rows_out = []
            for term in b_terms:
                if not isinstance(term, dict):
                    continue
                name = str(term.get("feature"))
                mine = weights.get(name, {})
                a_contrib = float(mine.get("contribution") or 0.0)
                b_contrib = float(term.get("contribution") or 0.0)
                rows_out.append(
                    {
                        "feature": name,
                        "weight": mine.get("weight", term.get("weight")),
                        "higher-ranked": round(a_contrib, 4),
                        "compared": round(b_contrib, 4),
                        "Δ contribution": round(a_contrib - b_contrib, 4),
                    }
                )
            if rows_out:
                rows_out.sort(key=lambda row: -abs(float(row["Δ contribution"])))
                st.markdown("**Which features moved the evidence score** (largest gap first)")
                st.dataframe(rows_out, hide_index=True)
                top = rows_out[0]
                if float(top["Δ contribution"]) == 0.0:
                    st.caption(
                        "No feature separates these two — their evidence scores differ only "
                        "through the sigmoid, so the ordering rests on the priority proxy."
                    )
                else:
                    st.caption(
                        f"`{top['feature']}` is the largest single difference "
                        f"({float(top['Δ contribution']):+.4f} contribution)."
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

    # The pipeline measures which features actually separate the gaps and which
    # sit at one value. Hiding that would leave a judge to discover it; showing
    # it is the strongest honest answer to "defend this number".
    diagnostics = next(
        (
            gap["metadata"]["feature_diagnostics"]
            for gap in gaps
            if isinstance(gap.get("metadata"), dict)
            and isinstance(gap["metadata"].get("feature_diagnostics"), dict)
        ),
        None,
    )
    if diagnostics:
        st.subheader("What this score is actually made of")
        constant = diagnostics.get("constant_features") or {}
        discriminating = diagnostics.get("discriminating_features") or {}
        weight_constant = diagnostics.get("weight_on_constant_features")

        left, right = st.columns(2)
        if isinstance(weight_constant, (int, float)):
            left.metric("Weight on non-discriminating features", f"{float(weight_constant):.0%}")
        score_range = diagnostics.get("evidence_score_range")
        if isinstance(score_range, (int, float)):
            right.metric("Evidence-score spread", f"{float(score_range):.3f}")

        if constant:
            st.markdown(
                f"**Constant on this run ({len(constant)}):** these carry no discriminating "
                "information here and are reported rather than renormalized away."
            )
            st.dataframe(
                [{"feature": k, "value": v} for k, v in sorted(constant.items())],
                hide_index=True,
            )
        if discriminating:
            st.markdown(f"**Discriminating ({len(discriminating)}):** these separate the gaps.")
            st.dataframe(
                [{"feature": k, "spread": v} for k, v in sorted(discriminating.items())],
                hide_index=True,
            )
        note = diagnostics.get("note")
        if note:
            st.caption(str(note))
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
    st.caption(
        f"Searches the full inventory of {len(all_gaps)} generated needs, not just the "
        f"ranked top {len(gaps)}. A need below the cut was cut for a measurable reason — "
        "that reason is the answer, not an improvised evidence trace."
    )
    query = st.text_input("A judge proposes a missing need", placeholder="e.g. reliable offline editing")
    if query:
        terms = {term for term in query.lower().split() if len(term) > 2}
        # Coverage of the judge's terms, normalized so a long query cannot
        # out-score a short one. Still lexical: see REQ-D-05 for the embedding
        # retrieval this should eventually share with the pipeline.
        scored: list[tuple[float, dict[str, Any]]] = []
        for gap in all_gaps:
            haystack = " ".join(
                str(first(gap, name, default=""))
                for name in ("latent_need", "need", "jtbd", "jtbd_statement", "symptom")
            ).lower()
            hits = sum(term in haystack for term in terms)
            scored.append((hits / len(terms) if terms else 0.0, gap))
        scored.sort(key=lambda pair: (-pair[0], str(first(pair[1], "id", default=""))))
        matches = [(score, gap) for score, gap in scored if score > 0][:5]
        if matches:
            top_k_ids = {str(first(g, "id", default="")) for g in gaps}
            for score, gap in matches:
                gap_id = str(first(gap, "id", default=""))
                in_top = gap_id in top_k_ids
                rank = first(gap, "rank", default=None)
                where = f"ranked #{rank} of {len(gaps)} shown" if in_top else "below the cut"
                st.markdown(
                    f"**{first(gap, 'latent_need', 'need', default='Untitled')}** — "
                    f"{first(gap, 'verdict', default='REVIEW_REQUIRED')} · {where}"
                )
                metadata = gap.get("metadata") if isinstance(gap.get("metadata"), dict) else {}
                bits = [f"term coverage {score:.0%}"]
                evidence_ids = (gap.get("evidence") or {}).get("signal_ids") or []
                if evidence_ids:
                    bits.append(f"{len(evidence_ids)} cited signals")
                matched_roadmap = first(gap, "matched_roadmap_id", "roadmap_id", default="")
                if matched_roadmap:
                    bits.append(f"nearest roadmap `{matched_roadmap}`")
                score_value, score_kind = confidence_value(gap)
                bits.append(f"{'uncalibrated ' if 'uncalibrated' in score_kind else ''}{score_value:.3f}")
                st.caption(" · ".join(bits))
                if not in_top:
                    weakest = metadata.get("weakest_assumption")
                    reason = (
                        weakest.get("factor")
                        if isinstance(weakest, dict) and weakest.get("factor")
                        else "ranked below the top-k cut on evidence score × priority proxy"
                    )
                    st.caption(f"Why it was cut: {reason}")
        else:
            best = scored[0][0] if scored else 0.0
            st.error(
                f"**Measured recall miss.** No generated need shares this vocabulary "
                f"(best term coverage across all {len(all_gaps)} needs: {best:.0%}). "
                "Record it as a miss — do not improvise an evidence trace."
            )

with provenance_tab:
    st.json(manifest or {"status": "No run manifest found", "artifact_directory": str(base)})
    st.caption(f"Artifact directory: {base}")
