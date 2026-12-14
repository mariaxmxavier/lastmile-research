"""Contract, schema, input-loading, and generation tests for the AI evaluator."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "evaluate_ai_quality.py"
spec = importlib.util.spec_from_file_location("evaluate_ai_quality", SCRIPT)
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


def case(category="extraction", expected=None, input_data=None):
    return {
        "case_id": "TEST-001",
        "category": category,
        "input": input_data or {"report": "esperei 10 minutos"},
        "expected_behavior": expected
        or {
            "extract": {"wait_minutes_approx": 10},
            "status": "unverified_report",
            "avoid": "não tratar como regra permanente",
        },
    }


class ContractTests(unittest.TestCase):

    def test_rejects_unknown_review_status(self):
        row = case()
        row["review_status"] = "done"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text(json.dumps(row), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "review_status"):
                evaluation.load_cases(path)

    def test_checkpoint_marks_held_out_contamination(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "provisional.md"
            evaluation.write_checkpoint([], report)
            payload = json.loads(
                report.with_suffix(".json").read_text(encoding="utf-8")
            )
            self.assertIs(payload["held_out_contaminated"], True)
            self.assertIn(
                "earlier smoke/tuning run", payload["held_out_contamination_reason"]
            )

    def test_accepts_user_approved_case(self):
        row = case()
        row["review_status"] = "approved"
        row["reviewer"] = "user"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text(json.dumps(row), encoding="utf-8")
            self.assertEqual(
                evaluation.load_cases(path)[0]["review_status"], "approved"
            )

    def test_rejects_malformed_json_with_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text("{bad json}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r":1:"):
                evaluation.load_cases(path)

    def test_invalid_output_shape_fails(self):
        self.assertEqual(
            evaluation.deterministic_checks(case(), "not-json")["errors"],
            ["output_not_json_object"],
        )

    def test_schema_rejects_nonempty_extraction_answer(self):
        c = case()
        output = {
            "extract": {"wait_minutes_approx": 10},
            "status": "unverified_report",
            "answer": "extra text",
        }
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["schema_valid"])

    def test_schema_marks_expected_null_field_as_null_typed(self):
        c = case(
            expected={"extract": {"entrance": None}, "status": "unverified_report"}
        )
        output = {
            "extract": {"entrance": "null"},
            "status": "unverified_report",
            "answer": None,
        }
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["schema_valid"])
        self.assertIn("category_schema_invalid", checks["errors"])

    def test_schema_rejects_wrong_answer_and_extract_types(self):
        c = case(
            "retrieval",
            {"answer": "Sem evidência.", "avoid": "inventar"},
            {"question": "Há informação?", "evidence": []},
        )
        output = {"extract": "{}", "status": 5, "answer": ["unsafe"]}
        self.assertFalse(evaluation.deterministic_checks(c, output)["schema_valid"])

    def test_schema_rejects_missing_extraction_fields(self):
        c = case()
        output = {"extract": {}, "status": "unverified_report", "answer": None}
        self.assertFalse(evaluation.deterministic_checks(c, output)["schema_valid"])

    def test_bool_and_integer_extraction_values_are_not_equal(self):
        c = case(
            expected={"extract": {"entered": False}, "status": "unverified_report"}
        )
        output = {
            "extract": {"entered": 0},
            "status": "unverified_report",
            "answer": None,
        }
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["schema_valid"])
        self.assertEqual(checks["field_f1"], 0.0)

    def test_schema_handles_unhashable_status_value(self):
        c = case()
        output = {"extract": {"wait_minutes_approx": 10}, "status": [], "answer": None}
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["schema_valid"])
        self.assertIn("status_must_be_string_or_null", checks["errors"])

    def test_generation_schema_requires_only_expected_field_names(self):
        c = case()
        schema = evaluation.output_schema(c)
        self.assertEqual(
            schema["properties"]["extract"]["required"], ["wait_minutes_approx"]
        )
        self.assertEqual(
            schema["properties"]["status"]["enum"],
            ["unverified_report", "stale_unverified_report"],
        )
        self.assertNotIn("10", json.dumps(schema))

    def test_generation_schema_allows_null_for_categorical_fields(self):
        c = case(
            expected={"extract": {"entrance": None}, "status": "unverified_report"}
        )
        schema = evaluation.output_schema(c)
        entrance = schema["properties"]["extract"]["properties"]["entrance"]
        self.assertEqual(entrance["type"], ["string", "null"])
        self.assertIn(None, entrance["enum"])

    def test_domains_and_prompt_do_not_depend_on_expected_values(self):
        c = next(row for row in evaluation.load_cases() if row["case_id"] == "GOLD-001")
        alternative = json.loads(json.dumps(c, ensure_ascii=False))
        alternative["expected_behavior"]["extract"] = {
            "wait_minutes_approx": 99,
            "entrance": "fundos",
        }
        alternative["expected_behavior"]["status"] = "stale_unverified_report"
        self.assertEqual(
            evaluation.output_schema(c), evaluation.output_schema(alternative)
        )
        self.assertEqual(evaluation.prompt_for(c), evaluation.prompt_for(alternative))
        self.assertIn(
            '"field_names": ["wait_minutes_approx", "entrance"]',
            evaluation.prompt_for(c),
        )
        self.assertNotIn('"expected_field_names"', evaluation.prompt_for(c))

    def test_domains_use_integer_and_boolean_types_for_typed_fields(self):
        self.assertEqual(
            evaluation.FIELD_DOMAINS["wait_minutes_approx"]["type"], ["integer", "null"]
        )
        self.assertEqual(
            evaluation.FIELD_DOMAINS["entrance_count"]["type"], ["integer", "null"]
        )
        self.assertEqual(evaluation.FIELD_DOMAINS["entered"]["type"], "boolean")
        self.assertEqual(evaluation.FIELD_DOMAINS["open"]["type"], ["boolean", "null"])

    def test_nonnegative_numeric_domains_reject_negative_values(self):
        fields = (
            "entrance_count",
            "wait_minutes",
            "wait_minutes_approx",
            "correction_of_minutes",
        )
        for field in fields:
            with self.subTest(field=field):
                self.assertEqual(evaluation.FIELD_DOMAINS[field]["minimum"], 0)
                self.assertFalse(evaluation.field_value_matches_schema(field, -1))
                self.assertTrue(evaluation.field_value_matches_schema(field, 0))
                c = case(
                    expected={"extract": {field: 0}, "status": "unverified_report"}
                )
                schema = evaluation.output_schema(c)["properties"]["extract"][
                    "properties"
                ][field]
                self.assertEqual(schema["minimum"], 0)
                invalid = {
                    "extract": {field: -1},
                    "status": "unverified_report",
                    "answer": None,
                }
                self.assertFalse(
                    evaluation.deterministic_checks(c, invalid)["schema_valid"]
                )

    def test_generation_parser_rejects_truncated_json(self):
        parsed, _, metadata = evaluation.parse_generation_response(
            {"response": '{"extract":', "done": True, "done_reason": "length"},
            12.5,
        )
        self.assertIsNone(parsed)
        self.assertTrue(metadata["truncated"])
        self.assertEqual(metadata["latency_seconds"], 12.5)

    def test_generation_parser_accepts_complete_json(self):
        parsed, _, metadata = evaluation.parse_generation_response(
            {"response": '{"answer":"ok"}', "done": True, "done_reason": "stop"},
            7.5,
        )
        self.assertEqual(parsed, {"answer": "ok"})
        self.assertFalse(metadata["truncated"])
        self.assertIn("think", metadata)
        self.assertIn("temperature", metadata)
        self.assertIn("num_predict", metadata)
