# Firecode Research and Method Audit

**Audit date:** 2026-07-31  
**Document reviewed:** `PLAN.md`  
**Scope:** data provenance and availability, GitHub roadmap evidence, temporal validity, Gemini configuration and structured output, confidence/calibration, clustering and scoring methods, and citation quality.

## Executive verdict

Firecode has a promising evidence-traceable product concept, but the current plan is **not yet methodologically ready for a strong claim that it discovers current unmet needs ignored by a product roadmap**.

Three issues change the design, not just the wording:

1. **The reviews are historical.** The bundled reviews end on 2017-05-02. Comparing them directly with a 2026 live GitHub backlog cannot establish that a need remains unmet today. A missing 2026 issue might have been implemented, rejected, or made irrelevant years earlier.
2. **WordPress is a weak current milestone proxy.** At the audit snapshot, only 24 open WordPress issues were assigned to an open milestone, versus roughly 769 open issues after excluding pull requests. PPSSPP has much richer milestone coverage. GitHub issues and milestones are public planning signals, not a complete roadmap.
3. **The confidence proposal is not calibrated.** Ten to thirty labels cannot support the proposed isotonic calibration or a defensible probability claim. Agreement among several LLM samples measures output stability, not correctness.

The strongest defensible first release is one of these:

- **Historical benchmark mode:** align reviews, issues, milestones, pull requests, and releases to the same historical window, then test whether needs were acknowledged or shipped within a defined horizon such as 180 or 365 days.
- **Current opportunity mode:** collect current reviews/support evidence and compare it with a current public-planning snapshot, while explicitly calling that snapshot a proxy.

Do not mix historical reviews with a current roadmap and label the result “ignored.”

## Decision-level corrections

| Severity | Current plan assumption | Audit finding | Decision impact | Required change |
|---|---|---|---|---|
| Blocker | 2016–2017 reviews can be judged against the current roadmap | The evidence windows are nearly a decade apart | Current “unmet/ignored” conclusions would not be valid | Add explicit `historical_benchmark` and `current_opportunity` modes |
| Blocker | GitHub milestones represent the roadmap | Milestones cover only a small fraction of current WordPress issues; public GitHub may omit private planning | Absence from milestones is not evidence of organizational neglect | Rename to “public planning proxy” and use cautious coverage states |
| Blocker | 10–30 labels can support isotonic calibration | Official scikit-learn guidance warns isotonic tends to overfit well below roughly 1,000 calibration samples | A numeric “calibrated confidence” would be misleading | Call it an evidence score until a properly held-out calibration study exists |
| High | Use `gemini-3.5-flash` or whichever model is newest GA | Replacing a model at runtime changes the experimental instrument; Gemini 3.6 Flash also ignores custom sampling parameters | Reproducibility and self-consistency behavior would drift | Pin model ID, SDK version, API version, location, prompt version, and schema version |
| High | `vertexai=True`, `us-central1` is the current client setup | Current Google Gen AI documentation uses Enterprise/Vertex configuration with `location="global"` for these models; Gemini 3.6 Flash is global-only | The example may fail or choose an unsupported location | Update client initialization and add a startup capability check |
| High | `candidate_count` is unreliable, so only separate calls are valid | Gemini 3.5 Flash documents `candidateCount` from 1–8 | The claim is unsupported | Treat separate calls as an experimental independence/failure-isolation choice |
| High | Gemini has no `anyOf`/Union | Current controlled-generation documentation includes `anyOf`; `$ref`, `$defs`, and `oneOf` are not listed among supported output fields | The limitation is overstated, although schema complexity remains a real risk | Describe the exact supported subset and validate emitted JSON Schema |
| High | Closed GitHub issue means shipped | An issue can be duplicate, not planned, invalid, or completed without a release relationship | “Shipped” labels can be false | Inspect `state_reason`, linked PRs, timelines, and releases |
| Medium | The ODI formula can be populated from review frequency and sentiment | The original ODI method uses measured customer importance and satisfaction, not complaint frequency and model sentiment | The score is a heuristic, not ODI | Rename it `priority_proxy`, or run the necessary customer survey |
| Medium | Similarity 0.5–0.6 means “same topic” | Sentence-transformer documentation provides no universal semantic-match threshold | Roadmap matches may be arbitrarily classified | Tune thresholds on labeled need–issue pairs and report precision/recall |
| Medium | Dataset totals imply usable independent observations | WordPress has 241 exact duplicate review texts; PPSSPP has 1,495 | Volume and confidence can be inflated | Deduplicate or group duplicates before prevalence/scoring |

