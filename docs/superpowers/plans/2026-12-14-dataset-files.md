# LastMile Dataset Files Implementation Plan

> **AMENDMENT (recorded 2026-12-14; the original text below is unchanged).** Task 3 and the Global Constraints that name `llama3.2:3b` or Qwen3 8B for report wording do not describe the delivered dataset. The 100 delivered reports in `dataset/courier-reports/reports.jsonl` were generated and independently reviewed by parallel category agents using model `gpt-6-luna` (generation and review), prompt `courier-pt-v4`, with 20 reports per category, 100 distinct wordings, 100 reviewed reports and 10 negative controls rejected. Sources: `dataset/courier-reports/README.md` and `dataset/manifest.json` (`report_generation`). The Llama/Qwen steps below are the superseded plan, kept as history; the Task 3 checkboxes are not ticked here.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a traceable, functional dataset for the LastMile S01 and S05 scenarios and a human-reviewable golden set.

**Architecture:** Five logical groups share stable identifiers and documented file contracts. Evidence references and synthetic facts are separate; scenario configurations reuse the same initial facts. Preparation may use temporary scripts, but the deliverable is data files and documentation, without framework integration.

**Tech Stack:** CSV, JSON, Markdown, local Ollama, deterministic inspection using the existing Python environment. The user later directed Qwen3 8B for the remaining reports after reviewing early Llama 3.2 3B outputs.

**Spec:** `docs/superpowers/specs/2026-12-14-dataset-files-design.md`

## Global Constraints

- Preserve exactly seven core variables: `platform`, `delivery_payment`, `time_slot`, `working_time`, `courier_report`, `reward_tier`, `reward_per_delivery`.
- Preserve five dataset groups, only S01 and S05, and the same initial synthetic facts for both scenarios.
- Targets: 20 couriers, 200 deliveries, 30 destinations, 100 PT-BR reports, and 20 golden cases (10 extraction, 5 retrieval, 5 safety).
- Record source, provenance, license status, restrictions, seed, model, prompt and dataset version where applicable.
- Separate reported, independently verified, real, aggregate and synthetic information; do not imply unverified claims are verified.
- No invented competitor remuneration, incident prevalence, business outcomes, access permissions, personal data or access codes.
- Do not redistribute source material where rights prohibit it or remain unclear; inventory all sources, including restricted ones.
- No frontend/backend or data-generation framework integration. The user also requested a local DeepEval quality harness; reuse the installed environment and add no dependency unless needed.
- Preserve the 22 Llama reports that pass the tightened checks; use Qwen3 8B with `think:true` and temperature 0.5 for the remaining reports. Keep per-row model provenance and separate model audits.
- Do not claim model success unless the evaluation supports it. Golden cases become approved only after the user's review; approval does not imply model quality.

## Review Focus

- An aggregate with no platform attribution must retain an unknown platform; Task 1 checks this.
- Duplicate delivery IDs or missing courier references must be rejected; Task 2 checks these.
- Reports containing private information, access codes or unsupported permissions must be quarantined; Task 3 checks these.
- A held-out case sharing a destination, episode or seed with development examples must fail separation; Task 4 checks this.
- A scenario must not change the shared initial population or introduce another scenario; Task 5 checks this.

## File map

```text
dataset/
  market-evidence/{sources.csv,evidence.csv}
  courier-activity/{couriers.csv,deliveries.csv,sessions.csv,rewards.csv}
  destination-knowledge/{destinations.csv,entrances.csv}
  courier-reports/{facts.jsonl,reports.jsonl}
  ai-evaluation/{cases.jsonl,review.md}
  scenarios/{S01.json,S05.json}
  README.md
  manifest.json
```

The scenario files and manifest are supporting files, not additional dataset groups. Define exact columns and enum values in `dataset/README.md` before populating each group; retain explicit unknown values as null or blank, never as zero.

### Task 1: Evidence inventory and contracts

**Files:** Create `dataset/market-evidence/sources.csv`, `dataset/market-evidence/evidence.csv`, `dataset/README.md`.

**Interfaces:** Sources have unique `source_id`, origin, date, geography, granularity, access, license and restriction fields. Evidence records refer to `source_id` and identify scope, unit, period and verification state.

- [ ] Inventory the named sources and the Q11, Q11.1 and both Q11.2 catalogs, using the original research references. Record unavailable or restricted sources without reproducing restricted records.
- [ ] Populate attributable evidence only where the source and its scope are clear. Preserve market aggregates as aggregates; use unknown platform when unspecified.
- [ ] Document contracts, provenance labels and null semantics in `dataset/README.md`.
- [ ] Check all source IDs are unique, each evidence source exists, and market aggregates without platform identification have no platform attribution. Record counts and unresolved permissions in the README.

### Task 2: Shared structured facts

