"""Validation for the synthetic destination-knowledge dataset fixture.

``dataset/README.md`` under “Destination knowledge” specifies that each
fictional destination has one entrance. This is a fixture contract, not a
universal rule for real destinations.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


def validate_group(dataset_root: Path) -> list[str]:
    """Check the one-entrance-per-destination fixture contract."""
    group_root = dataset_root / "destination-knowledge"
    try:
        with (group_root / "destinations.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            destinations = list(csv.DictReader(stream))
        with (group_root / "entrances.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            entrances = list(csv.DictReader(stream))
    except (OSError, csv.Error):
        # The shared schema validator reports missing or unreadable CSV files.
        return []

    entrance_counts = Counter(row.get("destination_id") for row in entrances)
    errors = []
    for row_number, destination in enumerate(destinations, start=2):
        destination_id = destination.get("destination_id")
        count = entrance_counts[destination_id]
        if count != 1:
            errors.append(
                f"destinations.csv:{row_number}: destination {destination_id!r} "
                f"must have exactly one entrance (found {count})"
            )
    return errors
