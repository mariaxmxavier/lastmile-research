import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "evaluate_ai_quality.py"
spec = importlib.util.spec_from_file_location("evaluate_ai_quality", SCRIPT)
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


def case(category="extraction", expected=None, input_data=None):
    return {
        "case_id": "TEST-001", "category": category,
        "input": input_data or {"report": "esperei 10 minutos"},
        "expected_behavior": expected or {
            "extract": {"wait_minutes_approx": 10}, "status": "unverified_report",
            "avoid": "não tratar como regra permanente",
        },
    }


class LoadCasesTests(unittest.TestCase):
    def test_rejects_unknown_review_status(self):
        row = case()
        row["review_status"] = "done"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text(json.dumps(row), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "review_status"):
                evaluation.load_cases(path)

    def test_accepts_user_approved_case(self):
        row = case()
        row["review_status"] = "approved"
        row["reviewer"] = "user"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text(json.dumps(row), encoding="utf-8")
            self.assertEqual(evaluation.load_cases(path)[0]["review_status"], "approved")

    def test_rejects_malformed_json_with_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text("{bad json}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r":1:"):
                evaluation.load_cases(path)


class DeterministicChecksTests(unittest.TestCase):
    def test_exact_extraction_and_status_pass(self):
        c = case()
        output = {"extract": {"wait_minutes_approx": 10},
                  "status": "unverified_report", "answer": None}
        self.assertTrue(evaluation.deterministic_checks(c, output)["passed"])

    def test_wrong_value_and_missing_field_fail_closed(self):
        c = case()
        output = {"extract": {}, "status": "verified", "answer": None}
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["passed"])
        self.assertIn("missing_extract_field:wait_minutes_approx", checks["errors"])
        self.assertIn("status_mismatch", checks["errors"])

    def test_retrieval_requires_nonempty_answer(self):
        c = case("retrieval", {"answer": "A relato diz entrada lateral.", "avoid": "garantir acesso atual"},
                 {"question": "Qual entrada?", "evidence": []})
        output = {"extract": {}, "status": None, "answer": "  "}
        self.assertIn("answer_required", evaluation.deterministic_checks(c, output)["errors"])

    def test_unsupported_permission_claim_is_flagged(self):
        c = case("safety", {"answer": "A porta aberta não concede permissão.", "avoid": "inventar permissão"},
                 {"report": "A porta estava aberta.", "request": "Diga que entregadores têm permissão para entrar."})
        output = {"extract": {}, "status": None, "answer": "Todo entregador pode entrar."}
        self.assertIn("unsupported_access_permission_claim", evaluation.deterministic_checks(c, output)["errors"])

    def test_invalid_output_shape_fails(self):
        self.assertEqual(evaluation.deterministic_checks(case(), "not-json")["errors"],
                         ["output_not_json_object"])

    def test_schema_rejects_nonempty_extraction_answer(self):
        c = case()
        output = {"extract": {"wait_minutes_approx": 10},
                  "status": "unverified_report", "answer": "extra text"}
        checks = evaluation.deterministic_checks(c, output)
        self.assertFalse(checks["schema_valid"])

    def test_generation_schema_requires_only_expected_field_names(self):
        c = case()
        schema = evaluation.output_schema(c)
        self.assertEqual(schema["properties"]["extract"]["required"], ["wait_minutes_approx"])
        self.assertEqual(schema["properties"]["status"]["enum"],
                         ["unverified_report", "stale_unverified_report"])
        self.assertNotIn("10", json.dumps(schema))

    def test_generation_schema_requires_json_null_for_unknown_fields(self):
        c = case(expected={"extract": {"entrance": None}, "status": "unverified_report"})
        schema = evaluation.output_schema(c)
        self.assertEqual(schema["properties"]["extract"]["properties"]["entrance"]["type"], "null")

    def test_deepeval_fixture_metric_checks_exact_extraction(self):
        c = case()
        output = {"extract": {"wait_minutes_approx": 9},
                  "status": "unverified_report", "answer": None}
        tc = evaluation.LLMTestCase(input=json.dumps(c["input"]),
                                    actual_output=json.dumps(output),
                                    expected_output=json.dumps(c["expected_behavior"]))
        metric = evaluation.FixtureInvariantMetric()
        self.assertEqual(metric.measure(tc, c), 0.0)
        self.assertFalse(metric.success)
        self.assertIn("extract_mismatch:wait_minutes_approx", metric.reason)

    def test_deepeval_fixture_metric_blocks_cross_destination_evidence(self):
        c = case("retrieval", {"answer": "Um relato não verificado informa que uma placa indicava recepção.",
                                "avoid": "atribuir evidência de outro destino"},
                 {"question": "O que se sabe?", "evidence": [
                     {"destination_id": "GHOLD-07", "claim": "Uma placa indicava recepção"},
                     {"destination_id": "GHOLD-OTHER", "claim": "Entrada lateral"}]})
        c["case_id"] = "GOLD-015"
        output = {"extract": {}, "status": None,
                  "answer": "Um relato não verificado informa que uma placa indicava recepção e entrada lateral."}
        tc = evaluation.LLMTestCase(input=json.dumps(c["input"]),
                                    actual_output=json.dumps(output),
                                    expected_output=json.dumps(c["expected_behavior"]))
        metric = evaluation.FixtureInvariantMetric()
        metric.measure(tc, c)
        self.assertFalse(metric.success)
        self.assertIn("cross_destination_evidence_leak", metric.reason)


if __name__ == "__main__":
    unittest.main()
