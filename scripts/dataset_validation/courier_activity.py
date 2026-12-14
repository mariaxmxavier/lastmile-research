"""Business checks for courier activity records."""

from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path


def _read_csv(path: Path, errors: list[str]) -> list[dict[str, str]]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))
    except (OSError, csv.Error) as exc:
        errors.append(f"{path}: {exc}")
        return []


def validate_group(dataset_root: Path) -> list[str]:
    """Return cross-record activity validation errors for a dataset directory."""
    activity_root = dataset_root / "courier-activity"
    errors: list[str] = []
    try:
        manifest = json.loads(
            (dataset_root / "manifest.json").read_text(encoding="utf-8-sig")
        )
    except (OSError, json.JSONDecodeError) as exc:
        return [f"dataset metadata: {exc}"]

    sessions = _read_csv(activity_root / "sessions.csv", errors)
    deliveries = _read_csv(activity_root / "deliveries.csv", errors)
    rewards = _read_csv(activity_root / "rewards.csv", errors)

    sessions_by_id = {
        row["session_id"]: row for row in sessions if "session_id" in row
    }
    for row_num, delivery in enumerate(deliveries, 2):
        try:
            session = sessions_by_id[delivery["session_id"]]
            start = datetime.fromisoformat(delivery["started_at"])
            end = datetime.fromisoformat(delivery["completed_at"])
            session_start = datetime.fromisoformat(session["started_at"])
            session_end = datetime.fromisoformat(session["ended_at"])
            if not (session_start <= start <= end <= session_end):
                errors.append(
                    f"deliveries.csv:{row_num}: timestamps outside owning session"
                )
            if float(delivery["delivery_payment"]) < 0:
                errors.append(f"deliveries.csv:{row_num}: negative payment")
            if session["courier_id"] != delivery["courier_id"]:
                errors.append(f"deliveries.csv:{row_num}: session courier mismatch")
        except (KeyError, ValueError) as exc:
            errors.append(f"deliveries.csv:{row_num}: invalid time or session: {exc}")

    rules = manifest.get("experimental_reward_rules", {})
    amounts = rules.get("amount_brl", {})
    if {row.get("delivery_id") for row in rewards} != {
        row.get("delivery_id") for row in deliveries
    }:
        errors.append("rewards do not cover exactly the delivery IDs")
    for row_num, reward in enumerate(rewards, 2):
        if reward.get("eligible", "").lower() != "true":
            errors.append(
                f"rewards.csv:{row_num}: synthetic functional reward expected eligible=true"
            )
        if reward.get("reward_per_delivery") != amounts.get(reward.get("reward_tier")):
            errors.append(
                f"rewards.csv:{row_num}: amount does not match manifest tier rule"
            )
        if reward.get("rule_version") != rules.get("version"):
            errors.append(f"rewards.csv:{row_num}: rule version mismatch")

    return errors
