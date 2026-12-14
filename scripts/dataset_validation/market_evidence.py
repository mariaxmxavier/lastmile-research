"""Domain validation for sourced market evidence."""

from __future__ import annotations

import csv
from pathlib import Path


def validate_group(dataset_root: Path) -> list[str]:
    """Check market evidence attribution rules after generic validation."""
    evidence_path = dataset_root / "market-evidence" / "evidence.csv"
    errors: list[str] = []

    try:
        with evidence_path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if (
                    row.get("provenance") == "real_aggregate"
                    and row.get("platform", "").strip()
                    and "not app-specific" in row.get("scope", "").lower()
                ):
                    errors.append(
                        f"evidence.csv:{row.get('evidence_id')}: aggregate platform attribution must be blank"
                    )
    except OSError:
        # File availability belongs to the generic schema validator.
        return []

    return errors
