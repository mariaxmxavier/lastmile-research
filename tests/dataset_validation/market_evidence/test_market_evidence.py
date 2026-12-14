import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.market_evidence import validate_group


class MarketEvidenceValidationTests(unittest.TestCase):
    def validate_evidence(self, row: str) -> list[str]:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            group = root / "market-evidence"
            group.mkdir()
            (group / "evidence.csv").write_text(
                "evidence_id,scope,platform,provenance\n" + row + "\n",
                encoding="utf-8",
            )
            return validate_group(root)

    def test_market_aggregate_cannot_be_attributed_to_a_platform(self):
        errors = self.validate_evidence(
            "EV001,market aggregate not app-specific,ifood,real_aggregate"
        )

        self.assertTrue(
            any("aggregate" in error and "platform" in error for error in errors),
            errors,
        )

    def test_unattributed_market_aggregate_is_valid(self):
        errors = self.validate_evidence(
            "EV001,market aggregate not app-specific,,real_aggregate"
        )

        self.assertEqual([], errors)

    def test_platform_specific_aggregate_can_name_its_platform(self):
        errors = self.validate_evidence("EV001,app-specific,ifood,real_aggregate")

        self.assertEqual([], errors)

    def test_missing_evidence_file_is_left_to_generic_validator(self):
        with tempfile.TemporaryDirectory() as temp:
            errors = validate_group(Path(temp))

        self.assertEqual([], errors)


if __name__ == "__main__":
    unittest.main()
