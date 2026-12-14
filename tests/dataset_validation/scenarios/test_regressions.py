import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[3]


class ScenarioValidationRegressionTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
