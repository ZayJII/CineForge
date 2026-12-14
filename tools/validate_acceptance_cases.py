#!/usr/bin/env python3
"""Validate CineForge's canonical acceptance-case format and generated index.

This is a static documentation validator. It does not execute a host agent or
mark any acceptance case as passed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
INDEX_PATH = Path("tests/acceptance-case-index.json")
CASE_HEADING = re.compile(r"^### ([A-Z][A-Z0-9]*-\d+) — (.+?)\s*$")
FIELD_LINE = re.compile(
    r"^- \*\*(Evaluator|Input / scenario|Expected behavior|Prohibited behavior|Evidence to capture|Result vocabulary):\*\*\s*(.*)$"
)
REQUIRED_FIELDS = (
    "Evaluator", "Input / scenario", "Expected behavior",
    "Prohibited behavior", "Evidence to capture", "Result vocabulary",
)
ALLOWED_EVALUATORS = {"automated", "human", "hybrid"}
RESULT_VOCABULARY = "`PASS` | `FAIL` | `BLOCKED` | `NOT RUN`"


def parse_acceptance_cases(text: str, source: str = "<memory>") -> tuple[list[dict[str, str]], list[str]]:
    """Parse canonical level-three case headings and their six required fields."""
    lines = text.splitlines()
    errors: list[str] = []
    cases: list[dict[str, str]] = []

    if f"**Case schema:** `{SCHEMA_VERSION}`" not in text:
        errors.append(f"{source}: missing or unsupported case schema version")
    if "**Execution status:**" not in text:
        errors.append(f"{source}: missing execution-status declaration")

    i = 0
    while i < len(lines):
        match = CASE_HEADING.match(lines[i])
        if not match:
            i += 1
            continue

        case_id, title = match.groups()
        i += 1
        fields: dict[str, list[str]] = {}
        current: str | None = None

        while i < len(lines):
            if CASE_HEADING.match(lines[i]) or re.match(r"^#{1,2}\s+", lines[i]):
                break
            field_match = FIELD_LINE.match(lines[i])
            if field_match:
                current = field_match.group(1)
                if current in fields:
                    errors.append(f"{source}: {case_id} repeats field '{current}'")
                fields.setdefault(current, []).append(field_match.group(2))
            elif current and lines[i].startswith("  "):
                fields[current].append(lines[i][2:])
            elif current and not lines[i].strip():
                fields[current].append("")
            elif lines[i].strip():
                errors.append(f"{source}: {case_id} has unstructured text outside canonical fields")
            i += 1

        missing = [name for name in REQUIRED_FIELDS if name not in fields]
        if missing:
            errors.append(f"{source}: {case_id} missing fields: {', '.join(missing)}")

        parsed = {name: "\n".join(values).strip() for name, values in fields.items()}
        evaluator = parsed.get("Evaluator", "").strip("`")
        if evaluator not in ALLOWED_EVALUATORS:
            errors.append(f"{source}: {case_id} has invalid evaluator '{parsed.get('Evaluator', '')}'")

        for name in ("Input / scenario", "Expected behavior", "Prohibited behavior", "Evidence to capture"):
            if not parsed.get(name, "").strip():
                errors.append(f"{source}: {case_id} has empty field '{name}'")

        if parsed.get("Result vocabulary", "").rstrip(".") != RESULT_VOCABULARY:
            errors.append(f"{source}: {case_id} has unsupported result vocabulary")

        cases.append({"id": case_id, "title": title, "evaluator": evaluator})

    if not cases:
        errors.append(f"{source}: no canonical acceptance cases found")
    return cases, errors


def build_index(root: Path) -> tuple[dict[str, Any], list[str]]:
    skills_root = root / "skills"
    errors: list[str] = []
    skill_entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for test_file in sorted(skills_root.glob("**/tests/acceptance-cases.md")):
        skill_dir = test_file.parent.parent
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{test_file}: matching SKILL.md is missing")
            continue

        relative_test = test_file.relative_to(root).as_posix()
        relative_skill = skill_file.relative_to(root).as_posix()
        skill_text = skill_file.read_text(encoding="utf-8")
        name_match = re.search(r"^name:\s*([^\s]+)\s*$", skill_text, re.M)
        skill_name = name_match.group(1) if name_match else skill_dir.name
        if skill_name != skill_dir.name:
            errors.append(f"{relative_skill}: skill name does not match directory")

        cases, case_errors = parse_acceptance_cases(
            test_file.read_text(encoding="utf-8"), relative_test
        )
        errors.extend(case_errors)
        for case in cases:
            if case["id"] in seen_ids:
                errors.append(f"{relative_test}: duplicate global case ID {case['id']}")
            seen_ids.add(case["id"])

        skill_entries.append({
            "name": skill_name,
            "skill_file": relative_skill,
            "test_file": relative_test,
            "case_count": len(cases),
            "case_ids": [case["id"] for case in cases],
        })

    if not skill_entries:
        errors.append(f"no acceptance-case files found under {skills_root}")

    index = {
        "schema_version": SCHEMA_VERSION,
        "total_cases": sum(item["case_count"] for item in skill_entries),
        "skills": skill_entries,
    }
    return index, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="CineForge repository root")
    parser.add_argument("--write-index", action="store_true",
                        help="write/update tests/acceptance-case-index.json from the canonical case files")
    args = parser.parse_args()

    index, errors = build_index(args.root)
    if errors:
        for error in errors:
            print(f"FAIL {error}")
        print(f"Acceptance case validation failed with {len(errors)} issue(s).")
        return 1

    index_path = args.root / INDEX_PATH
    if args.write_index:
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"WROTE {INDEX_PATH} with {index['total_cases']} cases across {len(index['skills'])} skills.")
        return 0

    if not index_path.is_file():
        print(f"FAIL missing generated index: {INDEX_PATH}")
        print(f"Run: python tools/validate_acceptance_cases.py --write-index")
        return 1

    try:
        recorded = json.loads(index_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL cannot read {INDEX_PATH}: {exc}")
        return 1

    if recorded != index:
        print(f"FAIL {INDEX_PATH} is stale or does not match the canonical case files.")
        print("Run: python tools/validate_acceptance_cases.py --write-index")
        return 1

    print(f"PASS {len(index['skills'])} skill suites; {index['total_cases']} unique canonical case definitions.")
    print("Static definitions only; no case has been executed or passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
