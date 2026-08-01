"""Demonstrate the junk-needs fix on a corpus that contains the bug.

The synthetic corpus below deliberately mixes three populations the demo fixture
does not contain: pure praise, praise that hides a real struggle, and two
distinct clusters that the offline labeller names identically. Run:

    FIRECODE_OFFLINE=true python verify_junk_needs_fix.py

No licensed review text is used or written anywhere.
"""

from __future__ import annotations

import json
from pathlib import Path

from src.needs import NeedConfig, infer_needs

PRAISE = [
    ("Great app!", 5),
    ("Amazing, love it", 5),
    ("Perfect, works well", 5),
    ("Best blogging app out there", 5),
    ("Love the design, so clean", 4),
]
PRAISE_WITH_FRICTION = [
    ("Great app, but photo upload fails on cellular", 5),
    ("Love it, however the editor loses my draft", 5),
    ("Excellent app, wish it had offline drafts", 4),
]
FRICTION_A = [
    ("Photo upload fails every time", 1),
    ("Photo upload keeps failing on my phone", 1),
    ("Photo upload stalls and never finishes", 2),
]
FRICTION_B = [
    ("Media gallery attach is broken", 2),
    ("Media gallery attach broke after update", 2),
    ("Media gallery attach does nothing", 1),
]
FRICTION_C = [
    ("Cannot log into my self hosted site", 1),
    ("Login to self hosted site fails", 1),
    ("Self hosted login password rejected", 2),
]


def build_corpus() -> list[dict[str, object]]:
    groups = [PRAISE, PRAISE_WITH_FRICTION, FRICTION_A, FRICTION_B, FRICTION_C]
    corpus: list[dict[str, object]] = []
    counter = 1
    for group in groups:
        for text, rating in group:
            corpus.append(
                {
                    "id": f"S{counter:06d}",
                    "source": "review",
                    "text": text,
                    "rating": rating,
                }
            )
            counter += 1
    return corpus


def summarize(label: str, needs: list[dict[str, object]]) -> None:
    titles = [str(need["latent_need"]) for need in needs]
    cited = {sid for need in needs for sid in need["supporting_signal_ids"]}
    print(f"\n{label}")
    print(f"  needs generated : {len(needs)}")
    print(f"  distinct titles : {len(set(titles))}")
    print(f"  signals cited   : {len(cited)}")
    for need in needs:
        merged = need["metadata"].get("merged_need_count", 1)
        flag = f"  [merged x{merged}]" if merged > 1 else ""
        print(
            f"    - {need['latent_need']:<42} "
            f"support={len(need['supporting_signal_ids']):<3}{flag}"
        )


def main() -> int:
    corpus = build_corpus()
    praise_ids = {row["id"] for row in corpus[: len(PRAISE)]}
    print(f"corpus: {len(corpus)} signals "
          f"({len(PRAISE)} pure praise, {len(PRAISE_WITH_FRICTION)} praise-with-friction, "
          f"{len(FRICTION_A) + len(FRICTION_B) + len(FRICTION_C)} friction)")

    base = {"cluster_similarity": 0.26, "min_cluster_size": 2, "llm_samples": 1}
    before = infer_needs(
        corpus,
        config=NeedConfig(**base, friction_filter=False, merge_similar_needs=False),
    )
    filtered = infer_needs(
        corpus,
        config=NeedConfig(**base, friction_filter=True, merge_similar_needs=False),
    )
    after = infer_needs(
        corpus,
        config=NeedConfig(**base, friction_filter=True, merge_similar_needs=True),
    )

    summarize("BEFORE  (no filter, no merge)", before)
    summarize("STEP 2  (friction filter on)", filtered)
    summarize("STEP 3  (filter + merge on)", after)

    print("\n--- assertions ---")
    ok = True

    before_praise = praise_ids & {
        sid for need in before for sid in need["supporting_signal_ids"]
    }
    after_praise = praise_ids & {
        sid for need in after for sid in need["supporting_signal_ids"]
    }
    print(f"  praise signals cited before : {len(before_praise)}")
    print(f"  praise signals cited after  : {len(after_praise)}")
    if after_praise:
        ok = False
        print("  FAIL: praise still reaching needs")
    else:
        print("  PASS: no pure-praise signal supports any need")

    rescued = {
        row["id"]
        for row in corpus[len(PRAISE) : len(PRAISE) + len(PRAISE_WITH_FRICTION)]
    }
    kept = rescued & {sid for need in after for sid in need["supporting_signal_ids"]}
    print(f"  high-rated friction reviews kept: {len(kept)}/{len(rescued)}")
    if not kept:
        ok = False
        print("  FAIL: friction hidden in 5-star reviews was discarded")
    else:
        print("  PASS: 5-star reviews reporting a struggle survived the gate")

    pre_merge = {sid for need in filtered for sid in need["supporting_signal_ids"]}
    post_merge = {sid for need in after for sid in need["supporting_signal_ids"]}
    print(f"  evidence IDs before merge   : {len(pre_merge)}")
    print(f"  evidence IDs after merge    : {len(post_merge)}")
    if pre_merge != post_merge:
        ok = False
        print(f"  FAIL: merge lost {sorted(pre_merge - post_merge)}")
    else:
        print("  PASS: merge conserved every evidence ID")

    if len(after) < len(filtered):
        print(f"  PASS: merge collapsed {len(filtered)} needs into {len(after)}")
    else:
        print("  NOTE: nothing was redundant enough to merge in this corpus")

    out = Path("out/junk_needs_verification.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(
            {
                "corpus_size": len(corpus),
                "needs_before": len(before),
                "needs_after_filter": len(filtered),
                "needs_after_merge": len(after),
                "praise_signals_cited_before": len(before_praise),
                "praise_signals_cited_after": len(after_praise),
                "evidence_conserved_through_merge": pre_merge == post_merge,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"\nwrote {out}")
    print("\nRESULT:", "ALL CHECKS PASSED" if ok else "FAILURES ABOVE")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
