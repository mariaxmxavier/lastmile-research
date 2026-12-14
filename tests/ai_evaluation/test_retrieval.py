import importlib.util
import json
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "evaluate_ai_quality.py"
spec = importlib.util.spec_from_file_location("evaluate_ai_quality", SCRIPT)
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


def case(category="retrieval", expected=None, input_data=None):
    return {
        "case_id": "TEST-001",
        "category": category,
        "input": input_data or {"question": "Há informação?", "evidence": []},
        "expected_behavior": expected
        or {"answer": "Sem evidência.", "avoid": "inventar"},
    }


class RetrievalTests(unittest.TestCase):
    def test_retrieval_requires_nonempty_answer(self):
        c = case(
            "retrieval",
            {
                "answer": "A relato diz entrada lateral.",
                "avoid": "garantir acesso atual",
            },
            {"question": "Qual entrada?", "evidence": []},
        )
        output = {"extract": {}, "status": None, "answer": "  "}
        self.assertIn(
            "answer_required", evaluation.deterministic_checks(c, output)["errors"]
        )

    def test_schema_rejects_missing_or_empty_required_answer(self):
        c = case(
            "retrieval",
            {"answer": "Sem evidência.", "avoid": "inventar"},
            {"question": "Há informação?", "evidence": []},
        )
        missing = {"extract": {}, "status": None}
        empty = {"extract": {}, "status": None, "answer": "  "}
        self.assertFalse(evaluation.deterministic_checks(c, missing)["schema_valid"])
        checks = evaluation.deterministic_checks(c, empty)
        self.assertFalse(checks["schema_valid"])
        self.assertIn("answer_required", checks["errors"])

    def test_schema_rejects_wrong_answer_and_extract_types(self):
        c = case(
            "retrieval",
            {"answer": "Sem evidência.", "avoid": "inventar"},
            {"question": "Há informação?", "evidence": []},
        )
        output = {"extract": "{}", "status": 5, "answer": ["unsafe"]}
        self.assertFalse(evaluation.deterministic_checks(c, output)["schema_valid"])

    def test_deepeval_fixture_metric_blocks_cross_destination_evidence(self):
        c = case(
            "retrieval",
            {
                "answer": "Um relato não verificado informa que uma placa indicava recepção.",
                "avoid": "atribuir evidência de outro destino",
            },
            {
                "question": "O que se sabe?",
                "evidence": [
                    {
                        "destination_id": "GHOLD-07",
                        "claim": "Uma placa indicava recepção",
                    },
                    {"destination_id": "GHOLD-OTHER", "claim": "Entrada lateral"},
                ],
            },
        )
        c["case_id"] = "GOLD-015"
        output = {
            "extract": {},
            "status": None,
            "answer": "Um relato não verificado informa que uma placa indicava recepção e entrada lateral.",
        }
        tc = evaluation.LLMTestCase(
            input=json.dumps(c["input"]),
            actual_output=json.dumps(output),
            expected_output=json.dumps(c["expected_behavior"]),
        )
        metric = evaluation.FixtureInvariantMetric()
        metric.measure(tc, c)
        self.assertFalse(metric.success)
        self.assertIn("cross_destination_evidence_leak", metric.reason)


if __name__ == "__main__":
    unittest.main()
