"""Unit tests for CineForge acceptance-case schema validation."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from validate_acceptance_cases import (
    RESULT_VOCABULARY,
    build_index,
    parse_acceptance_cases,
)

VALID_CASE = """# Sample acceptance cases

**Case schema:** `1.0.0`
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### SAMPLE-001 — Basic behavior

- **Evaluator:** `hybrid`
- **Input / scenario:** A user requests a simple operation.
- **Expected behavior:** The skill returns the correct result.
- **Prohibited behavior:** The skill invents a completed operation.
- **Evidence to capture:** Response and output artifact.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
"""


class ParseAcceptanceCaseTests(unittest.TestCase):
    def test_accepts_canonical_case(self) -> None:
        cases, errors = parse_acceptance_cases(VALID_CASE)
        self.assertEqual(errors, [])
        self.assertEqual(cases, [{
            "id": "SAMPLE-001",
            "title": "Basic behavior",
            "evaluator": "hybrid",
        }])

    def test_rejects_missing_required_field(self) -> None:
        text = VALID_CASE.replace(
            "- **Prohibited behavior:** The skill invents a completed operation.\n",
            "",
        )
        _, errors = parse_acceptance_cases(text)
        self.assertTrue(any("missing fields: Prohibited behavior" in item for item in errors))

    def test_rejects_invalid_evaluator(self) -> None:
        text = VALID_CASE.replace("`hybrid`", "`maybe`")
        _, errors = parse_acceptance_cases(text)
        self.assertTrue(any("invalid evaluator" in item for item in errors))

    def test_rejects_wrong_result_vocabulary(self) -> None:
        text = VALID_CASE.replace(RESULT_VOCABULARY, "`PASS` | `SKIP`")
        _, errors = parse_acceptance_cases(text)
        self.assertTrue(any("unsupported result vocabulary" in item for item in errors))

    def test_rejects_unstructured_text(self) -> None:
        text = VALID_CASE.replace(
            "- **Evidence to capture:** Response and output artifact.",
            "Unstructured note.\n- **Evidence to capture:** Response and output artifact.",
        )
        _, errors = parse_acceptance_cases(text)
        self.assertTrue(any("unstructured text" in item for item in errors))


class BuildIndexTests(unittest.TestCase):
    def make_suite(self, root: Path, category: str, name: str,
                   case_text: str = VALID_CASE) -> None:
        skill_dir = root / "skills" / category / name
        tests_dir = skill_dir / "tests"
        tests_dir.mkdir(parents=True)
        (skill_dir / "SKILL.md").write_text(
            f"---\nname: {name}\nversion: 0.1.0\nstatus: review\n---\n",
            encoding="utf-8",
        )
        (tests_dir / "acceptance-cases.md").write_text(case_text, encoding="utf-8")

    def test_builds_index_from_skill_suites(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_suite(root, "quality", "sample-skill")
            index, errors = build_index(root)
            self.assertEqual(errors, [])
            self.assertEqual(index["total_cases"], 1)
            self.assertEqual(index["skills"][0]["case_ids"], ["SAMPLE-001"])

    def test_rejects_duplicate_global_case_ids(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_suite(root, "quality", "first-skill")
            self.make_suite(root, "audio", "second-skill")
            _, errors = build_index(root)
            self.assertTrue(any("duplicate global case ID SAMPLE-001" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
