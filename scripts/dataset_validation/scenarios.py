import json
from pathlib import Path


EXPECTED_SCENARIOS = {"S01", "S05"}


def validate_group(dataset_root: Path) -> list[str]:
    """Check that S01 and S05 exist and share the same initial facts."""
    scenarios_dir = Path(dataset_root) / "scenarios"
    scenario_paths = sorted(scenarios_dir.glob("*.json"))
    expected_paths = {f"{scenario_id}.json" for scenario_id in EXPECTED_SCENARIOS}
    actual_paths = {path.name for path in scenario_paths}
    errors: list[str] = []

    if actual_paths != expected_paths:
        errors.append("exactly S01 and S05 scenarios are required")

    scenarios: dict[str, dict] = {}
    for path in scenario_paths:
        try:
            scenario = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        if not isinstance(scenario, dict):
            errors.append(f"{path}: expected scenario object")
            continue

        scenario_id = scenario.get("scenario_id")
        expected_id = path.stem
        if scenario_id != expected_id or scenario_id not in EXPECTED_SCENARIOS:
            errors.append(f"{path.name}: expected scenario_id {expected_id}")
            continue
        scenarios[scenario_id] = scenario

    if set(scenarios) == EXPECTED_SCENARIOS:
        if scenarios["S01"].get("initial_facts") != scenarios["S05"].get(
            "initial_facts"
        ):
            errors.append("scenario initial_facts must match")

    return errors
