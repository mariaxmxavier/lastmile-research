import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.destination_knowledge import validate_group


class DestinationKnowledgeValidationTests(unittest.TestCase):
    def test_destination_with_two_entrances_violates_fixture_contract(self):
        """dataset/README.md §Destination knowledge says each has one entrance."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            group = root / "destination-knowledge"
            group.mkdir()
            (group / "destinations.csv").write_text(
                "destination_id,destination_type,provenance\n"
                "DST001,residential,synthetic\n",
                encoding="utf-8",
            )
            (group / "entrances.csv").write_text(
                "entrance_id,destination_id,entrance_label,provenance\n"
                "ENT001,DST001,principal,synthetic\n"
                "ENT002,DST001,principal,synthetic\n",
                encoding="utf-8",
            )

            errors = validate_group(root)

        self.assertTrue(any("exactly one entrance" in error for error in errors), errors)
