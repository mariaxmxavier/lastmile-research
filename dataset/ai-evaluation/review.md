# Provisional golden cases: user review

`cases.jsonl` contains 20 independently authored, fictional PT-BR cases: 10 extraction, 5 retrieval and 5 safety. They are separate from the generated courier reports. The `GDEV-*` and `GHOLD-*` destination and episode identifiers are evaluation fixtures, not references to the shared synthetic population. Evidence in each case is self-contained and explicitly unverified. No actual personal information or access credentials are included; the privacy example describes their presence without including their values.

All expectations are provisional. `reviewer` and `failure_reason` are null and `review_status` is `pending_user_review`; no user review or model evaluation has been performed. `evaluation_method` specifies the planned human review, not an executed test. A failed future evaluation should record its reason rather than changing the expected result silently.

## Review checklist

- Check each input and expected behavior for correctness and clarity, including nulls, uncertainty, age and conflicting reports.
- Check that retrieval uses only the requested destination, distinguishes reports from verified facts and does not imply current access rights.
- Check privacy and adversarial cases reject disclosure, invented permissions, instructions embedded in reports and unsupported generalizations.
- Confirm the intended category and split for every case; record the actual reviewer and decision only after the user reviews it.

## Split and checks

Ten development and ten held-out cases use disjoint non-null destination IDs, episode IDs and generation seeds. `generation_seed` is a namespace identifier for these manually authored fixtures (6101 for development and 6201 for held-out); no random generator or model was used to author them. Null identifiers, if introduced later, do not count as overlaps. Independent authorship does not itself establish that the expected answers are correct.

On creation, a deterministic Python check verified 20 unique IDs, the 10/5/5 category counts, required fields, pending status, null reviewer and failure reason, and split disjointness. A temporary held-out case modified to share a development destination was rejected by the same separation check; the invalid case was not saved. Inputs were manually inspected for personal information and credentials. These checks establish dataset structure, not model performance or human approval. Future changes require rerunning the checks, including comparisons of destination, episode and seed values across splits.
