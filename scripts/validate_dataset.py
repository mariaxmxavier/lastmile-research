"""Deterministic validation for the LastMile files-only dataset."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path
from typing import Any

if __package__:
    from .dataset_validation.ai_evaluation import (
        validate_group as validate_ai_evaluation,
    )
    from .dataset_validation.courier_activity import (
        validate_group as validate_courier_activity,
    )
    from .dataset_validation.courier_reports import (
        validate_group as validate_courier_reports,
    )
    from .dataset_validation.destination_knowledge import (
        validate_group as validate_destination_knowledge,
    )
    from .dataset_validation.market_evidence import (
        validate_group as validate_market_evidence,
    )
    from .dataset_validation.scenarios import validate_group as validate_scenarios
else:
    from dataset_validation.ai_evaluation import (
        validate_group as validate_ai_evaluation,
    )
    from dataset_validation.courier_activity import (
        validate_group as validate_courier_activity,
    )
    from dataset_validation.courier_reports import (
        validate_group as validate_courier_reports,
    )
    from dataset_validation.destination_knowledge import (
        validate_group as validate_destination_knowledge,
    )
    from dataset_validation.market_evidence import (
        validate_group as validate_market_evidence,
    )
    from dataset_validation.scenarios import validate_group as validate_scenarios


def _jsonschema_errors(value: Any, schema: dict, path: str = "$ ") -> list[str]:
    errors: list[str] = []
    expected = schema.get("type")
    actual = (
        "object"
        if isinstance(value, dict)
        else (
            "array"
            if isinstance(value, list)
            else (
                "boolean"
                if isinstance(value, bool)
                else (
                    "integer"
                    if isinstance(value, int)
                    else (
                        "number"
                        if isinstance(value, (int, float))
                        else "string" if isinstance(value, str) else "null"
                    )
                )
            )
        )
    )
    if expected and actual not in (
        [expected] if isinstance(expected, str) else expected
    ):
        return [f"{path}: expected {expected}, got {actual}"]
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: value not in allowed values")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required property {key}")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value.keys() - props.keys():
                errors.append(f"{path}: unexpected property {key}")
        for key, sub in props.items():
            if key in value:
                errors.extend(_jsonschema_errors(value[key], sub, f"{path}.{key}"))
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            errors.extend(_jsonschema_errors(item, schema["items"], f"{path}[{i}]"))
    if isinstance(value, str) and len(value) < schema.get("minLength", 0):
        errors.append(f"{path}: shorter than minLength")
    if (
        isinstance(value, str)
        and "pattern" in schema
        and not re.search(schema["pattern"], value)
    ):
        errors.append(f"{path}: does not match pattern")
    if (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and value < schema.get("minimum", value)
    ):
        errors.append(f"{path}: below minimum")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{path}: fewer than minItems")
        if schema.get("uniqueItems") and len(
            {json.dumps(item, sort_keys=True) for item in value}
        ) != len(value):
            errors.append(f"{path}: items are not unique")
    if isinstance(value, dict) and len(value) < schema.get("minProperties", 0):
        errors.append(f"{path}: fewer than minProperties")
    return errors


def _load_json_lines(path: Path, errors: list[str]) -> list[dict]:
    records = []
    try:
        for number, line in enumerate(
            path.read_text(encoding="utf-8-sig").splitlines(), 1
        ):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
                if not isinstance(value, dict):
                    errors.append(f"{path.name}:{number}: expected object")
                else:
                    records.append(value)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{number}: invalid JSON: {exc.msg}")
    except OSError as exc:
        errors.append(f"{path}: {exc}")
    return records


def _load_csv(path: Path, schema: dict, errors: list[str]) -> list[dict]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = list(reader)
            headers = reader.fieldnames or []
    except (OSError, csv.Error) as exc:
        errors.append(f"{path}: {exc}")
        return []
    fields = schema.get("fields", [])
    expected_headers = [field["name"] for field in fields]
    if headers != expected_headers:
        errors.append(f"{path.name}: headers differ from schema")
    for row_num, row in enumerate(rows, 2):
        for field in fields:
            name, kind = field["name"], field.get("type", "string")
            raw = row.get(name)
            constraints = field.get("constraints", {})
            if raw in (None, ""):
                if constraints.get("required"):
                    errors.append(f"{path.name}:{row_num}: required {name} is blank")
                continue
            try:
                if kind == "integer":
                    int(raw)
                elif kind == "number":
                    float(raw)
                elif kind == "boolean":
                    if raw.lower() not in {"true", "false"}:
                        raise ValueError
                elif kind == "string" and not isinstance(raw, str):
                    raise ValueError
            except ValueError:
                errors.append(
                    f"{path.name}:{row_num}: invalid {kind} in {name}: {raw!r}"
                )
            if constraints.get("enum") and raw not in constraints["enum"]:
                errors.append(f"{path.name}:{row_num}: invalid {name} value {raw!r}")
    return rows


def validate_dataset(root: Path | str) -> list[str]:
    root = Path(root)
    errors: list[str] = []
    try:
        schema_doc = json.loads((root / "schemas.json").read_text(encoding="utf-8-sig"))
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"dataset metadata: {exc}"]

    tables = {}
    table_schemas = schema_doc.get("schemas", {})
    for relative, schema in table_schemas.items():
        tables[relative] = _load_csv(root / relative, schema, errors)
    for relative, schema in table_schemas.items():
        rows = tables[relative]
        primary = schema.get("primaryKey")
        if primary:
            values = [row.get(primary) for row in rows]
            if len(values) != len(set(values)):
                errors.append(f"{relative}: duplicate {primary}")
        for foreign in schema.get("foreignKeys", []):
            field = foreign.get("fields")
            ref = foreign.get("reference", {})
            target_key = ref.get("fields")
            target = tables.get(ref.get("resource"), [])
            valid = {row.get(target_key) for row in target}
            for i, row in enumerate(rows, 2):
                if row.get(field) not in valid:
                    errors.append(
                        f"{relative}:{i}: unresolved {field} {row.get(field)!r}"
                    )

    json_records = {}
    for relative, schema in schema_doc.get("json_schemas", {}).items():
        path = root / relative
        if relative.endswith(".jsonl"):
            records = _load_json_lines(path, errors)
            json_records[relative] = records
            for i, record in enumerate(records, 1):
                errors.extend(_jsonschema_errors(record, schema, f"{relative}:{i}"))
        else:
            try:
                record = json.loads(path.read_text(encoding="utf-8-sig"))
                json_records[relative] = [record]
                errors.extend(_jsonschema_errors(record, schema, relative))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{relative}: {exc}")

    counts = manifest.get("counts", {})
    count_map = {
        "sources": "market-evidence/sources.csv",
        "evidence": "market-evidence/evidence.csv",
        "couriers": "courier-activity/couriers.csv",
        "deliveries": "courier-activity/deliveries.csv",
        "sessions": "courier-activity/sessions.csv",
        "rewards": "courier-activity/rewards.csv",
        "platform_observations": "courier-activity/platform-observations.csv",
        "destinations": "destination-knowledge/destinations.csv",
        "entrances": "destination-knowledge/entrances.csv",
    }
    for key, table in count_map.items():
        if key in counts and len(tables.get(table, [])) != counts[key]:
            errors.append(f"manifest count mismatch for {key}")
    for key, relative in (
        ("report_facts", "courier-reports/facts.jsonl"),
        ("reports", "courier-reports/reports.jsonl"),
        ("golden_cases", "ai-evaluation/cases.jsonl"),
    ):
        if key in counts and len(json_records.get(relative, [])) != counts[key]:
            errors.append(f"manifest count mismatch for {key}")

    group_validators = (
        validate_market_evidence,
        validate_courier_activity,
        validate_destination_knowledge,
        validate_courier_reports,
        validate_ai_evaluation,
        validate_scenarios,
    )
    for validate_group in group_validators:
        try:
            errors.extend(validate_group(root))
        except Exception as exc:
            errors.append(f"{validate_group.__module__}: validation failed: {exc}")

    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]) if args else Path(__file__).resolve().parents[1] / "dataset"
    errors = validate_dataset(root)
    if errors:
        print("Dataset validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Dataset validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
