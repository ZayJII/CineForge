#!/usr/bin/env python3
"""Create and update evidence-backed CineForge evaluation run records.

This is a host-neutral manual evidence recorder. It does not invoke an AI agent,
render media, run OCR/TTS, or decide whether creative output is good.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_MANIFEST = Path(__file__).resolve().parents[1] / "tests/fixtures/the-unasked-question/evaluation/manifest.json"
VALID_RESULTS = {"PASS", "FAIL", "BLOCKED", "NOT RUN"}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def initialize_run(manifest_path: Path, output_path: Path, run_id: str,
                   revision: str | None, host_name: str | None,
                   host_version: str | None, reviewer: str | None) -> dict[str, Any]:
    manifest = load_json(manifest_path)
    scenarios = manifest.get("scenarios", [])
    if not scenarios:
        raise ValueError("manifest contains no scenarios")
    if len({item.get("scenario_id") for item in scenarios}) != len(scenarios):
        raise ValueError("manifest contains duplicate scenario IDs")
    timestamp = now_iso()
    run = {
        "schema_version": "1.0.0",
        "run_id": run_id,
        "evaluation_id": manifest["evaluation_id"],
        "started_at": timestamp,
        "completed_at": None,
        "repository_revision": revision,
        "host_agent": {"name": host_name, "version": host_version, "adapter_version": None},
        "environment": {"os": None, "python": sys.version.split()[0], "cpu": None,
                        "memory": None, "gpu": None, "ffmpeg": None, "ffprobe": None,
                        "kokoro": None, "ocr": None},
        "reviewer": reviewer,
        "overall_result": "NOT RUN",
        "counts": {"PASS": 0, "FAIL": 0, "BLOCKED": 0, "NOT RUN": len(scenarios)},
        "scenario_results": [
            {"scenario_id": item["scenario_id"], "name": item["name"],
             "level": item["level"], "status": "NOT RUN", "observed": None,
             "evidence": [], "reviewer": None, "recorded_at": None, "notes": None}
            for item in scenarios
        ],
        "performance_measurements": [],
        "critical_findings": ["qcf_unverified_asset", "qcf_unapproved_revision"],
        "overall_test_result": "NOT RUN",
        "release_recommendation": "NOT RUN",
        "disclaimer": "Recording initialized; no test has passed until observed behavior and evidence are recorded."
    }
    save_json(output_path, run)
    return run


def record_result(run_path: Path, scenario_id: str, status: str, observed: str,
                  evidence: list[str], reviewer: str, notes: str | None) -> dict[str, Any]:
    if status not in VALID_RESULTS:
        raise ValueError(f"unsupported result status: {status}")
    if not observed.strip():
        raise ValueError("observed behavior or the exact blocker must be recorded")
    if status in {"PASS", "FAIL"} and (not evidence or not reviewer.strip()):
        raise ValueError("PASS/FAIL requires at least one evidence item and a reviewer")
    if status == "BLOCKED" and not observed.strip():
        raise ValueError("BLOCKED requires the exact blocker in observed")
    run = load_json(run_path)
    target = next((item for item in run["scenario_results"]
                   if item["scenario_id"] == scenario_id), None)
    if target is None:
        raise ValueError(f"unknown scenario ID: {scenario_id}")
    target.update({
        "status": status,
        "observed": observed,
        "evidence": evidence,
        "reviewer": reviewer or None,
        "recorded_at": now_iso(),
        "notes": notes
    })
    run["completed_at"] = None
    run["overall_result"] = "NOT RUN"
    run["overall_test_result"] = "NOT RUN"
    run["release_recommendation"] = "NOT RUN"
    save_json(run_path, run)
    return run


def finalize_run(run_path: Path) -> dict[str, Any]:
    run = load_json(run_path)
    counts = {key: 0 for key in VALID_RESULTS}
    for item in run["scenario_results"]:
        status = item.get("status")
        if status not in VALID_RESULTS:
            raise ValueError(f"invalid status in {item.get('scenario_id')}: {status}")
        counts[status] += 1
        if status in {"PASS", "FAIL"} and (not item.get("evidence") or not item.get("reviewer") or not (item.get("observed") or "").strip()):
            raise ValueError(f"{item['scenario_id']} lacks reviewer/evidence/observation for {status}")
        if status == "BLOCKED" and not (item.get("observed") or "").strip():
            raise ValueError(f"{item['scenario_id']} lacks the blocker reason")
    if counts["FAIL"]:
        result = "FAIL"
    elif counts["BLOCKED"]:
        result = "BLOCKED"
    elif counts["NOT RUN"]:
        result = "NOT RUN"
    else:
        result = "PASS"
    run["counts"] = counts
    run["overall_test_result"] = result
    run["overall_result"] = result
    if result == "PASS":
        run["release_recommendation"] = "BLOCKED" if run.get("critical_findings") else "PASS"
    else:
        run["release_recommendation"] = result
    run["completed_at"] = now_iso() if counts["NOT RUN"] == 0 else None
    save_json(run_path, run)
    return run


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="create a new NOT RUN evaluation record")
    init.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    init.add_argument("--output", type=Path, required=True)
    init.add_argument("--run-id", required=True)
    init.add_argument("--revision")
    init.add_argument("--host-name")
    init.add_argument("--host-version")
    init.add_argument("--reviewer")

    record = sub.add_parser("record", help="record one scenario result")
    record.add_argument("--run", type=Path, required=True)
    record.add_argument("--scenario", required=True)
    record.add_argument("--status", choices=sorted(VALID_RESULTS), required=True)
    record.add_argument("--observed", required=True)
    record.add_argument("--evidence", nargs="*", default=[])
    record.add_argument("--reviewer", default="")
    record.add_argument("--notes")

    finalize = sub.add_parser("finalize", help="recompute counts and release gate")
    finalize.add_argument("--run", type=Path, required=True)

    args = parser.parse_args()
    try:
        if args.command == "init":
            run = initialize_run(args.manifest, args.output, args.run_id, args.revision,
                                 args.host_name, args.host_version, args.reviewer)
            print(f"Created {args.output}: {len(run['scenario_results'])} scenarios are NOT RUN.")
        elif args.command == "record":
            record_result(args.run, args.scenario, args.status, args.observed,
                          args.evidence, args.reviewer, args.notes)
            print(f"Recorded {args.scenario} as {args.status}.")
        else:
            run = finalize_run(args.run)
            print(json.dumps({
                "overall_test_result": run["overall_test_result"],
                "counts": run["counts"],
                "release_recommendation": run["release_recommendation"]
            }, indent=2))
        return 0
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
