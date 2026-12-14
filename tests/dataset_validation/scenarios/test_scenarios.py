import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.scenarios import validate_group


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
DATASET_ROOT = REPOSITORY_ROOT / "dataset"


class ScenarioValidationTests(unittest.TestCase):
    def test_current_scenarios_satisfy_group_invariants(self):
        self.assertEqual([], validate_group(DATASET_ROOT))

    def test_missing_scenario_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            dataset_root = Path(temporary_directory) / "dataset"
            shutil.copytree(DATASET_ROOT / "scenarios", dataset_root / "scenarios")
            (dataset_root / "scenarios" / "S05.json").unlink()

            errors = validate_group(dataset_root)

        self.assertTrue(
            any("S01" in error and "S05" in error for error in errors), errors
        )

    def test_extra_scenario_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            dataset_root = Path(temporary_directory) / "dataset"
            shutil.copytree(DATASET_ROOT / "scenarios", dataset_root / "scenarios")
            (dataset_root / "scenarios" / "S99.json").write_text(
                "{}", encoding="utf-8"
            )

            errors = validate_group(dataset_root)

        self.assertTrue(
            any("S01" in error and "S05" in error for error in errors), errors
        )

    def test_scenario_id_must_match_its_filename(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            dataset_root = Path(temporary_directory) / "dataset"
            shutil.copytree(DATASET_ROOT / "scenarios", dataset_root / "scenarios")
            path = dataset_root / "scenarios" / "S05.json"
            scenario = json.loads(path.read_text(encoding="utf-8"))
            scenario["scenario_id"] = "S01"
            path.write_text(json.dumps(scenario), encoding="utf-8")

            errors = validate_group(dataset_root)

        self.assertTrue(any("scenario_id" in error for error in errors), errors)

    def test_scenario_initial_facts_must_match(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            dataset_root = Path(temporary_directory) / "dataset"
            shutil.copytree(DATASET_ROOT / "scenarios", dataset_root / "scenarios")
            path = dataset_root / "scenarios" / "S05.json"
            scenario = json.loads(path.read_text(encoding="utf-8"))
            scenario["initial_facts"]["couriers"] = "dataset/other/couriers.csv"
            path.write_text(json.dumps(scenario), encoding="utf-8")

            errors = validate_group(dataset_root)

        self.assertTrue(any("initial_facts" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
