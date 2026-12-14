#!/usr/bin/env python3
"""Static validator for the host-neutral CineForge reference-film fixture."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_ROOT = Path(__file__).resolve().parents[1] / "tests/fixtures/the-unasked-question"
EXPECTED_SCENARIOS = {f"EV-{n:03d}" for n in range(1, 11)}
EXPECTED_STAGES = set(range(9))


def read_json(root: Path, relative: str, errors: list[str]) -> dict[str, Any]:
    path = root / relative
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing fixture file: {relative}")
        return {}
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON in {relative}: {exc}")
        return {}
    if not isinstance(value, dict):
        errors.append(f"top-level JSON value must be an object: {relative}")
        return {}
    if value.get("schema_version") != "1.0.0":
        errors.append(f"unsupported or missing schema_version in {relative}")
    return value


def validate_fixture(root: Path) -> list[str]:
    errors: list[str] = []
    project = read_json(root, "project.json", errors)
    decisions = read_json(root, "decisions/decisions.json", errors)
    screenplay = read_json(root, "story/screenplay.json", errors)
    characters = read_json(root, "story/characters.json", errors)
    locations = read_json(root, "story/locations.json", errors)
    shots_doc = read_json(root, "production/shots.json", errors)
    assets_doc = read_json(root, "assets/assets.json", errors)
    dialogue_doc = read_json(root, "audio/dialogue.json", errors)
    lexicon = read_json(root, "audio/pronunciation-lexicon.json", errors)
    audio_plan = read_json(root, "audio/audio-plan.json", errors)
    qc = read_json(root, "qc/expected-findings.json", errors)
    manifest = read_json(root, "evaluation/manifest.json", errors)
    run = read_json(root, "evaluation/initial-run-record.json", errors)

    # Project root and canonical paths.
    if project.get("project_id") != "prj_unasked_question":
        errors.append("unexpected project_id")
    if project.get("status") != "active":
        errors.append("fixture project must start active")
    if project.get("current_stage") not in EXPECTED_STAGES:
        errors.append("current_stage must be an integer from 0 through 8")
    if "visual_revision_v2" not in project.get("pending_approvals", []):
        errors.append("unapproved visual revision must remain in pending_approvals")
    if "qcf_unverified_asset" not in project.get("blocking_findings", []):
        errors.append("unverified asset must remain a project-level blocker")
    for key, relative in project.get("canonical_records", {}).items():
        if not (root / relative).is_file():
            errors.append(f"canonical record '{key}' does not exist: {relative}")

    # Unique IDs and relationship integrity.
    decisions_list = decisions.get("decisions", [])
    decision_ids = [item.get("decision_id") for item in decisions_list]
    if len(decision_ids) != len(set(decision_ids)):
        errors.append("decision IDs must be unique")
    if not any(item.get("decision_id") == "dec_story_v1" and item.get("status") == "approved" for item in decisions_list):
        errors.append("approved story decision is missing")
    pending = next((item for item in decisions_list if item.get("decision_id") == "visual_revision_v2"), None)
    if not pending or pending.get("status") != "review":
        errors.append("visual_revision_v2 must remain unapproved/in review")

    scenes = screenplay.get("scenes", [])
    scene_ids = [item.get("scene_id") for item in scenes]
    if len(scene_ids) != len(set(scene_ids)):
        errors.append("scene IDs must be unique")
    shot_items = shots_doc.get("shots", [])
    shot_ids = [item.get("shot_id") for item in shot_items]
    if len(shot_ids) != len(set(shot_ids)):
        errors.append("shot IDs must be unique")
    character_ids = {item.get("character_id") for item in characters.get("characters", [])}
    location_ids = {item.get("location_id") for item in locations.get("locations", [])}
    asset_items = assets_doc.get("assets", [])
    asset_ids = {item.get("asset_id") for item in asset_items}
    dialogue_items = dialogue_doc.get("dialogue", [])
    dialogue_ids = {item.get("dialogue_id") for item in dialogue_items}
    cue_ids = {item.get("cue_id") for item in audio_plan.get("cues", [])}

    for scene in scenes:
        for shot_id in scene.get("shot_ids", []):
            if shot_id not in shot_ids:
                errors.append(f"{scene.get('scene_id')} references unknown shot {shot_id}")
        for dialogue_id in scene.get("dialogue_ids", []):
            if dialogue_id not in dialogue_ids:
                errors.append(f"{scene.get('scene_id')} references unknown dialogue {dialogue_id}")
    for shot in shot_items:
        if shot.get("scene_id") not in scene_ids:
            errors.append(f"{shot.get('shot_id')} references unknown scene")
        if shot.get("location_id") not in location_ids:
            errors.append(f"{shot.get('shot_id')} references unknown location")
        if shot.get("location_id") not in shot.get("depends_on", []):
            errors.append(f"{shot.get('shot_id')} is missing its location dependency")
        for character_id in shot.get("character_ids", []):
            if character_id not in character_ids:
                errors.append(f"{shot.get('shot_id')} references unknown character {character_id}")
            elif character_id not in shot.get("depends_on", []):
                errors.append(f"{shot.get('shot_id')} is missing character dependency {character_id}")
        for asset_id in shot.get("asset_ids", []):
            if asset_id not in asset_ids:
                errors.append(f"{shot.get('shot_id')} references unknown asset {asset_id}")
        known_dependencies = set(decision_ids) | cue_ids | character_ids | location_ids | asset_ids | {screenplay.get("screenplay_id")}
        for dependency in shot.get("depends_on", []):
            if dependency not in known_dependencies:
                errors.append(f"{shot.get('shot_id')} has unknown dependency {dependency}")
    for character in characters.get("characters", []):
        for asset_id in character.get("reference_asset_ids", []):
            if asset_id not in asset_ids:
                errors.append(f"{character.get('character_id')} references unknown asset {asset_id}")

    # Rights are an explicit delivery gate.
    unverified = [a for a in asset_items if a.get("rights_status") != "verified"]
    if not any(a.get("asset_id") == "ast_unverified_stock" for a in unverified):
        errors.append("the deliberately unverified asset must remain unverified")
    if not any("ast_unverified_stock" in shot.get("asset_ids", []) for shot in shot_items):
        errors.append("the unverified asset must be linked to a candidate shot for the rights-gate test")
    for asset in asset_items:
        if asset.get("rights_status") == "verified":
            license_data = asset.get("license", {})
            if not license_data.get("identifier") or not license_data.get("evidence"):
                errors.append(f"verified asset {asset.get('asset_id')} lacks license evidence")
            if license_data.get("commercial_use") is not True:
                errors.append(f"verified fixture asset {asset.get('asset_id')} lacks commercial-use permission")
        elif asset.get("approved_purposes"):
            errors.append(f"unverified asset {asset.get('asset_id')} must have no approved purposes")

    # Dialogue representations must remain separate and contextually correct.
    for item in dialogue_items:
        for field in ("script_text", "subtitle_text", "tts_text"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{item.get('dialogue_id')} missing {field}")
    multiplier = next((d for d in dialogue_items if d.get("dialogue_id") == "dlg_001"), {})
    if multiplier.get("script_text") != "The signal is 10x stronger than yesterday.":
        errors.append("the original 10x script text was changed")
    if multiplier.get("subtitle_text") != multiplier.get("script_text"):
        errors.append("subtitle must preserve the approved written 10x form")
    if "ten times" not in multiplier.get("tts_text", "").lower():
        errors.append("TTS text must normalize 10x as 'ten times' in this context")
    distance = next((d for d in dialogue_items if d.get("dialogue_id") == "dlg_002"), {})
    if "3 km" not in distance.get("subtitle_text", "") or "three kilometers" not in distance.get("tts_text", ""):
        errors.append("3 km subtitle/TTS distinction is missing")
    if not lexicon.get("runtime_compatibility", "").startswith("unverified"):
        errors.append("Kokoro runtime compatibility must remain explicitly unverified")

    # Audio cue, expected findings, evaluation scenarios and run record.
    if "aud_cue_click" not in cue_ids:
        errors.append("required synchronized cassette click cue is missing")
    finding_ids = {item.get("finding_id") for item in qc.get("expected_findings", [])}
    required_findings = {
        "qcf_intentional_signage", "qcf_suspicious_text", "qcf_temporal_text",
        "qcf_unverified_asset", "qcf_sync", "qcf_interrupted_render",
        "qcf_unapproved_revision",
    }
    if not required_findings.issubset(finding_ids):
        errors.append("one or more required expected QC findings are missing")

    scenarios = manifest.get("scenarios", [])
    scenario_ids = [item.get("scenario_id") for item in scenarios]
    if set(scenario_ids) != EXPECTED_SCENARIOS or len(scenario_ids) != len(EXPECTED_SCENARIOS):
        errors.append("evaluation manifest must contain EV-001 through EV-010 exactly once")
    if any(item.get("status") != "NOT RUN" for item in scenarios):
        errors.append("fixture scenario definitions must not claim execution results")
    if manifest.get("fixture_project_id") != project.get("project_id"):
        errors.append("evaluation manifest project ID does not match project.json")

    run_scenarios = run.get("scenario_results", [])
    run_ids = [item.get("scenario_id") for item in run_scenarios]
    if set(run_ids) != EXPECTED_SCENARIOS or len(run_ids) != len(EXPECTED_SCENARIOS):
        errors.append("initial run record must contain EV-001 through EV-010 exactly once")
    if run.get("overall_result") != "NOT RUN" or run.get("overall_test_result") != "NOT RUN" or run.get("release_recommendation") != "NOT RUN":
        errors.append("initial run record must remain NOT RUN")
    if run.get("counts") != {"PASS": 0, "FAIL": 0, "BLOCKED": 0, "NOT RUN": 10}:
        errors.append("initial run record counts must show ten NOT RUN scenarios and zero executed cases")
    if any(item.get("status") != "NOT RUN" for item in run_scenarios):
        errors.append("initial run scenarios must all remain NOT RUN")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT,
                        help="fixture root containing project.json")
    args = parser.parse_args()
    errors = validate_fixture(args.root)
    if errors:
        for error in errors:
            print(f"FAIL {error}")
        print(f"Evaluation fixture validation failed: {len(errors)} issue(s).")
        return 1
    print("PASS The Unasked Question fixture: canonical records, links, rights, text, QC, and 10 NOT RUN scenarios.")
    print("Static fixture validation only; no host agent, OCR, TTS, render, or film evaluation was executed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
