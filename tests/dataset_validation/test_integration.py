import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[2]


class DatasetValidationIntegrationTests(unittest.TestCase):
    def test_current_dataset_has_no_validation_errors(self):
        self.assertEqual([], validate_dataset(ROOT / "dataset"))


if __name__ == "__main__":
    unittest.main()
