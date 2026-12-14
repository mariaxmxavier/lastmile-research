import json
import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.ai_evaluation import validate_group

ROOT = Path(__file__).resolve().parents[3]


def case(
    case_id,
    split,
    *,
    destination_id=None,
    episode_id=None,
    generation_seed=None,
    reviewer="user",
    review_status="approved",
):
    return {
        "case_id": case_id,
        "split": split,
        "destination_id": destination_id,
        "episode_id": episode_id,
        "generation_seed": generation_seed,
        "reviewer": reviewer,
        "review_status": review_status,
    }


class AIEvaluationDatasetValidationTests(unittest.TestCase):
    def test_current_golden_cases_pass_reviewer_and_split_checks(self):
        self.assertEqual([], validate_group(ROOT / "dataset"))

    def test_every_case_requires_approval_and_reviewer(self):
        for reviewer, review_status in (
            ("user", "pending_user_review"),
            ("", "approved"),
        ):
            with self.subTest(reviewer=reviewer, review_status=review_status):
                with tempfile.TemporaryDirectory() as temp:
                    dataset = Path(temp)
                    write_cases(
                        dataset,
                        [
                            case(
                                "GOLD-TEST",
                                "development",
                                reviewer=reviewer,
                                review_status=review_status,
                            )
                        ],
                    )
                    self.assertEqual(
                        [
                            "golden case GOLD-TEST: human approval and reviewer must be recorded"
                        ],
                        validate_group(dataset),
                    )

    def test_each_development_held_out_identifier_overlap_is_reported(self):
        for field in ("destination_id", "episode_id", "generation_seed"):
            with self.subTest(field=field):
                with tempfile.TemporaryDirectory() as temp:
                    dataset = Path(temp)
                    write_cases(
                        dataset,
                        [
                            case("GOLD-DEV", "development", **{field: "shared"}),
                            case("GOLD-HOLD", "held_out", **{field: "shared"}),
                        ],
                    )
                    self.assertEqual(
                        [f"golden split leakage in {field}"], validate_group(dataset)
                    )

    def test_identifiers_are_scoped_to_known_splits_and_fields(self):
        with tempfile.TemporaryDirectory() as temp:
            dataset = Path(temp)
            write_cases(
                dataset,
                [
                    case("GOLD-DEV", "development", destination_id="same"),
                    case("GOLD-OTHER", "review", destination_id="same"),
                ],
            )
            self.assertEqual([], validate_group(dataset))


def write_cases(dataset_root, cases):
    group = dataset_root / "ai-evaluation"
    group.mkdir(parents=True, exist_ok=True)
    (group / "cases.jsonl").write_text(
        "\n".join(json.dumps(row) for row in cases) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    unittest.main()
