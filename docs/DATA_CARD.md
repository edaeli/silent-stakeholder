# Data card

## User signals

The planned source is `sealuzh/app_reviews` on Hugging Face. Its published card reports 288,065
English Android reviews with `package_name`, `review`, `date`, and `star` fields. The dataset is
historical and its card currently lists the license as unknown.

Consequences:

- Do not redistribute the full dataset in this repository.
- Cache it locally under `data/raw/`, which is ignored by Git.
- Treat quoted reviews as potentially personal or sensitive user content.
- Minimize quotes in reports and avoid usernames or provider identifiers.
- Disclose the historical date range in every result.
- Do not generalize Android app-review findings to current enterprise customers.

## Roadmap data

Roadmap records come from GitHub's public REST API. The project inspects milestones, issues, labels,
timestamps, and issue relationships available in the configured repository.

GitHub limitations:

- Issues are not a complete internal roadmap.
- State and edited text are current snapshots unless reconstructed from event history.
- The issues endpoint also returns pull requests; ingestion removes them.
- Missing public evidence is not evidence of deliberate neglect.
- Full closed-issue history may require authenticated pagination.

## Demo fixtures

Committed fixtures are synthetic and exist to make tests and the judge-facing UI reproducible without
network access. They must be visibly labeled `DEMO DATA` and must never be presented as research
findings.

## Provenance requirements

Every output records source URLs, retrieval time, record counts, filters, time scope, and hashes of
the canonical input files. A published claim must be reproducible from the retained cached inputs.

