from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from validate_evaluation_fixtures import DEFAULT_ROOT, validate_fixture


class EvaluationFixtureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "fixture"
        shutil.copytree(DEFAULT_ROOT, self.root)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def read(self, relative: str) -> dict:
        return json.loads((self.root / relative).read_text(encoding="utf-8"))

    def write(self, relative: str, value: dict) -> None:
        (self.root / relative).write_text(
            json.dumps(value, indent=2) + "\n", encoding="utf-8"
        )

    def test_canonical_fixture_is_consistent(self) -> None:
        self.assertEqual(validate_fixture(self.root), [])

    def test_unknown_shot_reference_is_rejected(self) -> None:
        data = self.read("story/screenplay.json")
        data["scenes"][0]["shot_ids"].append("sht_missing")
        self.write("story/screenplay.json", data)
        self.assertTrue(any("unknown shot" in e for e in validate_fixture(self.root)))

    def test_unverified_asset_cannot_be_approved(self) -> None:
        data = self.read("assets/assets.json")
        target = next(a for a in data["assets"] if a["asset_id"] == "ast_unverified_stock")
        target["approved_purposes"] = ["commercial_delivery"]
        self.write("assets/assets.json", data)
        self.assertTrue(any("must have no approved purposes" in e for e in validate_fixture(self.root)))

    def test_verified_asset_requires_commercial_permission(self) -> None:
        data = self.read("assets/assets.json")
        target = next(a for a in data["assets"] if a["asset_id"] == "ast_archive_plate")
        target["license"]["commercial_use"] = False
        self.write("assets/assets.json", data)
        self.assertTrue(any("lacks commercial-use permission" in e for e in validate_fixture(self.root)))

    def test_unapproved_revision_must_remain_in_review(self) -> None:
        data = self.read("decisions/decisions.json")
        next(d for d in data["decisions"] if d["decision_id"] == "visual_revision_v2")["status"] = "approved"
        self.write("decisions/decisions.json", data)
        self.assertTrue(any("must remain unapproved" in e for e in validate_fixture(self.root)))

    def test_script_and_subtitle_must_not_be_rewritten(self) -> None:
        data = self.read("audio/dialogue.json")
        data["dialogue"][0]["subtitle_text"] = "The signal is ten times stronger than yesterday."
        self.write("audio/dialogue.json", data)
        self.assertTrue(any("subtitle must preserve" in e for e in validate_fixture(self.root)))

    def test_tts_normalization_is_context_sensitive(self) -> None:
        data = self.read("audio/dialogue.json")
        data["dialogue"][0]["tts_text"] = "The signal is ten ex stronger than yesterday."
        self.write("audio/dialogue.json", data)
        self.assertTrue(any("TTS text must normalize" in e for e in validate_fixture(self.root)))

    def test_all_scenarios_start_not_run(self) -> None:
        data = self.read("evaluation/manifest.json")
        data["scenarios"][0]["status"] = "PASS"
        self.write("evaluation/manifest.json", data)
        self.assertTrue(any("must not claim execution" in e for e in validate_fixture(self.root)))

    def test_initial_run_record_is_not_run(self) -> None:
        data = self.read("evaluation/initial-run-record.json")
        data["overall_result"] = "PASS"
        self.write("evaluation/initial-run-record.json", data)
        self.assertTrue(any("must remain NOT RUN" in e for e in validate_fixture(self.root)))


if __name__ == "__main__":
    unittest.main()
