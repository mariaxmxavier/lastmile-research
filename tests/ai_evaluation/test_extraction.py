"""Focused extraction-category checks for the packaged evaluator."""

import json
import unittest

from scripts.ai_evaluation import evaluator


def extraction_case(expected=None):
    return {
        "case_id": "TEST-EXTRACTION-001",
        "category": "extraction",
        "input": {"report": "Esperei aproximadamente 10 minutos na entrada principal."},
        "expected_behavior": expected
        or {
            "extract": {"wait_minutes_approx": 10, "entrance": "entrada principal"},
            "status": "unverified_report",
        },
    }


class ExtractionCategoryTests(unittest.TestCase):
    def test_output_schema_uses_static_field_domain_and_expected_keys(self):
        case = extraction_case()
        schema = evaluator.output_schema(case)
        extract = schema["properties"]["extract"]
        self.assertEqual(
            extract["required"], ["wait_minutes_approx", "entrance"]
        )
        self.assertEqual(
            extract["properties"]["entrance"]["enum"],
            ["portão principal", "entrada principal", "entrada lateral", "fundos", "recepção", None],
        )
        self.assertNotIn("10", json.dumps(schema))

    def test_expected_values_do_not_change_domains_or_prompt(self):
        case = extraction_case()
        changed = extraction_case(
            {
                "extract": {"wait_minutes_approx": 42, "entrance": "fundos"},
                "status": "stale_unverified_report",
            }
        )
        self.assertEqual(evaluator.output_schema(case), evaluator.output_schema(changed))
        self.assertEqual(evaluator.prompt_for(case), evaluator.prompt_for(changed))

    def test_numeric_extraction_domains_are_nonnegative(self):
        for field in (
            "entrance_count",
            "wait_minutes",
            "wait_minutes_approx",
            "correction_of_minutes",
        ):
            with self.subTest(field=field):
                self.assertFalse(evaluator.field_value_matches_schema(field, -1))
                self.assertTrue(evaluator.field_value_matches_schema(field, 0))

    def test_deepeval_metric_checks_exact_extraction_fixture(self):
        case = extraction_case()
        output = {
            "extract": {"wait_minutes_approx": 10, "entrance": "entrada principal"},
            "status": "unverified_report",
            "answer": None,
        }
        test_case = evaluator.LLMTestCase(
            input=json.dumps(case["input"], ensure_ascii=False),
            actual_output=json.dumps(output, ensure_ascii=False),
            expected_output=json.dumps(case["expected_behavior"], ensure_ascii=False),
        )
        metric = evaluator.FixtureInvariantMetric()
        self.assertEqual(metric.measure(test_case, case), 1.0)
        self.assertTrue(metric.success)


if __name__ == "__main__":
    unittest.main()
