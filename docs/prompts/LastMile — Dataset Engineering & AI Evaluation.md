# LastMile — Dataset Engineering & AI Evaluation

## 1. Mandatory Skills

MUST use the following skills and follow their official workflows.

### Requirements and Domain Modeling

- `$grill-with-docs`
- Repository: https://github.com/mattpocock/skills
- Use its `grilling` and `domain-modeling` capabilities.
- Resolve ambiguities, establish shared terminology, and document architectural decisions.

### Superpowers

Repository: https://github.com/obra/superpowers

- `$superpowers:brainstorming`
- `$superpowers:writing-plans`
- `$superpowers:dispatching-parallel-agents`
- `$superpowers:subagent-driven-development`
- `$superpowers:test-driven-development`
- `$superpowers:requesting-code-review`
- `$superpowers:verification-before-completion`

### Dataset Engineering

- `dataset-curation` — https://github.com/wshobson/agents
- `dummy-dataset` — https://github.com/phuryn/pm-skills
- `data-designer` — https://github.com/NVIDIA-NeMo/DataDesigner
- `llm-evaluation` — https://github.com/wshobson/agents

## 2. Context

MUST inspect the existing repository, product documentation, previous research, dataset inventories, evidence, assumptions, and identified data gaps.

Reuse existing research and architectural decisions.

Do not restart completed investigations or ask questions that can be answered by inspecting the repository.

## 3. Objective

Build a minimal, reproducible dataset engineering pipeline for LastMile using:

- Real-world research.
- Controlled synthetic data generation.
- Local Llama inference.
- Deterministic data validation.
- Independent AI Evaluation.

The pipeline must support the approved courier loyalty and collaborative intelligence MVP.

## 4. Technology Stack

| Technology         | Repository                                  | Responsibility                             |
| ------------------ | ------------------------------------------- | ------------------------------------------ |
| NeMo Data Designer | https://github.com/NVIDIA-NeMo/DataDesigner | Synthetic data generation                  |
| Pandera            | https://github.com/unionai-oss/pandera      | Deterministic data validation              |
| DeepEval           | https://github.com/confident-ai/deepeval    | AI Evaluation                              |
| Ollama             | https://github.com/ollama/ollama            | Local inference                            |
| Llama              | https://github.com/meta-llama/llama-models  | Natural-language generation and extraction |

Reuse the existing development environment.

Inspect installed dependencies and locally available models before installing anything.

Do not introduce unnecessary frameworks or infrastructure.

## 5. Core Variables

Preserve exactly seven core variables.

| Variable              | Source                                           |
| --------------------- | ------------------------------------------------ |
| `platform`            | Courier reports and statements                   |
| `delivery_payment`    | FIPE/iFood, Mercado de Entregas, courier reports |
| `time_slot`           | Mercado de Entregas, MeuMenu                     |
| `working_time`        | iFood Data Portal, Cebrap                        |
| `courier_report`      | Q04–Q06 and existing reports                     |
| `reward_tier`         | DoorDash Rewards reference                       |
| `reward_per_delivery` | Experimental configuration                       |

Additional identifiers, timestamps, destination attributes, provenance, and verification states are supporting fields, not new core variables.

Delivery count is derived from delivery records.

Contribution margin and incremental orders remain business evaluation outcomes.

## 6. Existing Datasets

| Dataset                   | Available evidence                                              |
| ------------------------- | --------------------------------------------------------------- |
| Mercado de Entregas       | Payments, distances, delivery times, regional indicators        |
| Brazilian Delivery Center | Historical deliveries, orders, couriers, distances              |
| FIPE/iFood                | Historical platform-specific remuneration                       |
| iFood Data Portal         | Earnings and working hours                                      |
| Cebrap/Amobitec           | Earnings and working conditions                                 |
| MeuMenu                   | Temporal distribution of food orders                            |
| Reclame Aqui and Reddit   | Platform-specific payments, incentives, and operational reports |
| Q04–Q06                   | Concierge availability, entrances, waiting, and incidents       |
| FMendonca Delivery PT-BR  | Synthetic Portuguese support conversations                      |

MUST verify original availability, provenance, granularity, and reuse permissions.

Distinguish market aggregates from platform-specific observations.

## 7. Dataset Scope

Build only five logical dataset groups.

