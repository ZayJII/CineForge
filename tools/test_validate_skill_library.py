"""Unit tests for the static CineForge skill-library validator."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from validate_skill_library import (
    REQUIRED_SECTIONS,
    inspect_skill,
    normalize_heading,
    parse_frontmatter,
)


def skill_document(*, status: str = "review", omit_section: str | None = None) -> str:
    metadata = """---
name: sample-skill
version: 0.1.0
status: STATUS
category: quality
summary: A fixture skill for validator tests.
triggers:
  - test fixture
excludes:
  - production use
---""".replace("STATUS", status)
    sections = []
    for section in REQUIRED_SECTIONS:
        if section == omit_section:
            continue
        sections.append(f"## {section.title()}\nFixture content.")
    envelope = " ".join(f"`{field}`" for field in (
        "status", "summary", "artifacts_created_or_updated", "decisions",
        "assumptions", "findings", "next_skill_or_stage",
    ))
    return metadata + "\n\n" + "\n\n".join(sections) + "\n\n" + envelope + "\n"


class ParseFrontmatterTests(unittest.TestCase):
    def test_reads_scalar_metadata_and_accepts_list_fields(self) -> None:
        metadata, errors = parse_frontmatter(skill_document())
        self.assertEqual(errors, [])
        self.assertEqual(metadata["name"], "sample-skill")
        self.assertEqual(metadata["status"], "review")

    def test_rejects_missing_frontmatter(self) -> None:
        _, errors = parse_frontmatter("# Not a skill")
        self.assertIn("missing YAML frontmatter at file start", errors)

    def test_rejects_empty_required_scalar(self) -> None:
        text = skill_document().replace("summary: A fixture skill for validator tests.", "summary:")
        _, errors = parse_frontmatter(text)
        self.assertIn("metadata field is empty: summary", errors)

    def test_heading_normalization_ignores_numbering_and_punctuation(self) -> None:
        self.assertEqual(
            normalize_heading("5.1 Purpose & Boundaries"),
            "purpose boundaries",
        )


class InspectSkillTests(unittest.TestCase):
    def make_skill(self, root: Path, *, status: str = "review",
                   omit_section: str | None = None, with_case: bool = True) -> Path:
        skill_dir = root / "skills" / "quality" / "sample-skill"
        skill_dir.mkdir(parents=True)
        skill_file = skill_dir / "SKILL.md"
        skill_file.write_text(
            skill_document(status=status, omit_section=omit_section),
            encoding="utf-8",
        )
        if with_case:
            tests = skill_dir / "tests"
            tests.mkdir()
            (tests / "acceptance-cases.md").write_text(
                "# Acceptance cases\n\n## CASE-001 Basic fixture\nExpected: pass.\n",
                encoding="utf-8",
            )
        return skill_file

    def test_accepts_complete_review_skill(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_file = self.make_skill(root)
            self.assertEqual(inspect_skill(skill_file, root / "skills"), [
                "PASS skills/quality/sample-skill/SKILL.md"
            ])

    def test_rejects_invalid_status(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_file = self.make_skill(root, status="ready")
            results = inspect_skill(skill_file, root / "skills")
            self.assertTrue(any("invalid or missing status" in item for item in results))

    def test_rejects_missing_required_section(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_file = self.make_skill(root, omit_section="References")
            results = inspect_skill(skill_file, root / "skills")
            self.assertTrue(any("missing required section: references" in item for item in results))

    def test_rejects_missing_acceptance_file(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_file = self.make_skill(root, with_case=False)
            results = inspect_skill(skill_file, root / "skills")
            self.assertTrue(any("missing tests/acceptance-cases.md" in item for item in results))


if __name__ == "__main__":
    unittest.main()
