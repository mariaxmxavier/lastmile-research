"""Validation rules for the AI Evaluation golden-case group."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def validate_group(dataset_root: Path) -> list[str]:
    """Check golden-case approval metadata and development/held-out leakage."""
    path = dataset_root / "ai-evaluation" / "cases.jsonl"
    errors: list[str] = []
    cases: list[dict[str, Any]] = []
    try:
        for number, line in enumerate(
            path.read_text(encoding="utf-8-sig").splitlines(), 1
        ):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{number}: invalid JSON: {exc.msg}")
                continue
            if not isinstance(value, dict):
                errors.append(f"{path.name}:{number}: expected object")
                continue
            cases.append(value)
    except OSError as exc:
        errors.append(f"{path}: {exc}")
        return errors

    split_ids = {
        split: {
            key: set()
            for key in ("destination_id", "episode_id", "generation_seed")
        }
        for split in ("development", "held_out")
    }
    for case in cases:
        split = case.get("split")
        if split in split_ids:
            for key in split_ids[split]:
                if case.get(key) is not None:
                    split_ids[split][key].add(case[key])
        if case.get("review_status") != "approved" or not case.get("reviewer"):
            errors.append(
                f"golden case {case.get('case_id')}: human approval and reviewer must be recorded"
            )

    for key in ("destination_id", "episode_id", "generation_seed"):
        if split_ids["development"][key] & split_ids["held_out"][key]:
            errors.append(f"golden split leakage in {key}")
    return errors