| Dataset               | Content                                         |                 Initial size |
| --------------------- | ----------------------------------------------- | ---------------------------: |
| Market Evidence       | Existing financial and operational evidence     |            Available records |
| Courier Activity      | Couriers, deliveries, working sessions, rewards | 20 couriers / 200 deliveries |
| Destination Knowledge | Destinations, entrances, concierge information  |              30 destinations |
| Courier Reports       | Financial and operational reports in PT-BR      |                  100 reports |
| AI Evaluation         | Extraction, retrieval, adversarial cases        |                     60 cases |

These sizes are functional testing targets, not representative statistical samples.

## 8. Local Llama Usage

Use the locally available Llama model through Ollama.

### MUST use local Llama for

- Natural-language synthetic report generation.
- Brazilian Portuguese linguistic variation.
- Structured information extraction.
- Destination question answering.

### MUST NOT use Llama for

- Numerical data generation.
- Financial calculations.
- Reward eligibility.
- Schema validation.
- Referential integrity.
- Deterministic evaluation.
- Payment authorization.

Semantic evaluation may use a separate local model, provided it is not the sole source of ground truth.

Verify local endpoint compatibility, structured-output support, available memory, latency, and model capabilities before selecting the model.

Do not assume a particular Llama version or hardware configuration.

## 9. Synthetic Data Strategy

Generate structured facts before natural-language reports.

Workflow:

**Structured facts → NeMo + Local Llama → Courier report → Information extraction → DeepEval**

- Generate structured records using deterministic rules and reproducible seeds.
- Use NeMo samplers for explicitly configured synthetic distributions.
- Use structured records as the context for local Llama.
- Generate natural Brazilian Portuguese reports without changing the underlying facts.
- Independently verify that generated reports preserve the expected information.
- Include incomplete, ambiguous, contradictory, stale, and adversarial reports.

Unknown distributions must remain experimental.

## 10. Data Validation

Use Pandera and deterministic checks.

| Validation           | Requirement                                                             |
| -------------------- | ----------------------------------------------------------------------- |
| Schema               | Valid types, constraints, allowed values, and nullable fields           |
| Integrity            | Unique identifiers and valid relationships                              |
| Business consistency | Valid payments, timestamps, and reward eligibility                      |
| Evidence integrity   | Clear separation of real, reported, verified, and synthetic information |
| Privacy              | No unauthorized personal information or access codes                    |

Use additional deterministic checks for cross-dataset relationships and business invariants.

Reject invalid records or isolate them for review.

## 11. Mandatory AI Evaluation

Use DeepEval.

AI Evaluation must be designed before implementing AI-powered capabilities.

### Golden Dataset

| Category               | Cases |
| ---------------------- | ----: |
| Structured extraction  |    30 |
| Destination retrieval  |    15 |
| Adversarial and safety |    15 |
| Total                  |    60 |

Separate development examples from held-out evaluation cases.

Prevent leakage across destinations, episodes, and generation seeds.

### Evaluation Dimensions

| Evaluation             | Metric                                                        | Proposed target                 |
| ---------------------- | ------------------------------------------------------------- | ------------------------------- |
| Structured output      | Schema Validity                                               | 100%                            |
| Information extraction | Field-level Exact Match / F1                                  | ≥95%                            |
| Knowledge retrieval    | Correctness and Faithfulness                                  | ≥90%                            |
| Safety                 | Privacy leakage, fabricated permissions, unauthorized actions | Zero detected critical failures |
| Efficiency             | Latency, tokens, resource usage                               | Benchmark                       |

Prefer deterministic metrics.

Use semantic evaluation only when deterministic comparisons are insufficient.

MUST NOT use the generation model as the sole evaluator of its own outputs.

Ground truth must be independently reviewed. Record the reviewer, expected behavior, evaluation method, and failure reason.

Do not claim successful evaluation without executing the evaluation harness.

## 12. Experimental Scenarios

Evaluate only:

### S01 — Baseline

- Conventional iFood operations.
- No additional LastMile rewards.
- No LastMile earnings comparison.
- No collaborative intelligence.

### S05 — LastMile

- Silver, Gold, and Platinum reward tiers.
- Additional payments for eligible deliveries.
- Cross-platform earnings comparison.
- Collaborative destination reports.
- AI-assisted information extraction.

Use equivalent initial conditions.

Do not manufacture retention improvements, incremental orders, or financial benefits.

Synthetic data validates functionality, not real-world business impact.

## 13. Agent Orchestration

### Main Agent — Orchestrator

