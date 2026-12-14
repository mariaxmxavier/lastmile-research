import tempfile
import unittest
from pathlib import Path
import shutil

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[1]


class DatasetValidationTests(unittest.TestCase):
    def test_current_dataset_has_no_validation_errors(self):
        self.assertEqual([], validate_dataset(ROOT / "dataset"))

    def test_missing_delivery_courier_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "courier-activity" / "deliveries.csv"
            text = path.read_text(encoding="utf-8-sig")
            path.write_text(text.replace("COU001", "UNKNOWN", 1), encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("courier_id" in error for error in errors), errors)

    def test_scenario_initial_inputs_must_match(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "scenarios" / "S05.json"
            text = path.read_text(encoding="utf-8-sig")
            path.write_text(
                text.replace("couriers.csv", "sessions.csv", 1), encoding="utf-8"
            )
            errors = validate_dataset(target)
            self.assertTrue(any("initial_facts" in error for error in errors), errors)

    def test_golden_destination_leakage_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "ai-evaluation" / "cases.jsonl"
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            import json

            held_out = json.loads(lines[-1])
            development = json.loads(lines[0])
            held_out["destination_id"] = development["destination_id"]
            lines[-1] = json.dumps(held_out, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("leakage" in error for error in errors), errors)

    def test_report_with_unsupported_added_claim_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "courier-reports" / "reports.jsonl"
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            import json

            record = json.loads(lines[0])
            record["text"] += " A entrada está autorizada."
            lines[0] = json.dumps(record, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("claim" in error for error in errors), errors)

    def test_invalid_prompt_hash_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "courier-reports" / "reports.jsonl"
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            import json

            record = json.loads(lines[0])
            record["prompt_sha256"] = "invalid"
            lines[0] = json.dumps(record, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("prompt_sha256" in error for error in errors), errors)

    def test_unattributed_aggregate_cannot_name_a_platform(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "market-evidence" / "evidence.csv"
            text = path.read_text(encoding="utf-8-sig")
            path.write_text(
                text.replace(",,real_aggregate,", ",ifood,real_aggregate,"),
                encoding="utf-8",
            )
            errors = validate_dataset(target)
            self.assertTrue(
                any("aggregate" in error and "platform" in error for error in errors),
                errors,
            )


if __name__ == "__main__":
    unittest.main()
