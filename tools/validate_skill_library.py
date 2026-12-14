#!/usr/bin/env python3
"""Static consistency checker for the CineForge skill library.

Uses only the Python standard library. It validates repository structure and
skill metadata; it does not execute AI behavior, media tools, or acceptance
cases, and it must never be treated as a runtime approval.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_METADATA = (
    "name", "version", "status", "category", "summary", "triggers", "excludes",
)
ALLOWED_STATUSES = {"draft", "review", "approved", "deprecated"}
REQUIRED_SECTIONS = (
    "purpose and boundaries",
    "when to use",
    "required context and inputs",
    "knowledge base",
    "workflow",
    "decision rules",
    "output contract",
    "quality standards",
    "failure handling and recovery",
    "examples",
    "references",
    "evaluation",
)
OUTPUT_FIELDS = (
    "status", "summary", "artifacts_created_or_updated", "decisions",
    "assumptions", "findings", "next_skill_or_stage",
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    if not text.startswith("---\n"):
        return {}, ["missing YAML frontmatter at file start"]
    end = text.find("\n---", 4)
    if end < 0:
        return {}, ["unterminated YAML frontmatter"]
    block = text[4:end]
    metadata: dict[str, str] = {}
    for line in block.splitlines():
        match = re.match(r"^([a-zA-Z_][\w-]*):\s*(.*?)\s*$", line)
        if match and match.group(1) not in {"triggers", "excludes"}:
            metadata[match.group(1)] = match.group(2).strip('"\'')
    for field in REQUIRED_METADATA:
        if not re.search(rf"^{re.escape(field)}:", block, re.M):
            errors.append(f"missing metadata field: {field}")
        elif field not in {"triggers", "excludes"} and not re.search(
            rf"^{re.escape(field)}:\s*\S", block, re.M
        ):
            errors.append(f"metadata field is empty: {field}")
    return metadata, errors


def normalize_heading(value: str) -> str:
    value = re.sub(r"^\d+(?:\.\d+)*[.)]?\s*", "", value)
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def inspect_skill(skill_file: Path, skills_root: Path) -> list[str]:
    rel = skill_file.relative_to(skills_root.parent).as_posix()
    text = skill_file.read_text(encoding="utf-8")
    metadata, errors = parse_frontmatter(text)

    name = metadata.get("name", "")
    if name and name != skill_file.parent.name:
        errors.append(f"name '{name}' does not match directory '{skill_file.parent.name}'")
    if metadata.get("status") not in ALLOWED_STATUSES:
        errors.append(f"invalid or missing status: {metadata.get('status', '(missing)')}")
    if metadata.get("version") and not re.fullmatch(r"\d+\.\d+\.\d+", metadata["version"]):
        errors.append(f"version is not semantic MAJOR.MINOR.PATCH: {metadata['version']}")

    headings = {
        normalize_heading(match.group(1))
        for match in re.finditer(r"^##\s+(.+?)\s*$", text, re.M)
    }
    for section in REQUIRED_SECTIONS:
        if normalize_heading(section) not in headings:
            errors.append(f"missing required section: {section}")

    for field in OUTPUT_FIELDS:
        if f"`{field}`" not in text:
            errors.append(f"output contract does not mention `{field}`")

    test_file = skill_file.parent / "tests" / "acceptance-cases.md"
    if not test_file.is_file():
        errors.append("missing tests/acceptance-cases.md")
    else:
        test_text = test_file.read_text(encoding="utf-8")
        if not test_text.strip():
            errors.append("acceptance-cases.md is empty")
        elif not re.search(r"^#{2,3}\s+[A-Z]{2,}-\d+\b", test_text, re.M):
            errors.append("no identifiable acceptance case headings found")

    if errors:
        return [f"FAIL {rel}: {item}" for item in errors]
    return [f"PASS {rel}"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="CineForge repository root (default: parent of tools/)")
    args = parser.parse_args()

    skills_root = args.root / "skills"
    if not skills_root.is_dir():
        print(f"ERROR: skills directory not found: {skills_root}", file=sys.stderr)
        return 2

    skill_files = sorted(skills_root.glob("**/SKILL.md"))
    if not skill_files:
        print("ERROR: no SKILL.md files found", file=sys.stderr)
        return 2

    results: list[str] = []
    for skill_file in skill_files:
        results.extend(inspect_skill(skill_file, skills_root))

    for result in results:
        print(result)

    failures = sum(line.startswith("FAIL ") for line in results)
    print(f"\nChecked {len(skill_files)} skills: {len(skill_files) - failures} passed, {failures} failed.")
    total_cases = 0
    for skill_file in skill_files:
        test_file = skill_file.parent / "tests" / "acceptance-cases.md"
        if test_file.is_file():
            test_text = test_file.read_text(encoding="utf-8")
            total_cases += len(re.findall(r"^#{2,3}\\s+[A-Z]{2,}-\\d+\\b", test_text, re.M))
    print(f"Found {total_cases} acceptance case definitions.")
    print("Static structure only; acceptance behavior and runtime integration remain untested.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
