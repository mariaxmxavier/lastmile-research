import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[2]


class DatasetValidationIntegrationTests(unittest.TestCase):
    def test_current_dataset_has_no_validation_errors(self):
        self.assertEqual([], validate_dataset(ROOT / "dataset"))

    def test_destination_group_rules_run_through_root_validator(self):
        with tempfile.TemporaryDirectory() as temporary:
            dataset = Path(temporary) / "dataset"
            shutil.copytree(ROOT / "dataset", dataset)
            entrances = dataset / "destination-knowledge" / "entrances.csv"
            with entrances.open("a", encoding="utf-8", newline="") as stream:
                stream.write("ENT031,DST001,principal,synthetic\n")

            errors = validate_dataset(dataset)

        self.assertTrue(
            any("must have exactly one entrance" in error for error in errors),
            errors,
        )


if __name__ == "__main__":
    unittest.main()
