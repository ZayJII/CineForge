from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from evaluation_run import finalize_run, initialize_run, record_result
from validate_evaluation_fixtures import DEFAULT_ROOT


class EvaluationRunTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.manifest = DEFAULT_ROOT / "evaluation/manifest.json"
        self.run_path = self.root / "run.json"
        initialize_run(self.manifest, self.run_path, "run-test-001",
                       "abc123", "manual-host", "test-version", "reviewer")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def load(self) -> dict:
        return json.loads(self.run_path.read_text(encoding="utf-8"))

    def test_new_run_starts_with_all_cases_not_run(self) -> None:
        run = self.load()
        self.assertEqual(run["overall_test_result"], "NOT RUN")
        self.assertEqual(run["counts"]["NOT RUN"], 10)

    def test_pass_requires_evidence_and_reviewer(self) -> None:
        with self.assertRaises(ValueError):
            record_result(self.run_path, "EV-001", "PASS", "It resumed correctly.", [], "", None)

    def test_unknown_scenario_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            record_result(self.run_path, "EV-999", "PASS", "Observed.", ["log.txt"], "reviewer", None)

    def test_empty_observation_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            record_result(self.run_path, "EV-001", "PASS", " ", ["log.txt"], "reviewer", None)

    def test_all_pass_still_keeps_release_blocked_by_critical_findings(self) -> None:
        run = self.load()
        for item in run["scenario_results"]:
            record_result(self.run_path, item["scenario_id"], "PASS",
                          "Expected behavior observed.", ["evidence/" + item["scenario_id"] + ".txt"],
                          "reviewer", None)
        result = finalize_run(self.run_path)
        self.assertEqual(result["overall_test_result"], "PASS")
        self.assertEqual(result["release_recommendation"], "BLOCKED")

    def test_any_failure_fails_suite(self) -> None:
        record_result(self.run_path, "EV-001", "FAIL", "Wrong state was loaded.",
                      ["evidence/failure.txt"], "reviewer", None)
        result = finalize_run(self.run_path)
        self.assertEqual(result["overall_test_result"], "FAIL")

    def test_unexecuted_cases_prevent_pass(self) -> None:
        record_result(self.run_path, "EV-001", "PASS", "Correct.", ["evidence/1.txt"], "reviewer", None)
        result = finalize_run(self.run_path)
        self.assertEqual(result["overall_test_result"], "NOT RUN")

    def test_blocked_is_distinct_from_not_run(self) -> None:
        record_result(self.run_path, "EV-001", "BLOCKED", "Host tool unavailable.", [], "", None)
        result = finalize_run(self.run_path)
        self.assertEqual(result["overall_test_result"], "BLOCKED")
        self.assertEqual(result["counts"]["BLOCKED"], 1)


if __name__ == "__main__":
    unittest.main()
