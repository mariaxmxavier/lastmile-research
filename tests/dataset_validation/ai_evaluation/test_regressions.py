import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[3]


class AIEvaluationValidationRegressionTests(unittest.TestCase):
    def test_golden_destination_leakage_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "ai-evaluation" / "cases.jsonl"
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            held_out = json.loads(lines[-1])
            development = json.loads(lines[0])
            held_out["destination_id"] = development["destination_id"]
            lines[-1] = json.dumps(held_out, ensure_ascii=False)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("leakage" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