## 1. Dataset audit

### Confirmed facts

The Hugging Face dataset card/API and the upstream `sealuzh/user_quality` repository agree on:

- **288,065 reviews**
- **395 open-source Android applications**
- Hugging Face schema: `package_name`, `review`, `date`, `star`
- Upstream raw `reviews.csv` adds `id` and `version_id`

The Hugging Face snapshot inspected in this audit was revision:

`9eaa95f66364367e8752b0f34c00f67aafa95d15`

The upstream Git repository commit observed was:

`7f9c080770dc0fae890a16eb8d4c3ccdc888b29f`

Authoritative sources:

- [Hugging Face dataset API](https://huggingface.co/api/datasets/sealuzh/app_reviews)
- [Upstream user_quality repository](https://github.com/sealuzh/user_quality)
- [Upstream database schema](https://github.com/sealuzh/user_quality/wiki/Database-Schema)
- [Original dataset paper record and DOI](https://www.zora.uzh.ch/id/eprint/139426/)

### Candidate counts and time windows

Direct analysis of the dataset snapshot produced:

| Package | Rows | Exact unique review text | Exact duplicate rate | Earliest date | Latest date |
|---|---:|---:|---:|---|---|
| `org.wordpress.android` | 3,200 | 2,959 | 7.5% | 2016-02-16 | 2017-05-02 |
| `org.ppsspp.ppsspp` | 9,771 | 8,276 | 15.3% | 2016-10-14 | 2017-05-02 |
| `de.danoeh.antennapod` | 1,433 | — | — | within dataset window | within dataset window |
| `com.fsck.k9` | 1,560 | — | — | within dataset window | within dataset window |
| `com.ichi2.anki` | 890 | — | — | within dataset window | within dataset window |

The plan’s package row counts are confirmed. They are not all independent observations, and the data is not recent.

### Overlooked upstream sentence data

The source repository contains `sentences.csv` with:

`id,review,intention,topic`

The schema documentation says the sentence `id` refers to the parent review, and the dataset creators automatically categorized sentences by intention and topic. This is useful as an **auxiliary weak signal** for feature-request/problem-discovery agreement. It is not human ground truth and should not replace the project’s evaluation labels.

Recommended use:

- retain the original sentence-level label and its provenance;
- join it to a review through the upstream source ID;
- compare it with Firecode’s extracted needs as an external weak-agreement measure;
- never silently train and evaluate on the same automatically generated signal.

### Version-field warning

The upstream `versions.csv` maps all 3,200 WordPress reviews in this extract to one version row (`2.7.1`, dated 2014-04-12) and all 9,771 PPSSPP reviews to one version row (`1.1.1.0`, dated 2015-11-15), although the reviews themselves are dated in 2016–2017.

Therefore, do not assume `version_id` is a reliable client-version-at-review field without further validation. Review date should be the primary event timestamp.

### License and redistribution

The Hugging Face API reports no resolved license metadata, and the upstream data repository did not expose a clear dataset license in the inspected materials. This is a release risk.

Until the license is resolved:

- do not redistribute the raw corpus in a public repository or application bundle;
- download it from the original source at setup time;
- record the exact revision and retrieval date;
- publish derived aggregates and short evidence snippets only when legally appropriate;
- add a clear “dataset license unresolved” note to the data card.

## 2. GitHub reality check

### Snapshot as of 2026-07-31

GitHub values are live and can change after this audit. The counts below must be treated as a timestamped snapshot.

| Repository | Repository `open_issues_count` | Actual open issues excluding PRs | Open milestones | Open issues assigned to open milestones |
|---|---:|---:|---:|---:|
| WordPress Android | 789 | about 769 | 5 | 24 |
| PPSSPP | 1,358 | about 1,316 | 4 | 744 |

GitHub’s repository `open_issues_count` includes pull requests, so the plan’s values 789 and 1,358 are not pure issue counts. GitHub documents this behavior in its [Issues REST API documentation](https://docs.github.com/en/rest/issues/issues).

### WordPress Android

Observed open milestone titles:

- `Future`
- `27.0`
- `27.1`
- `27.2`
- `27.3`

The repository had **302 closed milestones**, not 251, at the audit snapshot. The plan’s “7 open + 251 closed” statement is stale.

Only 24 open issues were assigned to the five open milestones, roughly 3% of the actual open-issue backlog. That makes WordPress milestones a thin current-roadmap proxy. Milestone dates also require repository-specific interpretation: due dates, code-freeze descriptions, and open/closed state were not consistently aligned at the snapshot.

Sources:

- [WordPress Android repository](https://github.com/wordpress-mobile/WordPress-Android)
- [WordPress Android milestones](https://github.com/wordpress-mobile/WordPress-Android/milestones)

### PPSSPP

Observed open milestones and open issue counts:

| Milestone | Open issues | Closed issues |
|---|---:|---:|
| `Future` | 183 | 10 |
| `Future-Prio` | 348 | 52 |
| `v1.21` | 206 | 262 |
| `v1.22` | 7 | 0 |

The 744 open milestone assignments cover roughly 56.5% of actual open issues. PPSSPP therefore offers substantially stronger **public milestone coverage** than WordPress for a current-roadmap demonstration.

Sources:

- [PPSSPP repository](https://github.com/hrydgard/ppsspp)
- [PPSSPP milestones](https://github.com/hrydgard/ppsspp/milestones)

### What GitHub can and cannot establish

GitHub issues and milestones can establish whether a need has a matching public artifact and, sometimes, whether that artifact is scheduled or linked to implementation. They cannot establish the organization’s complete roadmap or intent.

Use these output states:

- `NO_PUBLIC_MATCH`
- `ACKNOWLEDGED_UNSCHEDULED`
- `SCHEDULED`
- `RESOLVED_NOT_VERIFIED_SHIPPED`
- `SHIPPED`
- `PARTIAL_COVERAGE`
- `UNKNOWN`

Avoid:

- `IGNORED` unless there is evidence that the organization saw and intentionally did not act on the need;
- `MISUNDERSTOOD` unless human evidence supports that inference;
- treating a null milestone as proof of low priority;
- treating a closed issue as shipped without a linked change/release.

For a closed issue, inspect at least:

- `state_reason`;
- issue timeline;
- linked pull requests;
- merged commit;
- release/tag containing the change, where feasible.

### API implementation requirements

The ingest should:

- pin `X-GitHub-Api-Version: 2026-03-10`;
- request all relevant issue states;
- exclude any item containing the `pull_request` key;
- paginate completely;
- store the raw response snapshot;
- record `retrieved_at`, API version, repository, query filters, ETag, and default branch;
- preserve `state_reason`, milestone number, labels, linked PRs, and timeline evidence.

GitHub documents unauthenticated limits of 60 requests/hour and typical authenticated primary limits of 5,000 requests/hour. Never print or persist a token.

Sources:

- [GitHub REST API versions](https://docs.github.com/en/rest/about-the-rest-api/api-versions?apiVersion=2026-03-10)
- [GitHub Issues API](https://docs.github.com/en/rest/issues/issues?apiVersion=latest)
- [GitHub Milestones API](https://docs.github.com/en/rest/issues/milestones)
- [GitHub REST rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)

## 3. Required temporal redesign

The dataset ends on 2017-05-02. A 2026 GitHub snapshot answers a different question from the one implied in the plan.

### Mode A: historical benchmark

Question:

> Given user reviews observed at time T, did a matching need appear in public planning or ship within the next H days?

Recommended design:

- define a review observation window;
- build a time-bounded GitHub issue/milestone snapshot using issue creation and timeline events;
- use horizons such as 180 and 365 days;
- use releases/tags to verify shipped outcomes;
- prohibit evidence created after the evaluation cutoff from entering retrieval;
- measure prospective precision, recall, ranking quality, and time-to-acknowledgment.

This is the strongest use of the supplied 2016–2017 data.

### Mode B: current opportunity

Question:

> Which needs in current user evidence lack a matching artifact in today’s public planning proxy?

Recommended design:

- collect current reviews, support tickets, community posts, or survey responses under a documented license and consent policy;
- timestamp all evidence and all GitHub snapshots;
- call the outcome a public-planning gap, not proof of organizational neglect;
- add manual validation before external claims.

### Primary-app decision

Do not permanently lock WordPress as primary until it passes:

- time-window alignment;
- public-artifact coverage;
- evidence volume and duplication checks;
- license/reuse review;
- availability of release/timeline evidence.

If the goal is a current milestone-coverage demo, PPSSPP currently has the stronger public proxy. If the goal is a historical release-response benchmark, WordPress may still be a good case after reconstructing the relevant historical state.

## 4. Gemini and Google Gen AI audit

### Current model reality

Official Google materials available at the audit date list:

- `gemini-3.5-flash` — GA
- `gemini-3.5-flash-lite` — GA
- `gemini-3.6-flash` — GA

Sources:

- [Gemini API latest models](https://ai.google.dev/gemini-api/docs/latest-model)
- [Gemini API model catalog](https://ai.google.dev/gemini-api/docs/models)
- [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog)
- [Gemini deprecations](https://ai.google.dev/gemini-api/docs/deprecations)

### Recommended experimental lock

For the present methodology, use:

- model: `gemini-3.5-flash`
- location: `global`
- stable API: `v1`
- explicit, pinned `google-genai` version
- prompt, schema, and rubric versions in every run record

Reason: Gemini 3.5 Flash documents a 0–2 temperature range and `candidateCount` from 1–8. Gemini 3.6 Flash is GA but its current model documentation says custom temperature/top-P/top-K values are ignored and that it is available only through the global location. Because the plan relies on temperature-controlled diverse samples, silently moving to “newest GA” would change the method.

Relevant official pages:

- [Gemini 3.5 Flash model details](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash?hl=en)
- [Gemini 3.6 Flash model details](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash)
- [Google model release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)

The current SDK documentation uses Enterprise/Vertex configuration with `enterprise=True` and `location="global"`. The plan’s `vertexai=True, location="us-central1"` example should be replaced and verified against the pinned SDK version. Google’s SDK repository also warns of an upcoming major-version breaking change, so use an explicit upper bound until the project is tested against the next major release.

Add a startup smoke test that records:

- resolved model name and version where exposed;
- location;
- API version;
- whether structured output succeeds;
- whether requested sampling parameters are accepted and effective;
- whether multi-candidate generation is supported;
- schema hash.

### Structured output: corrected limitation

Google’s controlled-generation documentation lists support for fields including:

- `anyOf`
- string `enum`
- `format`
- `items`
- numeric and array bounds
- `nullable`
- `properties`
- `description`
- `propertyOrdering`
- `required`

It warns that unsupported fields may be ignored and that complex schemas—especially long enums, many optional properties, or deeply nested arrays—can fail with a 400 response.

Source: [Controlled generation and structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output)

Corrections:

- Replace “Gemini has no `anyOf`/Union except Optional” with the exact supported subset.
- Continue avoiding `$ref`, `$defs`, and `oneOf` unless an integration test proves the generated schema is accepted; they are not in the documented supported-output list.
- Inspect the JSON Schema produced by Pydantic rather than assuming a Python type maps safely.
- Do not create a global enum containing thousands of source IDs. Pass only the bounded candidate IDs for the current cluster, and validate membership client-side.
- Treat schema validity as syntax/shape enforcement, not semantic truth.
- Require evidence quotes to resolve to stored source spans after normalization.

`candidateCount` is documented for Gemini 3.5 Flash. Separate calls are still reasonable for retry isolation or intentionally independent requests, but should not be justified by an unsupported “unreliable candidate count” claim.

### Quota correction

The plan mixes Gemini Developer API tiers with managed Vertex/Enterprise quota language.

- Gemini Developer API uses documented per-tier rate limits.
- Managed Gemini on Vertex/Enterprise commonly uses Dynamic Shared Quota rather than one universal fixed RPM allowance.

Remove “Vertex Tier 1” and “free tier ~5–15 RPM” from general setup instructions. Instead, identify the actual serving surface, read its quota response headers/errors, cache results, use bounded exponential retry for 429 responses, and expose a cost/request budget in configuration.

Sources:

- [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)
- [Vertex AI generative AI quotas](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/resources/throughput-quota)

## 5. Confidence, calibration, and evaluation

### The proposed calibration threshold is incorrect

The plan’s recommendation to use isotonic calibration with about 30 labels is not supported. Scikit-learn’s calibration guide says isotonic calibration is not recommended when the number of calibration samples is much smaller than 1,000 because it tends to overfit.

Sources:

- [Scikit-learn probability calibration guide](https://scikit-learn.org/stable/modules/calibration.html)
- [CalibratedClassifierCV documentation](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV)
- [Guo et al., On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html)

With 10–30 examples:

- call the output `evidence_score`, not calibrated probability or confidence;
- do not claim a reliability diagram establishes calibration;
- do not tune feature weights, decision thresholds, and the calibrator on the same examples;
- report the labels as a pilot error analysis.

For a probability claim:

- define the calibrated event precisely;
- obtain hundreds of representative labels across apps and time slices;
- separate model/prompt development, calibration fitting, and final testing;
- prefer a simple sigmoid/Platt mapping at modest sample sizes;
- use isotonic only after sufficient calibration data and comparative validation;
- report held-out Brier score, log loss, calibration curve, and bootstrap confidence intervals.

### Separate the events being judged

At least three labels are currently conflated:

1. **Need validity:** does the review evidence support this latent need?
2. **Public-artifact match:** does the issue/milestone/release evidence cover it?
3. **Final gap verdict:** is it a defensible unmet public-planning opportunity under the selected time mode?

Label them separately. Use two annotators, written rubrics, adjudication, and inter-rater agreement for the final evaluation set.

### Self-consistency is stability, not correctness

The foundational self-consistency paper samples diverse reasoning paths and aggregates answers; its main experiments commonly use many more than 3–5 outputs. It does not establish that a 3–5 sample agreement fraction is a calibrated probability.

Source: [Wang et al., Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171)

The paper “Two Samples Are Enough…” was listed as a withdrawn ICLR 2026 submission and should not be treated as settled support:

- [OpenReview submission record](https://openreview.net/submissions?page=121&venue=ICLR.cc%2F2026%2FConference)
- [Submission PDF](https://openreview.net/pdf?id=66D3rZrNjV)

The cited multi-agent calibration work is about deliberation, not evidence that independent self-consistency samples are automatically calibrated:

- [Confidence Calibration and Rationalization for LLMs via Multi-Agent Deliberation](https://arxiv.org/abs/2404.09127)

Recommended treatment:

- describe `N=3–5` as a cost-constrained stability heuristic;
- semantically cluster equivalent outputs before computing agreement;
- ablate `N=3`, `N=5`, and `N=10` on a labeled evaluation set;
- report whether agreement predicts correctness;
- never use agreement alone as probability.

### Rebuild the score decomposition

The current plan mixes epistemic evidence quality with business priority.

Use two separate scores:

**Evidence quality**

- exact source-span validity;
- number of independent, deduplicated supporting observations;
- contradiction ratio;
- extraction stability;
- roadmap-match quality;
- human or validated model agreement.

**Opportunity/priority**

- prevalence;
- severity;
- affected workflow;
- user/customer importance;
- dissatisfaction or friction;
- strategic fit;
- effort/feasibility, if included.

Specific formula fixes:

- Replace `1 - contradictions / support`, which can be negative or divide by zero, with a bounded quantity such as  
  `support / (support + contradiction + epsilon)`, preferably with explicit Bayesian smoothing.
- Do not count duplicate reviews as independent support.
- Do not use review recency as a current-relevance feature when all reviews are historical.
- Do not call sentiment intensity an evidence-confidence feature.
- Do not call a review-only corpus “source diverse.”
- Do not tune many equal-weight components on 10–30 labels.
- Perform sensitivity analysis showing how rankings change under plausible weight and threshold choices.

## 6. Methods and citation audit

### ODI

The importance-plus-unsatisfied-opportunity formula is associated with Outcome-Driven Innovation, but original ODI practice obtains importance and satisfaction from customer research/surveys. Review frequency is not automatically importance, and LLM sentiment is not automatically satisfaction.

Primary sources:

- [Strategyn: Outcome-Driven Innovation](https://strategyn.com/outcome-driven-innovation/)
- [Strategyn: quantifying unmet needs](https://strategyn.com/quantify-your-customers-unmet-needs/)
- [Harvard Business Review: Turn Customer Input into Innovation](https://hbr.org/2002/01/turn-customer-input-into-innovation)

Either:

- rename the formula `priority_proxy` and document each proxy feature, or
- run a suitable importance/satisfaction survey and retain the ODI name.

### Kano

An LLM-assigned Kano category should be described as a hypothesis or analytic tag, not a validated Kano classification. Traditional Kano classification depends on functional/dysfunctional customer responses. Use it for exploration unless a survey or labeled validation supports it.

### BERTopic

The BERTopic source supports the embedding, dimensionality-reduction, density-clustering, and topic-representation pipeline. It does not establish that 3,200 documents guarantee reliable clustering.

Source: [BERTopic algorithm documentation](https://maartengr.github.io/BERTopic/algorithm/algorithm.html)

Required evaluation:

- repeat across seeds and embedding/model versions;
- report outlier rate;
- compare cluster membership using ARI/Jaccard-style stability measures;
- manually assess topic coherence and need separation;
- test sensitivity to duplicate removal and minimum cluster size.

### ABSA

The cited ABSA paper supports the feasibility of prompting GPT-family models on benchmark ABSA tasks. It does not establish accuracy for Gemini on this corpus, nor does it justify using predicted sentiment intensity as confidence.

Source: [Large Language Models for Aspect-Based Sentiment Analysis](https://arxiv.org/abs/2310.18025)

Validate the exact model, prompt, labels, and domain on a held-out Firecode set.

### Sentence-transformer threshold

Official Sentence Transformers documentation describes similarity computation but provides no universal rule that cosine 0.5–0.6 means “same topic.”

Source: [Sentence Transformers semantic textual similarity](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)

Build labeled positive, partial, and negative need–issue pairs. Choose retrieval and verdict thresholds from held-out precision/recall or ranking metrics.

### Citation-hallucination statistic

The cited arXiv paper `2510.17853` is CiteGuard. Its abstract reports citation-attribution results, but it does not support the plan’s broad claim that citation hallucination is “11–57% in the wild.”

Source: [CiteGuard](https://arxiv.org/abs/2510.17853)

Remove that numeric range. CiteGuard can still support the general need for citation-attribution validation if its scope is stated accurately.

### Source-quality cleanup

Replace secondary sources such as Wikipedia, vendor blogs, Modal posts, and KDnuggets where the plan makes technical or methodological claims that have primary sources. Retain secondary material only for non-critical explanation and label it as such.

Any claims about a specific competition, judging panel, or audience should be framed as project context supplied by the team unless an authoritative public brief is linked.

## 7. Required provenance and evidence schema

Do not generate sequential evidence IDs whose meaning changes with pagination or ingest order.

Recommended stable identifiers:

- review: upstream review UUID/ID, or a deterministic hash if the source does not provide one;
- GitHub issue: `github:<owner>/<repo>#<issue_number>`;
- milestone: `github:<owner>/<repo>:milestone:<number>`;
- release: `github:<owner>/<repo>:release:<id-or-tag>`.

Each normalized evidence record should retain:

- `source_id`
- `source_type`
- `source_url`
- `source_created_at`
- `retrieved_at`
- `source_revision`
- `raw_snapshot_path` or immutable object key
- `normalized_text`
- `normalized_text_sha256`
- `quote_start`
- `quote_end`
- `ingest_pipeline_version`
- `license_status`

Evidence verification should use:

1. exact match against normalized text and stored character offsets;
2. deterministic normalization reconciliation;
3. fuzzy matching only as an explicitly flagged recovery path.

A fuzzy or semantic match is not enough to certify that a quote exists.

## 8. Concrete README changes

Add a visible **What Firecode can claim** section:

> Firecode links user evidence to a timestamped snapshot of public planning artifacts. It can identify needs with no matching public artifact under a declared time window. It does not observe private roadmaps and does not infer that a team ignored or misunderstood users without additional evidence.

Add a **Data limitations** section:

- bundled reference reviews span 2014–2017 and end on 2017-05-02;
- exact duplicates exist and are grouped before prevalence calculation;
- upstream dataset license is unresolved;
- current-opportunity claims require current evidence;
- GitHub counts are timestamped and dynamic.

Add a **Reproducibility** section listing:

- dataset revision;
- GitHub retrieval timestamp and API version;
- model ID and serving surface;
- SDK and dependency lock;
- prompt/schema/rubric versions;
- random seeds;
- raw-response cache policy.

Add an **Evaluation language** section:

- `evidence_score` is not a calibrated probability;
- `NO_PUBLIC_MATCH` means no matching artifact in the captured public sources, not no internal plan;
- closed issues are not marked shipped without implementation/release evidence;
- LLM-generated Kano/ABSA/JTBD tags are hypotheses until validated.

Remove or correct:

- “7 open + 251 closed” WordPress milestones;
- pure-issue interpretation of `open_issues_count`;
- “Vertex Tier 1/free 5–15 RPM”;
- “Gemini has no anyOf/Union”;
- “candidate_count is unreliable”;
- isotonic calibration at 30 labels;
- universal 0.5–0.6 semantic threshold;
- unsupported 11–57% citation-hallucination statistic;
- “ODI opportunity score” unless actual importance/satisfaction research is added.

## 9. Recommended configuration contract

The exact format can change, but these choices should be explicit and immutable per run:

```yaml
run:
  mode: historical_benchmark  # or current_opportunity
  cutoff_at: "2017-05-02T23:59:59Z"
  outcome_horizons_days: [180, 365]

data:
  dataset: sealuzh/app_reviews
  revision: 9eaa95f66364367e8752b0f34c00f67aafa95d15
  deduplicate_exact_text: true
  license_status: unresolved

github:
  api_version: "2026-03-10"
  exclude_pull_requests: true
  store_raw_snapshots: true
  include_timeline: true
  verify_release_for_shipped: true

model:
  provider_surface: google_enterprise_vertex
  name: gemini-3.5-flash
  location: global
  api_version: v1
  temperature: 0.7
  samples: 5

claims:
  call_score_calibrated_probability: false
  absence_label: NO_PUBLIC_MATCH
  public_planning_proxy: true
```

Never commit project IDs, credentials, tokens, or service-account files.

## 10. Go/no-go checklist for a “fully ready” research release

### Must pass before the main claim

- [ ] Historical or current mode is selected and consistently enforced.
- [ ] Review and roadmap evidence windows are aligned.
- [ ] Dataset license/reuse decision is documented.
- [ ] Exact duplicates are grouped before prevalence/scoring.
- [ ] GitHub pulls are timestamped, paginated, PR-filtered, version-pinned, and cached.
- [ ] “Shipped” requires implementation/release evidence.
- [ ] Model, SDK, API, location, prompt, and schema are pinned.
- [ ] Structured-output schema passes a real startup smoke test.
- [ ] Need extraction and roadmap matching are evaluated separately on held-out labels.
- [ ] Semantic thresholds are tuned on labeled need–issue pairs.
- [ ] Scores are called probabilities only after independent calibration evaluation.
- [ ] Every displayed quote resolves to an immutable source record and exact span.
- [ ] Limitations distinguish public evidence from organizational intent.

### Strongly recommended

- [ ] Two annotators and adjudication for the final benchmark.
- [ ] Cluster stability and duplicate-sensitivity analysis.
- [ ] Self-consistency ablation at 3, 5, and 10 samples.
- [ ] Ranking sensitivity analysis over scoring weights.
- [ ] Data card, model card, evaluation protocol, and cost report.
- [ ] A PPSSPP-versus-WordPress pilot before locking the showcase repository.

## Bottom line

Keep the traceable evidence architecture, structured-output validation, cached API snapshots, and multi-stage extraction/matching pipeline. Change the central claim and evaluation design before implementation hardens around them.

The most credible near-term version is a **historically aligned, evidence-traceable benchmark** with cautious public-planning labels and an uncalibrated evidence score. A current “ignored needs” product requires current user evidence and stronger proof than absence from a GitHub milestone.
