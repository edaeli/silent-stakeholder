# REQ-E-06 — spec for the reviewer-packet export command

**Raised by:** Block E · **To:** Codex (`scripts/`, block-a) · **Priority:** unblocks the labelling P0

Codex is adding a command that exports a clean, private reviewer packet without
the committed answer key. This is the spec, so the packet round-trips instead of
producing labels that bind to nothing. Block E owns the label data and cannot
write `scripts/`.

Read `docs/LABEL_PIPELINE_CONTRACT.md` first — it traces what the calibrator
actually consumes, and it documents one trap that would waste the entire
labelling effort.

## Why a packet is needed at all

`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json` is committed in the same
directory as the worklist it answers. Block E created it; `eval/STATUS.md`
correctly called it out — *"a filename is not an access control."* Anyone or any
agent reading `eval/` can open it, and the labels are then contaminated silently
and unrecoverably. Exporting a packet that simply does not contain it removes the
hazard operationally, without deleting anything.

## What goes in the packet

| include | why |
|---|---|
| `eval/labeling_worklist.json` | the 30 calibration pairs |
| `eval/misunderstood_adjudication_blind.json` | the 3 ready must-ship rows |
| `docs/LABELING_INSTRUCTIONS.md` | process for both |
| a one-line `PACKET.txt`: source commit SHA + which run's artifacts the rows came from | the trap below makes this load-bearing |

## What must never go in

- **`eval/_answer_key.DO_NOT_OPEN_BEFORE_LABELING.json`** — the whole point.
- `docs/MISUNDERSTOOD_REVIEW.md` and `eval/wordpress_misunderstood_review.json` —
  the two AI pre-reviews. They contain conclusions that anchor a reviewer, and
  both are explicitly not human labels. Excluding them is what makes the packet
  blind.
- Anything from `data/` or `out/`, or any `evidence.quotes[].span` /
  `Signal.text` — licence boundary (`data/CLAUDE.md`). The worklist and blind
  sheet are already clean of these: need text is model-authored, roadmap text is
  public GitHub. **Verify rather than assume** if new fields get added.

## Write it outside the repo, or to a gitignored path

Default to something like `packet/` with a `.gitignore` entry, or a path outside
the clone. A packet committed back into the repo recreates the problem it exists
to solve, in git history where removal does not un-publish it.

## The return path — and the trap that makes it fragile

**Record which run produced the rows, and refuse to ingest labels against a
different one.**

Need and gap IDs are content hashes minted at *analyze* time, so they change when
the embedder changes. Measured, same ingest, only the backend differing: **4 of 4
identical need titles got different IDs** (`Nd0c2bd047896` → `Na772c730faea`,
and three more — table in the contract doc). Labels keyed to one run match
**zero** rows in another, and `_calibration_labels` then fails with *"found 0"*
rather than warning.

So the ingest side should:

1. Compare the packet's recorded run identity against the current run before
   matching. Mismatch → refuse loudly, naming both, rather than matching zero
   rows and reporting a count.
2. Report **matched vs. unmatched** counts. Silent partial binding is the failure
   mode to design against.
3. Never set `adjudicated: true` itself. That flag is the assertion that two
   humans reviewed and reconciled a row; only a human may set it. Rows with
   `adjudicated: false` are discarded by the calibrator (`src/run.py:347`), which
   is the safety property keeping the AI pre-reviews inert — do not weaken it.

**Salvage path** if labels already exist against a superseded run: re-key on
`(latent_need, roadmap_id)`. Roadmap IDs *are* stable — minted at ingest, verified
byte-identical across both backends — and titles are mostly stable, so this
recovers most rows and names the ones that fail. Offer it as an explicit opt-in
flag, not a default: need titles are not guaranteed either (2 of 6 changed
between backends, and `REQ-E-01` is precisely about titles being unreliable).

## Sequencing

The cheapest fix for all of the above is ordering, not code: **decide the shipping
configuration, regenerate the worklist from that run, then export the packet.**
Worth surfacing in the command's own output — if the run it is exporting is not
the one being shipped, say so.

## What block E is doing meanwhile

Not fabricating the labels. `eval/misunderstood_adjudication_blind.json` (3 rows,
verbatim, anchoring information withheld) and the 30-pair worklist are ready to
fill; `docs/LABEL_PIPELINE_CONTRACT.md` records exactly what has to be true for
the result to count. The product stays honestly uncalibrated —
`calibrated: false`, `label_count: 0`, `calibrated_confidence: null` — until two
humans finish.
