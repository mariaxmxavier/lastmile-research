import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[3]


class CourierActivityValidationRegressionTests(unittest.TestCase):
    def test_missing_delivery_courier_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "dataset"
            shutil.copytree(ROOT / "dataset", target)
            path = target / "courier-activity" / "deliveries.csv"
            text = path.read_text(encoding="utf-8-sig")
            path.write_text(text.replace("COU001", "UNKNOWN", 1), encoding="utf-8")
            errors = validate_dataset(target)
            self.assertTrue(any("courier_id" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