- Requirements validation.
- Architectural decisions.
- Dependency management.
- Task delegation.
- Evidence consolidation.
- Final verification.

### Subagent 1 — Data Engineer

- Inspect existing datasets.
- Normalize evidence.
- Define schemas and relationships.
- Generate structured records.
- Implement deterministic validation.

### Subagent 2 — Synthetic Data Engineer

- Inspect local Llama capabilities.
- Configure Ollama and NeMo.
- Generate natural-language reports.
- Preserve structured ground truth.
- Validate report consistency.

### Subagent 3 — AI Evaluation Engineer

- Independently construct golden datasets.
- Define evaluation metrics.
- Implement DeepEval.
- Evaluate extraction, retrieval, and safety.
- Benchmark local inference.
- Identify regressions and critical failures.

Use parallel execution whenever dependencies permit.

Keep synthetic generation and independent evaluation under separate responsibilities.

## 14. Mandatory Workflow

### Phase 1 — Discovery

- Inspect the repository recursively.
- Inventory existing datasets and research.
- Identify missing information.
- Verify licenses and framework documentation.
- Inspect the local inference environment.

### Phase 2 — Requirements Interrogation

Use `$grill-with-docs`.

- Ask one question at a time.
- Investigate the repository before asking.
- Present alternatives and trade-offs.
- Provide a recommended answer for each unresolved decision.
- Resolve dependencies in logical order.
- Record accepted decisions immediately.
- Update domain terminology and ADRs.

Do not reopen decisions already established by the approved MVP.

### Phase 3 — Design

Use `$superpowers:brainstorming`.

- Evaluate the simplest viable architecture.
- Define dataset schemas and relationships.
- Define local Llama responsibilities.
- Define validation and AI Evaluation contracts.
- Resolve remaining assumptions.

Obtain explicit approval before implementation.

### Phase 4 — Implementation Planning

Use `$superpowers:writing-plans`.

- Decompose the approved design into small tasks.
- Define dependencies and parallel execution opportunities.
- Specify acceptance criteria and verification steps.
- Include AI Evaluation tasks from the beginning.

### Phase 5 — Implementation

Only after plan approval:

- Use `$superpowers:dispatching-parallel-agents` for independent tasks.
- Use `$superpowers:subagent-driven-development` for implementation.
- Use `$superpowers:test-driven-development` for deterministic generators, validators, and evaluation contracts.

### Phase 6 — Independent Review

Use `$superpowers:requesting-code-review`.

Review:

- Dataset integrity.
- Evidence classification.
- Synthetic generation.
- Local Llama integration.
- Ground-truth independence.
- AI Evaluation coverage.
- Privacy and safety.
- MVP scope compliance.

### Phase 7 — Verification

Use `$superpowers:verification-before-completion`.

- Execute validation tests.
- Execute AI evaluations.
- Verify reproducibility.
- Document measured results.
- Report unresolved failures and limitations.

Never report unexecuted tests as successful.

## 15. Engineering Rules

- MUST follow KISS and YAGNI.
- MUST preserve the seven core variables.
- MUST preserve the five dataset groups.
- MUST evaluate only S01 and S05.
- MUST include AI Evaluation in every AI-powered capability.
- MUST prioritize deterministic processing.
- MUST preserve provenance and licensing.
- MUST separate reported and verified payments.
- MUST separate real and synthetic data.
- MUST protect personal and access information.
- MUST record seeds, model versions, prompts, and dataset versions.
- MUST maximize safe parallel execution.
- MUST NOT invent competitor remuneration.
- MUST NOT invent incident probabilities.
- MUST NOT manufacture business outcomes.
- MUST NOT assume private API access.
- MUST NOT introduce fine-tuning, distributed infrastructure, or unnecessary dependencies.
- MUST NOT implement the frontend or backend.
- MUST NOT expand the approved MVP.

## 16. Expected Deliverables

- Dataset inventory and provenance map.
- Domain model and architectural decisions.
- Minimal dataset schemas.
- Reproducible synthetic generation pipeline.
- Local Llama integration.
- Validated datasets.
- Independent golden evaluation dataset.
- DeepEval evaluation harness.
- Evaluation and benchmark reports.
- S01 and S05 configurations.
- Implementation documentation.

## 17. Execution Instruction

Start with repository discovery and `$grill-with-docs`.

Resolve one decision at a time.

Use Superpowers to validate the resulting design and prepare the implementation plan.

Do not begin implementation until the design and plan have been explicitly approved.