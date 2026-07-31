# docs/ — coordination and story surfaces

Owned by **block-e** (labels, adjudication, deck) — except `docs/blocks/*` and
`docs/contracts/README.md`, which the lead maintains, and `docs/status/BLOCK-<X>.md`,
where each block writes **only its own file**.

## Structure

- `blocks/BLOCK-{A,B,C,D,E}.md` — the five missions. BLOCK-C is **lead-owned**;
  teammates do not pick it up.
- `status/BLOCK-<X>.md` — one writer each, updated at every commit. This is the
  only cross-agent status channel; nobody sees your branch until a merge.
- `contracts/REQ-<block>-<n>-<slug>.md` — requests for changes to frozen files.
  Uniquely named new files, so they can never conflict.
- `PROMPTS.md` — onboarding + all missions. If a prompt needs fixing, fix it
  here and push; never re-message people with walls of text.
- The rest (`ARCHITECTURE.md`, `RESEARCH_AUDIT.md`, `DATA_CARD.md`, …) are the
  reference layer; keep claims consistent with `PLAN.md`'s audit notice.

## Rules

1. Every claim that reaches a slide must match a number reproducible from the
   pipeline. When output changes, the deck changes — same commit if possible.
2. Claim scope binds all prose here: reviews are 2016–17, the roadmap snapshot
   is 2026, public issues are a planning proxy. Write "no matching artifact in
   the inspected public scope", never "the team ignored this".
3. Nothing in docs/ may quote raw review text beyond short verified spans that
   the pipeline itself displays — the corpus license is unresolved.