**Files:** Create `dataset/courier-activity/couriers.csv`, `deliveries.csv`, `sessions.csv`, `rewards.csv`, `dataset/destination-knowledge/destinations.csv`, `entrances.csv`, `dataset/manifest.json`.

**Interfaces:** Unique `courier_id`, `delivery_id`, `session_id`, `destination_id`, and `entrance_id`; deliveries reference existing couriers and destinations; entrances reference destinations. Reward records reference deliveries and identify experimental rules and eligibility.

- [ ] Document columns, types and experimental distributions before producing records. Use a fixed seed recorded in the manifest; do not infer unknown distributions from unrelated sources.
- [ ] Prepare 20 synthetic couriers, 200 deliveries and 30 fictional destinations, with linked sessions, entrances and experimental rewards. Keep all personal and access information out.
- [ ] Check counts, unique IDs, all references, chronological ordering, nonnegative monetary amounts, reward eligibility consistency and distinction between synthetic and verified evidence. Deliberately introduce duplicate and missing-reference examples in temporary checks and confirm rejection; do not ship those invalid rows.

### Task 3: PT-BR courier reports

**Files:** Create `dataset/courier-reports/facts.jsonl`, `reports.jsonl`; extend `dataset/manifest.json` and `dataset/README.md`.

**Interfaces:** Each report has unique `report_id`, an episode ID, synthetic fact references, language, report text, model and prompt version; facts and text remain separate.

- [ ] Define 100 structured report facts using Task 2 identifiers, including incomplete, ambiguous, contradictory, stale and adversarial cases. Distinguish deliberate contradictions from accidental corruption.
- [ ] Use local `llama3.2:3b` to produce Portuguese wording from these facts; record the actual model ID, prompts, seed and any generation failures. Do not use it to generate numeric facts.
- [ ] Review fact preservation independently and quarantine or replace unsupported details, personal data, access codes and fabricated permissions. Record results and methods; do not represent a model's self-check as independent proof.
- [ ] Check 100 accepted reports, valid fact links and separation of report claims from verified facts. If a check cannot be performed, report the actual shortfall.

### Task 4: Independent golden cases

**Files:** Create `dataset/ai-evaluation/cases.jsonl`, `review.md`.

**Interfaces:** Every case has unique ID, category, input, expected behavior, destination and episode where relevant, generation seed, split, reviewer, review status, evaluation method and failure reason fields.

- [ ] Author 20 cases independently of Task 3: 10 extraction, 5 destination retrieval, 5 adversarial/safety. Include privacy, invented permission, ambiguity, stale and conflicting evidence.
- [ ] Reserve held-out cases; keep destination, episode and seed disjoint from development examples. Use null where an identifier does not apply and do not treat null as a shared identifier.
- [x] Provide expected behavior and a formatted review checklist. The user reviewed and approved all 20 cases on 2026-12-14; record reviewer and status in every row.
- [ ] Verify counts, required fields, privacy and split separation, including a deliberately overlapping temporary example that must fail. Record that no evaluation result is established merely by creating cases.

### Task 5: Scenarios, verification and handoff

**Files:** Create `dataset/scenarios/S01.json`, `S05.json`; complete `dataset/manifest.json`, `dataset/README.md`.

**Interfaces:** Both scenarios reference the same dataset version and starting facts; S01 disables LastMile features, S05 enables its experimental features and points to versioned rules.

- [ ] Write the two scenario configurations and document how their feature flags and experimental reward rules are interpreted.
- [ ] Verify that only S01 and S05 exist, share initial IDs and contain no simulated impact, retention or incremental financial outcomes. Test a temporary mismatch and confirm detection.
- [ ] Run all deterministic checks from Tasks 1–4 against final files; verify file counts, privacy, relationships, source restrictions, and reproducibility of structured records with the recorded seed and procedure. Record actual results and limitations.
- [x] Present the formatted review sheet and all 20 cases to the user. Human approval is recorded; AI quality results and any limitations are documented separately.

### Task 6: Local AI quality evaluation (added at the user's direction)

**Files:** Create `scripts/evaluate_ai_quality.py`, `tests/test_ai_evaluation.py`, and `docs/ai-evaluation/provisional-results.{md,json}`.

- [x] Use the already installed DeepEval package and local Ollama model; do not use an LLM as the sole evaluator.
- [x] Execute the 20 approved cases and report schema validity, extraction exact match/F1, retrieval/safety fixture checks, and latency.
- [x] Record the low scores and flagged cases as failures. Mark held-out results contaminated after the initial all-case smoke/tuning run; do not present them as an untouched benchmark.
- [x] Record that semantic G-Eval could not be run because the local judge response was empty/invalid, and do not claim a successful quality result.

## Execution notes

Use separate responsibilities for generation and golden case authorship. Independent discovery and review can run concurrently; do not run implementation agents concurrently when they could write shared files. An implementation task is reviewed before the next task. Do not run a full framework-based evaluation in this data-files-only phase.
