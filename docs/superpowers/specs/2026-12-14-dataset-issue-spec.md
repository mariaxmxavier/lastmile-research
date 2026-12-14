# LastMile dataset files

## Problem Statement

LastMile needs traceable data to test its courier loyalty and collaborative destination knowledge MVP. Existing research describes useful sources and operational cases, but the available evidence does not join individual payments, working time, destination access and incident outcomes. Some source permissions and real-world distributions remain unresolved.

## Solution

Prepare five documented groups of evidence references and synthetic data, with local Llama-generated Portuguese reports and a separate golden set for human review. The files support functional testing of S01 and S05 without claiming business impact or production readiness.

```text
Research --> market evidence --> structured synthetic facts --> PT-BR reports
                                   |                         |
                                   +--> activity + destination knowledge

Independent golden cases --> user review --> future evaluation
Same initial facts --> S01 conventional | S05 LastMile
```

## User Stories

1. As a data engineer, I want a source inventory, so that I can find relevant evidence.
2. As a data engineer, I want each source's availability and granularity recorded, so that I can interpret it correctly.
3. As a data engineer, I want license and access restrictions recorded, so that reuse decisions are visible.
4. As an analyst, I want market aggregates distinguished from platform observations, so that I do not attribute market values to an individual platform.
5. As an analyst, I want reported and verified payments separated, so that a claim is not mistaken for a reconciled credit.
6. As a researcher, I want unknown data represented as unknown, so that missing evidence is not converted to zero.
7. As a data engineer, I want stable identifiers and references, so that I can join related records.
8. As a data engineer, I want reproducible synthetic facts and recorded seeds, so that I can reconstruct the structured dataset.
9. As a researcher, I want experimental distributions labeled, so that test parameters are not presented as population estimates.
10. As a dataset consumer, I want courier activity, working sessions and rewards, so that I can exercise the loyalty scenario.
11. As a dataset consumer, I want fictional destinations and entrances, so that I can exercise destination knowledge.
12. As a reviewer, I want structured facts separate from reports, so that I can compare the text with its source facts.
13. As a researcher, I want varied PT-BR reports, so that extraction can be tested on realistic wording.
14. As a researcher, I want incomplete, ambiguous, contradictory, stale and adversarial examples, so that handling of uncertainty can be examined.
15. As a courier, I want personal information and access codes excluded, so that reports do not disclose private information.
16. As a courier, I want destination knowledge to avoid asserting unverified permissions, so that it does not encourage unauthorized access.
17. As a reviewer, I want independently authored golden cases with expected outcomes, so that I can assess extraction, retrieval and safety.
18. As a reviewer, I want my review status recorded, so that provisional cases are not represented as approved.
19. As a researcher, I want development and held-out cases separated by destination, episode and seed, so that evaluation leakage is reduced.
20. As an analyst, I want S01 and S05 to share starting conditions, so that functional differences arise from their configurations.
21. As an analyst, I want the scenario results separated from business outcomes, so that synthetic data is not mistaken for evidence of impact.
22. As a maintainer, I want machine-readable contracts and deterministic checks, so that consumers can identify invalid records.
23. As a maintainer, I want model, prompt and dataset versions recorded, so that generated reports can be traced.
24. As a reviewer, I want actual checks and limitations documented, so that incomplete evaluation is not presented as a pass.

## Implementation Decisions

- Deliver five logical groups: market evidence, courier activity, destination knowledge, courier reports and AI evaluation. Supporting scenario and manifest files are not additional groups.
- Preserve seven core variables: platform, delivery payment, time slot, working time, courier report, reward tier and reward per delivery. Delivery count is derived; contribution margin and incremental orders are outcomes.
- Target 20 couriers, 200 deliveries, 30 destinations, 100 reports and 20 golden cases. Golden cases comprise 10 extraction, 5 retrieval and 5 safety cases; retain the agreed development and held-out split.
- Inventory all identified sources; retain references and metadata when redistribution is prohibited or rights remain unclear.
- Use deterministic synthetic facts before local Llama 3.2 3B wording and extraction. Llama does not decide numeric values, reward eligibility, validation or payment authorization.
- Use only S01 and S05 with the same synthetic initial facts. Reward rules and values are experimental.
- The user independently reviews golden cases later. Pending cases remain provisional. Muse is not used.
- This phase produces data files and documentation; it does not connect dataset frameworks or create application services.
- The file contracts are the highest test seam: consumers inspect the documented fields, records, relationships, provenance and validation results. No new software seam is needed merely to wrap files.

## Testing Decisions

- Test observable file behavior and contract invariants, not internal preparation details. Check counts, schema, uniqueness, references, chronology, reward consistency and reproducibility.
- Check provenance, platform attribution, source restrictions, privacy, stale or conflicting claims, and absence of fabricated permissions.
- Check development and held-out separation by destination, episode and seed and verify that scenario configurations share the same initial identifiers.
- Use intentionally invalid temporary examples to confirm checks reject duplicate identifiers, missing references, unsafe content, leakage and mismatched scenario inputs.
- Existing research inventories and the product data dictionary are prior art for provenance and domain constraints; no existing dataset pipeline test suite has been established in discovery.
- Do not claim AI evaluation success until an evaluation has actually run; 20 reviewed cases do not establish production reliability.

## Out of Scope

Frontend, backend, private API integrations, framework integration in this phase, fine-tuning, production payment authorization, unsupported redistribution, simulated retention improvements, fabricated business outcomes and scenarios beyond S01 and S05.

## Further Notes

Brazilian per-attempt incident prevalence, real courier dialogue and several access-stage time distributions remain unverified. Local Llama passed a small structured-output smoke check; full task quality and throughput are not established. The implementation plan still requires the user's explicit approval before work starts.
