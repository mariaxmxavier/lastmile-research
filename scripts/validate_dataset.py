"""Deterministic validation for the LastMile files-only dataset."""

from __future__ import annotations

import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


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

    sessions = {
        r["session_id"]: r for r in tables.get("courier-activity/sessions.csv", [])
    }
    for row_num, delivery in enumerate(
        tables.get("courier-activity/deliveries.csv", []), 2
    ):
        try:
            session = sessions[delivery["session_id"]]
            start = datetime.fromisoformat(delivery["started_at"])
            end = datetime.fromisoformat(delivery["completed_at"])
            s_start = datetime.fromisoformat(session["started_at"])
            s_end = datetime.fromisoformat(session["ended_at"])
            if not (s_start <= start <= end <= s_end):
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
    rewards = tables.get("courier-activity/rewards.csv", [])
    deliveries = tables.get("courier-activity/deliveries.csv", [])
    if {r.get("delivery_id") for r in rewards} != {
        r.get("delivery_id") for r in deliveries
    }:
        errors.append("rewards do not cover exactly the delivery IDs")
    for i, reward in enumerate(rewards, 2):
        if reward.get("eligible", "").lower() != "true":
            errors.append(
                f"rewards.csv:{i}: synthetic functional reward expected eligible=true"
            )
        if reward.get("reward_per_delivery") != amounts.get(reward.get("reward_tier")):
            errors.append(f"rewards.csv:{i}: amount does not match manifest tier rule")
        if reward.get("rule_version") != rules.get("version"):
            errors.append(f"rewards.csv:{i}: rule version mismatch")

    facts = {
        r.get("fact_id"): r for r in json_records.get("courier-reports/facts.jsonl", [])
    }
    deliveries_by_id = {r["delivery_id"]: r for r in deliveries}
    for i, report in enumerate(
        json_records.get("courier-reports/reports.jsonl", []), 1
    ):
        for fact_id in report.get("fact_ids", []):
            fact = facts.get(fact_id)
            if not fact:
                errors.append(f"reports.jsonl:{i}: missing fact {fact_id}")
                continue
            if report.get("episode_id") != fact.get("episode_id"):
                errors.append(f"reports.jsonl:{i}: episode differs from fact")
            delivery = deliveries_by_id.get(fact.get("episode_id"))
            if delivery and (
                fact.get("courier_id") != delivery.get("courier_id")
                or fact.get("destination_id") != delivery.get("destination_id")
            ):
                errors.append(f"reports.jsonl:{i}: fact disagrees with linked delivery")
            if report.get("text") != fact.get("claim"):
                errors.append(
                    f"reports.jsonl:{i}: report text differs from exact expected claim"
                )

    for row in tables.get("market-evidence/evidence.csv", []):
        if (
            row.get("provenance") == "real_aggregate"
            and not row.get("platform", "").strip()
        ):
            continue
        if (
            row.get("provenance") == "real_aggregate"
            and row.get("scope", "").lower().find("not app-specific") >= 0
        ):
            errors.append(
                f"evidence.csv:{row.get('evidence_id')}: aggregate platform attribution must be blank"
            )

    scenarios = json_records.get("scenarios/S01.json", []) + json_records.get(
        "scenarios/S05.json", []
    )
    if len(scenarios) != 2 or {s.get("scenario_id") for s in scenarios} != {
        "S01",
        "S05",
    }:
        errors.append("exactly S01 and S05 scenarios are required")
    elif scenarios[0].get("initial_facts") != scenarios[1].get("initial_facts"):
        errors.append("scenario initial_facts must match")

    cases = json_records.get("ai-evaluation/cases.jsonl", [])
    split_ids = {
        split: {
            key: set() for key in ("destination_id", "episode_id", "generation_seed")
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

    sensitive_patterns = [
        r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
        r"\b\d{10,11}\b",
        r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
        r"https?://",
    ]
    for relative in ("courier-reports/facts.jsonl", "courier-reports/reports.jsonl"):
        for i, record in enumerate(json_records.get(relative, []), 1):
            text_value = json.dumps(record, ensure_ascii=False)
            if any(re.search(pattern, text_value) for pattern in sensitive_patterns):
                errors.append(f"{relative}:{i}: possible personal/contact/access data")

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
