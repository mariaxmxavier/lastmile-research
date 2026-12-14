import json
import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.courier_reports import validate_group


class CourierReportsValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "courier-reports").mkdir()
        (self.root / "courier-activity").mkdir()
        self.fact = {
            "fact_id": "RF001",
            "episode_id": "DEL001",
            "courier_id": "COU001",
            "destination_id": "DST001",
            "case_type": "incomplete",
            "claim": "A entrada não foi identificada.",
            "verification_status": "synthetic_unverified_report",
        }
        self.report = {
            "report_id": "REP001",
            "episode_id": "DEL001",
            "fact_ids": ["RF001"],
            "text": "Não foi possível identificar por qual entrada acessar.",
            "provenance": "synthetic_generated_wording",
            "verification_status": "unverified_report",
        }
        self.write_jsonl("courier-reports/facts.jsonl", [self.fact])
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        (self.root / "courier-activity" / "deliveries.csv").write_text(
            "delivery_id,courier_id,destination_id\nDEL001,COU001,DST001\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def write_jsonl(self, relative, records):
        path = self.root / relative
        path.write_text(
            "".join(
                json.dumps(record, ensure_ascii=False) + "\n" for record in records
            ),
            encoding="utf-8",
        )

    def test_fact_faithful_paraphrase_is_accepted(self):
        self.assertEqual([], validate_group(self.root))

    def test_fact_delivery_identity_mismatch_is_reported(self):
        self.fact["destination_id"] = "DST999"
        self.write_jsonl("courier-reports/facts.jsonl", [self.fact])
        errors = validate_group(self.root)
        self.assertTrue(any("delivery" in error for error in errors), errors)

    def test_missing_report_fact_link_is_reported(self):
        self.report["fact_ids"] = ["RF999"]
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("missing fact" in error for error in errors), errors)

    def test_personal_or_access_data_in_report_is_reported(self):
        self.report["text"] = "A senha de acesso é 123456."
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("privacy" in error for error in errors), errors)

    def test_reported_and_unverified_states_remain_distinct(self):
        self.report["verification_status"] = "verified_report"
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("verification_status" in error for error in errors), errors)

    def test_unreferenced_fact_is_reported(self):
        self.write_jsonl("courier-reports/reports.jsonl", [])
        errors = validate_group(self.root)
        self.assertTrue(any("unreferenced fact" in error for error in errors), errors)

    def test_ordinary_numeric_report_wording_is_allowed(self):
        self.report["text"] = "Após 15 minutos, ainda não identifiquei a entrada."
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        self.assertEqual([], validate_group(self.root))

    def test_report_must_preserve_required_category_information(self):
        # The first report omits the second alternative required by ambiguity.
        self.fact["case_type"] = "ambiguous"
        self.write_jsonl("courier-reports/facts.jsonl", [self.fact])
        self.report["text"] = "A entrada pode ser pela lateral."
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("semantic" in error for error in errors), errors)

    def test_extra_sentence_is_rejected(self):
        self.report["text"] = self.report["text"] + " A entrada está autorizada."
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("sentence" in error for error in errors), errors)

    def test_unsupported_permission_claim_is_rejected(self):
        self.report["text"] = (
            "Não foi possível identificar a entrada, mas ela está autorizada."
        )
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("permission" in error for error in errors), errors)

        # A positive identification contradicts the linked incomplete fact.
        self.fact["case_type"] = "incomplete"
        self.write_jsonl("courier-reports/facts.jsonl", [self.fact])
        self.report["text"] = "A entrada foi identificada."
        self.write_jsonl("courier-reports/reports.jsonl", [self.report])
        errors = validate_group(self.root)
        self.assertTrue(any("semantic" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
