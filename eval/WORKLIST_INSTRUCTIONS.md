# How to label `labeling_worklist.csv`

One paragraph first: you are looking at a **need** (a latent job a user is
trying to do, inferred from a cluster of reviews) next to one **candidate
roadmap item** (a real GitHub issue). Decide whether the cited need is
actually supported and whether this roadmap item materially covers it. You do
**not** see the model's own verdict or confidence anywhere in this file --
that's deliberate. Reading the model's guess first is what quietly inflates a
calibration curve into meaning nothing (see `eval/CLAUDE.md`).

## Columns you fill in

For each row, fill your own `reviewer1_*` **or** `reviewer2_*` block (agree
ahead of time who is reviewer 1 and who is reviewer 2 -- both must label every
row independently, so don't split the sheet in half):

| Column | Values | Meaning |
|---|---|---|
| `need_supported` | `true` / `false` | Do the need's `latent_need`/`jtbd`/`symptom` text plausibly reflect a real, coherent need (not mixed praise, not two unrelated complaints mashed together)? |
| `public_artifact_match` | `none` / `partial` / `material` | How much does *this* roadmap item actually cover that need -- judged from its title/body/labels, not its milestone. |
| `public_claim_defensible` | `true` / `false` | If we said "the public roadmap does X about this need" on stage, could we defend it from this item's text alone? |
| `verdict` | `IGNORED` / `UNDER-PRIORITIZED` / `MISUNDERSTOOD` / `COVERED` | Your own independent verdict guess -- not a copy of anything, there is nothing to copy from. |
| `notes` | free text | Required on any row that isn't obvious. These notes become the live-defense answer for that pair. |

Leave `adjudicated_verdict` / `adjudicated_notes` blank -- that's filled in
afterward, together, only after both reviewers have labeled independently and
compared.

## Process (from `docs/ANNOTATION_GUIDE.md` / the labeling-protocol skill)

1. Both reviewers label all rows independently. Do not discuss rows while labeling.
2. Compare. Calculate raw agreement (rows where `verdict` matches) before any discussion.
3. High disagreement doesn't mean either of you was careless -- it means a
   verdict definition is ambiguous. Fix the definition, then keep going;
   don't silently paper over it row by row.
4. For disagreements, adjudicate together and fill `adjudicated_verdict` +
   `adjudicated_notes`. Never overwrite `reviewer1_*` / `reviewer2_*` -- the
   original independent labels must stay visible.
5. Some rows are `distractor_unscored` pairs (a need next to a roadmap item
   the model never matched it to) -- you can't tell which from this file,
   which is the point: label every row the same way. These exist to cover the
   low-similarity end of the range; expect several of them to land on
   `IGNORED` / `public_artifact_match=none`.

## Current status of this specific file

`eval/labeling_worklist.csv` right now has **9 pairs**, generated from
`examples/demo/gaps.json` -- a synthetic fixture (`"mode": "demo_fixture"`),
not real WordPress review/roadmap data. It exists to prove the tool works end
to end, and to give you something concrete to practice the process on. It is
**not** a 30-label calibration set and nothing labeled from it should be
merged into a real `eval/dev_labels.json`.

Once ingestion (M1) and a real M2/M3 run produce `out/gaps.json` +
`out/roadmap.json`, regenerate the real worklist with:

```
python3 eval/build_worklist.py \
  --gaps out/gaps.json --roadmap out/roadmap.json --needs out/needs.json \
  --out eval/labeling_worklist.csv --target 30
```

This overwrites `eval/labeling_worklist.csv` and
`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` (a separate file --
literally don't open it until after you've labeled, it holds the model's own
verdict/confidence per pair for later agreement scoring).

## Why this file is safe to hand around / commit

It only contains paraphrased `latent_need` / `jtbd` / `symptom` text (never a
verbatim review quote) plus public GitHub issue title/body/labels. No raw
review text crosses into this file, so it doesn't trip the redistribution
concern in the root `CLAUDE.md` even once it's built from real data.
