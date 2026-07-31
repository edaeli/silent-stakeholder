---
name: latent-need-method
description: How this project infers LATENT needs instead of counting complaints — the seven lenses, JTBD reframing, Kano classification, and ODI opportunity scoring. Load BEFORE editing clustering, need extraction, aspect sentiment, or any prompt that asks a model what users "need". Triggers: "latent need", "needs.py", "cluster", "JTBD", "Kano", "opportunity score", "topic", "ABSA", "sentiment".
---

# Latent-need method

The brief is explicit: *listing frequent complaints scores poorly*. A frequency
ranking is a summarizer. This skill is how we avoid being one.

## The core distinction

- **First-order (a complaint):** "the editor keeps crashing." Loud, frequent,
  already in someone's tracker.
- **Second-order (a latent need):** the job the complaint blocks — "I need to
  trust that a draft survives an interruption, because I write on the move."

A latent need is one users **did not say out loud**. It shows up as a *pattern*,
not a statement. Rank by inferred need, never by mention count.

## The seven lenses (the deterministic core of the claim)

Frequency cannot distinguish a loud complaint from an unspoken need. These rules
can, and each is plain and auditable line by line — which is what survives a live
defense. A cluster's `latent_score` is the weighted activation of these lenses.

| Lens | Rule | Why it means "unsaid" |
|---|---|---|
| `praise_embedded_friction` | rating ≥4 **and** a contrast marker ("but", "only wish", "except") followed by a negative aspect | The signature silent stakeholder: happy enough never to file a ticket, so this pain never becomes a work item |
| `workaround` | "I have to", "manually", "every time I", "I just use X instead" | The user already solved it themselves; solved pain stops being reported |
| `churn_adjacent` | "uninstalled", "switched to", "going back to", "looking for an alternative" | Exit signal — these users leave instead of filing |
| `repeat_friction` | "every time", "always", "constantly", "again" | Chronic low-grade pain, individually too small to report, collectively decisive |
| `comparative` | names a competitor or alternative product | Reveals the expectation being violated, not just the defect |
| `cross_cluster_bridge` | supporting signals span ≥2 distinct clusters | A genuine second-order pattern, visible only when clusters are joined |
| `roadmap_negative_space` | cluster has no roadmap neighbour above `thresholds.low` | Structural blind spot rather than a deprioritized item |

A top-ranked gap driven **only** by volume, with no lens firing, is a red flag —
re-examine it before shipping. Prefer needs where ≥2 lenses agree.

## Reframing pipeline (per cluster, one LLM call)

1. **Cluster** the signals (embed → cluster; noise stays noise, never force-assign).
2. **Aspect sentiment** per signal → `(aspect, polarity, intensity)`, so
   "slow export" and "love the export" do not collapse into one "export" topic.
3. **Second-order lift** — one schema-constrained call returning
   `latent_need`, `jtbd_statement`, `kano_class`, `root_cause_hypothesis`,
   `symptom`, `supporting_signal_ids`.

Keep **both** `symptom` and `jtbd_statement`. `src/gaps.py` needs the pair to
separate "the roadmap addresses the symptom" from "the roadmap addresses the
job" — that difference *is* the MISUNDERSTOOD verdict.

`root_cause_hypothesis` must be phrased as a hypothesis. We infer causes; we do
not observe them.

## Kano classification — why it stayed unsaid

- `basic` — assumed by users, so rarely articulated. **Latent gold.**
- `excitement` — unimagined, so cannot be articulated. **Latent gold.**
- `performance` — users state these out loud. A top gap that is purely
  performance-class deserves extra scrutiny; it may just be a loud complaint.

## ODI opportunity score

Use Ulwick's established formula rather than an invented weighting — "we used a
published formula" beats "we tuned some weights":

```
opportunity = importance + max(importance - satisfaction, 0)      # 0–20 scale
```

Proxy `importance` from volume × sentiment intensity; `satisfaction` from mean
sentiment on that aspect. >15 is an extreme opportunity, 12–15 is low-hanging.

## Defense lines

> "The cluster is the symptom. The JTBD reframe plus Kano class is the
> second-order inference. Priority comes from ODI opportunity score — a
> published formula — not from raw count."

> "This need is latent because *N* of seven lenses fired: it appears inside
> 4-star reviews, alongside self-described workarounds, and it bridges two
> otherwise unrelated clusters. Nobody filed it. That is the point."
