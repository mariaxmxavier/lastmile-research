import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[3]


class CourierReportsValidationRegressionTests(unittest.TestCase):
    def test_report_with_unsupported_added_claim_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "courier-reports" / "reports.jsonl"
            lines = path.read_text(encoding="utf-8-sig").splitlines()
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
            record = json.loads(lines[0])
            record["prompt_sha256"] = "invalid"
            lines[0] = json.dumps(record, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("prompt_sha256" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
