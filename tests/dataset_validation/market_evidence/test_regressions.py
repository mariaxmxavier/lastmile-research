import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[3]


class MarketEvidenceValidationRegressionTests(unittest.TestCase):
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
