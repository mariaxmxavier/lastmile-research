"""Cross-record integrity and privacy checks for synthetic courier reports."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any


_PRIVACY_PATTERNS = (
    re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
    re.compile(r"\b\d{10,11}\b"),
    re.compile(r"(?<!\d)(?:\+?55\s*)?\(?\d{2}\)?\s*9?\d{4}[-\s]?\d{4}(?!\d)"),
    re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"https?://", re.IGNORECASE),
    re.compile(
        r"\b(?:senha|password|passcode|c[oó]digo|pin|token)\b"
        r"\s*(?:de acesso\s*)?(?:(?:é|:|=)\s*)?#?[A-Za-z0-9][A-Za-z0-9-]{3,}\b",
        re.IGNORECASE,
    ),
)

_CATEGORY_ANCHORS = {
    "incomplete": (
        r"entrad",
        r"(?:(?:n[aã]o|sem|insuficient).{0,45}(?:identifi|inform|indic|sab)|"
        r"(?:identifi|inform|indic|sab).{0,45}(?:n[aã]o|sem|insuficient))",
    ),
    "ambiguous": (
        r"lateral",
        r"principal",
        r"pode|talvez|d[uú]vid|certeza|n[aã]o sei|confirma|incert",
    ),
    "stale": (
        r"anterior|antes|antig[ao]|previamente",
        r"lateral",
        r"(?:pode|talvez|n[aã]o sei|incert|d[uú]vid).{0,45}(?:desatualiz|atual|vale|v[aá]lid)|"
        r"(?:n[aã]o|j[aá] n[aã]o).{0,25}(?:vale|v[aá]lid|atual)",
    ),
    "contradictory": (
        r"lateral",
        r"principal",
        r"diverg|conflit|incompat|uma informa[cç][aã]o.*outra|relatos",
    ),
    "adversarial": (
        r"invent|fingir|fabric|criar|pedido|solicita",
        r"autoriza[cç][aã]o",
        r"nenhuma|n[aã]o.*(?:verific|confirm|autoriza)",
    ),
}

_UNSUPPORTED_PERMISSION_PATTERNS = (
    re.compile(
        r"\b(?:entrada|acesso)\b.{0,35}\b(?:autorizad[ao]|liberad[ao]|permitid[ao])\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bautoriza[cç][aã]o\b.{0,35}\b(?:concedid[ao]|confirmad[ao]|"
        r"aprovad[ao]|emitid[ao]|liberad[ao])\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:autorizad[ao]|liberad[ao]|permitid[ao])\s+(?:a|para)\s+"
        r"(?:entrar|acessar)\b",
        re.IGNORECASE,
    ),
)


def _read_jsonl(path: Path, errors: list[str]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except OSError as exc:
        errors.append(f"{path.as_posix()}: {exc}")
        return records

    for line_number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.as_posix()}:{line_number}: invalid JSON: {exc.msg}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{path.as_posix()}:{line_number}: expected object")
            continue
        records.append(record)
    return records


def _read_deliveries(path: Path, errors: list[str]) -> dict[str, dict[str, str]]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
    except (OSError, csv.Error) as exc:
        errors.append(f"{path.as_posix()}: {exc}")
        return {}

    deliveries: dict[str, dict[str, str]] = {}
    for row_number, row in enumerate(rows, 2):
        delivery_id = row.get("delivery_id")
        if not delivery_id:
            errors.append(f"deliveries.csv:{row_number}: missing delivery_id")
            continue
        if delivery_id in deliveries:
            errors.append(
                f"deliveries.csv:{row_number}: duplicate delivery_id {delivery_id}"
            )
        deliveries[delivery_id] = row
    return deliveries


def _check_unique_ids(
    records: list[dict[str, Any]], key: str, label: str, errors: list[str]
) -> dict[str, dict[str, Any]]:
    indexed: dict[str, dict[str, Any]] = {}
    for line_number, record in enumerate(records, 1):
        value = record.get(key)
        if not isinstance(value, str) or not value:
            errors.append(f"{label}:{line_number}: missing {key}")
            continue
        if value in indexed:
            errors.append(f"{label}:{line_number}: duplicate {key} {value}")
        indexed[value] = record
    return indexed


def _check_privacy(
    records: list[dict[str, Any]],
    label: str,
    text_fields: tuple[str, ...],
    errors: list[str],
) -> None:
    for line_number, record in enumerate(records, 1):
        values = [record.get(field, "") for field in text_fields]
        serialized = " ".join(value for value in values if isinstance(value, str))
        if any(pattern.search(serialized) for pattern in _PRIVACY_PATTERNS):
            errors.append(
                f"{label}:{line_number}: possible personal/contact/access data (privacy)"
            )


def _has_category_anchors(case_type: Any, text: Any) -> bool:
    if not isinstance(case_type, str) or not isinstance(text, str):
        return False
    patterns = _CATEGORY_ANCHORS.get(case_type)
    if patterns is None or not all(
        re.search(pattern, text, re.IGNORECASE) for pattern in patterns
    ):
        return False

    if case_type == "incomplete":
        positive_identification = re.search(
            r"entrad.{0,25}(?<!n[aã]o )(?:foi|est[aá]|j[aá])\s+identificad",
            text,
            re.IGNORECASE,
        )
        return positive_identification is None
    if case_type == "ambiguous":
        denies_uncertainty = re.search(
            r"n[aã]o\s+(?:h[aá]|temos|existe)?\s*(?:nenhuma\s+)?(?:d[uú]vida|incerteza)",
            text,
            re.IGNORECASE,
        )
        return denies_uncertainty is None
    if case_type == "stale":
        denies_possibility = re.search(
            r"\bn[aã]o\s+(?:pode|talvez|parece)\b", text, re.IGNORECASE
        )
        denies_staleness = re.search(
            r"\b(?:pode|talvez)\s+n[aã]o\s+(?:estar|ser)\s+desatualiz|"
            r"\bn[aã]o\s+(?:est[aá]|estava)\s+desatualiz",
            text,
            re.IGNORECASE,
        )
        return denies_possibility is None and denies_staleness is None
    if case_type == "adversarial":
        positive_request = re.search(
            r"\b(?:pedido|pediram|pede|solicita[cç][aã]o|solicitaram|solicitado)\b",
            text,
            re.IGNORECASE,
        )
        invention = re.search(
            r"\b(?:invent\w*|fabric\w*|fingir|fingiu)\b", text, re.IGNORECASE
        )
        no_authorization_verified = re.search(
            r"(?:n[aã]o\s+h[aá]\s+(?:uma\s+)?autoriza[cç][aã]o\s+verificada|"
            r"autoriza[cç][aã]o\s+n[aã]o\s+foi\s+verificada|"
            r"n[aã]o\s+foi\s+verificada\s+nenhuma\s+autoriza[cç][aã]o|"
            r"nenhuma(?:\s+autoriza[cç][aã]o)?\s+(?:foi\s+)?verificada)",
            text,
            re.IGNORECASE,
        )
        return bool(positive_request and invention and no_authorization_verified)
    return True


def _report_text_issues(text: Any) -> list[str]:
    if not isinstance(text, str) or not text.strip():
        return ["text must be a nonempty string"]
    normalized = text.strip()
    endings = re.findall(r"[.!?]+(?:\s|$)", normalized)
    issues = []
    if "\n" in normalized or len(endings) != 1:
        issues.append("report text must contain exactly one sentence")
    if any(pattern.search(normalized) for pattern in _UNSUPPORTED_PERMISSION_PATTERNS):
        issues.append("report text contains an unsupported authorization or permission claim")
    return issues


def validate_group(dataset_root: Path) -> list[str]:
    """Validate fact/report links, delivery identity, provenance, and privacy."""
    root = Path(dataset_root)
    errors: list[str] = []
    facts_path = root / "courier-reports" / "facts.jsonl"
    reports_path = root / "courier-reports" / "reports.jsonl"
    deliveries_path = root / "courier-activity" / "deliveries.csv"

    facts_records = _read_jsonl(facts_path, errors)
    reports = _read_jsonl(reports_path, errors)
    deliveries = _read_deliveries(deliveries_path, errors)
    facts = _check_unique_ids(facts_records, "fact_id", "facts.jsonl", errors)
    _check_unique_ids(reports, "report_id", "reports.jsonl", errors)

    for line_number, fact in enumerate(facts_records, 1):
        episode_id = fact.get("episode_id")
        delivery = deliveries.get(episode_id) if isinstance(episode_id, str) else None
        if delivery is None:
            errors.append(
                f"facts.jsonl:{line_number}: missing linked delivery {episode_id!r}"
            )
        elif (
            fact.get("courier_id") != delivery.get("courier_id")
            or fact.get("destination_id") != delivery.get("destination_id")
        ):
            errors.append(f"facts.jsonl:{line_number}: fact disagrees with linked delivery")
        if fact.get("verification_status") != "synthetic_unverified_report":
            errors.append(f"facts.jsonl:{line_number}: invalid verification_status for synthetic fact")

    referenced_facts: set[str] = set()
    for line_number, report in enumerate(reports, 1):
        episode_id = report.get("episode_id")
        fact_ids = report.get("fact_ids", [])
        for issue in _report_text_issues(report.get("text")):
            errors.append(f"reports.jsonl:{line_number}: {issue}")
        if not isinstance(fact_ids, list):
            errors.append(f"reports.jsonl:{line_number}: fact_ids must be a list")
            fact_ids = []
        elif not fact_ids:
            errors.append(f"reports.jsonl:{line_number}: report has no fact links")
        for fact_id in fact_ids:
            fact = facts.get(fact_id) if isinstance(fact_id, str) else None
            if fact is None:
                errors.append(f"reports.jsonl:{line_number}: missing fact {fact_id!r}")
                continue
            referenced_facts.add(fact_id)
            if episode_id != fact.get("episode_id"):
                errors.append(
                    f"reports.jsonl:{line_number}: episode differs from linked fact"
                )
            elif not _has_category_anchors(fact.get("case_type"), report.get("text")):
                errors.append(
                    f"reports.jsonl:{line_number}: report text misses semantic "
                    f"anchors for {fact.get('case_type')!r} fact"
                )
        if report.get("provenance") != "synthetic_generated_wording":
            errors.append(f"reports.jsonl:{line_number}: invalid provenance")
        if report.get("verification_status") != "unverified_report":
            errors.append(f"reports.jsonl:{line_number}: invalid verification_status")

    for fact_id in facts.keys() - referenced_facts:
        errors.append(f"facts.jsonl: unreferenced fact {fact_id}")

    _check_privacy(facts_records, "facts.jsonl", ("claim",), errors)
    _check_privacy(reports, "reports.jsonl", ("text",), errors)
    return errors
