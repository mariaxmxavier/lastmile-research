import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts.dataset_validation.courier_activity import validate_group


class CourierActivityValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "courier-activity").mkdir()
        self._write_csv(
            "sessions.csv",
            ["session_id", "courier_id", "started_at", "ended_at"],
            [["SES001", "COU001", "2026-11-01T10:00:00", "2026-11-01T11:00:00"]],
        )
        self._write_csv(
            "deliveries.csv",
            [
                "delivery_id",
                "courier_id",
                "session_id",
                "started_at",
                "completed_at",
                "delivery_payment",
            ],
            [
                [
                    "DEL001",
                    "COU001",
                    "SES001",
                    "2026-11-01T10:10:00",
                    "2026-11-01T10:20:00",
                    "8.50",
                ]
            ],
        )
        self._write_csv(
            "rewards.csv",
            [
                "delivery_id",
                "rule_version",
                "eligible",
                "reward_tier",
                "reward_per_delivery",
            ],
            [["DEL001", "experimental-v1", "true", "silver", "0.50"]],
        )
        (self.root / "manifest.json").write_text(
            json.dumps(
                {
                    "experimental_reward_rules": {
                        "version": "experimental-v1",
                        "amount_brl": {"silver": "0.50"},
                    }
                }
            ),
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp.cleanup()

    def _write_csv(self, name, headers, rows):
        with (self.root / "courier-activity" / name).open(
            "w", newline="", encoding="utf-8"
        ) as stream:
            writer = csv.writer(stream)
            writer.writerow(headers)
            writer.writerows(rows)

    def test_valid_delivery_session_and_reward_have_no_errors(self):
        self.assertEqual([], validate_group(self.root))

    def test_invalid_delivery_and_reward_rules_are_reported(self):
        self._write_csv(
            "deliveries.csv",
            [
                "delivery_id",
                "courier_id",
                "session_id",
                "started_at",
                "completed_at",
                "delivery_payment",
            ],
            [
                [
                    "DEL001",
                    "COU002",
                    "SES001",
                    "2026-11-01T10:50:00",
                    "2026-11-01T11:10:00",
                    "-1",
                ]
            ],
        )
        self._write_csv(
            "rewards.csv",
            [
                "delivery_id",
                "rule_version",
                "eligible",
                "reward_tier",
                "reward_per_delivery",
            ],
            [["DEL999", "wrong-version", "false", "silver", "0.75"]],
        )

        self.assertEqual(
            [
                "deliveries.csv:2: timestamps outside owning session",
                "deliveries.csv:2: negative payment",
                "deliveries.csv:2: session courier mismatch",
                "rewards do not cover exactly the delivery IDs",
                "rewards.csv:2: synthetic functional reward expected eligible=true",
                "rewards.csv:2: amount does not match manifest tier rule",
                "rewards.csv:2: rule version mismatch",
            ],
            validate_group(self.root),
        )


if __name__ == "__main__":
    unittest.main()
