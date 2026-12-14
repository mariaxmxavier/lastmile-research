# LastMile dataset files — design for review

## Intent and scope

Prepare a minimal set of data files to exercise the courier loyalty and collaborative intelligence MVP. This is a functional dataset, not evidence of business impact. Do not implement application services or connect dataset frameworks in this phase.

## Approaches

1. **Reference-first, selected:** inventory every relevant source and create data files from existing evidence and controlled synthetic facts; record availability, granularity, provenance and use restrictions. Include sources with unresolved rights as references and metadata, keeping their restrictions visible.
2. **Broad ingestion:** create adapters and import each source. This adds infrastructure and risks copying or exposing restricted records without improving the initial functional dataset.

## Data contracts

The proposed file flow is:

```text
 Existing research and source catalogs
                 |
                 v
 +-------------------------------+
 | Market evidence: source, scope|
 | provenance, rights, limits    |
 +-------------------------------+
                 |
                 v
 +-------------------------------+       +------------------------+
 | Experimental structured facts |------>| Courier activity       |
 | seeds and parameters recorded |       | 20 couriers, 200 trips |
 +-------------------------------+       +------------------------+
                 |                       +------------------------+
                 +---------------------->| Destination knowledge  |
                 |                       | 30 destinations        |
                 v                       +------------------------+
          Local Llama wording
                 |
                 v
 +-------------------------------+
 | Courier reports: 100 PT-BR    |
 | facts and text kept separate  |
 +-------------------------------+

 Independently authored golden cases --> human review by user
              v
       AI evaluation: 20 cases, with review status
```

The five boxes named Market evidence, Courier activity, Destination knowledge, Courier reports, and AI evaluation are the five logical dataset groups. The diagram describes data preparation; it does not add a framework or running service.

Preserve exactly seven core variables: `platform`, `delivery_payment`, `time_slot`, `working_time`, `courier_report`, `reward_tier`, and `reward_per_delivery`. Delivery counts derive from delivery records; contribution margin and incremental orders remain business outcomes. Identifiers, timestamps, destinations, sources and verification states are supporting fields.

Organize files into five logical groups: market evidence; courier activity (20 couriers and 200 deliveries); destination knowledge (30 destinations); courier reports (100 PT-BR reports); and AI evaluation (20 golden cases). These sizes are functional targets. Proposed golden allocation: 10 extraction, 5 destination retrieval and 5 adversarial or safety cases; split development and held-out cases by destination, episode and seed.

Start the source inventory with the user's named sources and the catalogs in `docs/product/datasets.md`, `docs/last30days/briefs/Q11-real-world-delivery-data/datasets.csv`, `Q11.1-data-gaps/datasets.csv`, and the Q11.2 minimal and final discovery `datasets.csv` files. Include the relevant Q03–Q08 and waiting-time research references with their original limitations.

Only S01 and S05 are represented, with equivalent starting conditions. S01 has conventional iFood operations without LastMile features. S05 includes experimental rewards, the three tiers, cross-platform comparisons, destination reports and assisted extraction. Do not infer retention, incremental orders, competitor earnings, incident prevalence or financial gains. Reward values and eligibility rules are clearly marked experimental and are not payment authorization.

Use the same synthetic initial courier, delivery and destination facts as a paired input for both scenario configurations; scenario-specific features do not alter that initial population. This is a functional comparison, not a pilot allocation or a causal estimate.

```text
                     Same initial synthetic facts
                              |
                    +---------+---------+
                    |                   |
                    v                   v
             S01 conventional     S05 LastMile package
             iFood operations     rewards + comparison + reports
             no LastMile tools    + assisted extraction
```

## File interfaces and locality

The file contracts are the interface for anyone consuming or checking the dataset: each group documents its fields, identifiers, provenance, nullability and version. Related records link by explicit identifiers, and reports link to their source facts without treating generated text as verified evidence. Scenario configurations refer to the same starting facts and specify which features apply.

Validation expectations live with the file contracts so that a consumer can check schema, references and business constraints without knowing how the files were prepared. Failures identify the affected record and reason. The design does not introduce code modules, adapters or hypothetical seams merely to wrap files; any future executable module should expose a small interface that contains these checks rather than spreading them across callers.

## Evidence and safety

Catalog all identified sources, including those with uncertain access or rights. Preserve original source, date, granularity, license status, use restrictions and uncertainty. Distinguish real aggregates, individual reports, independently verified facts and synthetic records; do not assign market aggregates to individual platforms. Do not redistribute source material where rights prohibit it or remain unclear; retain a source reference and derived metadata instead. Remove personal information, private addresses, credentials and access codes before storing reports. Mark stale, conflicting and unverified information; never infer access permissions.

## Generation and review

Create structured facts first using reproducible seeds and explicit experimental parameters. Use local Ollama `llama3.2:3b` for PT-BR report wording and extraction; record model identity, prompts and seed. Keep facts separate from text and review preservation of facts. Llama does not decide numeric facts, reward eligibility, validation or authorization.

The user independently reviews expected outcomes for the 20 golden cases. Track reviewer, review status, expected behavior, method and failure reason; do not label cases approved before review. Ground-truth cases remain separate from generated reports and their development examples. Meta `muse-ember-1.1` is not part of this workflow.

Until the user's review, deliver cases as explicitly provisional; evaluation cannot be claimed as independently reviewed or successful until review and evaluation are actually performed.

## Validation and limitations

Specify machine-readable schemas and deterministic checks for types, uniqueness, references, timestamps, evidence status, safety and experimental reward rules. Record actual checks and failures; do not claim DeepEval or other framework evaluation without implementing and executing it. The user's data-files-only instruction supersedes framework integration in this phase. Original research leaves real Brazilian incident prevalence and several access/wait distributions unknown. Llama's simple JSON smoke test succeeded, but its full task accuracy and throughput remain unmeasured.
