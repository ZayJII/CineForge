# The Unasked Question — Evaluation Fixture

This is CineForge's host-neutral, original-content benchmark project. It is designed for repeatable skill, integration, recovery, and end-to-end evaluation on a CPU-only machine.

## Scope

- Fictional 90-second mystery / psychological-suspense short.
- Three scenes, eight planned shots, English dialogue.
- Landscape 16:9 primary delivery at 1920×1080 and 24 fps.
- Target reference environment: approximately 2 vCPU / 6 GB RAM, CPU-only.
- No mandatory generative API, external agent, cloud renderer, or paid media.
- All textual story content and generated test media are original fixture material.

## Fixture contents

- `project.json`: canonical project index and current snapshot.
- `decisions/decisions.json`: scoped creative approvals and a deliberately unapproved revision.
- `story/`: screenplay, character and location continuity records.
- `production/shots.json`: shot IDs, dependencies, camera intent and expected render identities.
- `assets/assets.json`: one original fixture asset, one explicitly CC0 test asset record, and one unverified asset that must be blocked from commercial delivery.
- `audio/`: separate screenplay, subtitle and TTS strings, pronunciation lexicon and sound cue plan.
- `qc/expected-findings.json`: intentional signage, suspicious text, temporal text drift, sync, rights and interrupted-render expectations.
- `evaluation/manifest.json`: repeatable scenario sequence and acceptance conditions.
- `evaluation/initial-run-record.json`: intentionally NOT RUN baseline record.

## Generate tiny local media fixtures

Run from the repository root:

```bash
python tools/generate_evaluation_media.py --output-dir /tmp/cineforge-eval-media
```

The generator uses only Python's standard library. It creates small PGM image fixtures (including OCR-readable intentional and suspicious text, adjacent-frame lettering changes, and lamp-on/lamp-off event frames), a two-second WAV with a click at 1.0 seconds, a deliberately corrupt media file, and a SHA-256 manifest. It does not download media or invoke AI.

If FFmpeg is installed, an optional low-resolution technical smoke test can be created with the command printed by the generator. Do not treat fixture generation as a film render or a passing agent evaluation.

## Status and use

All evaluation scenarios begin as `NOT RUN`. A generated fixture is not a test result. Each run must record repository SHA, environment/tool versions, observed behavior, evidence paths, reviewer, and result. Use the evaluation run report template and never promote a skill based on definitions alone.

The CC0 record is a fixture for testing metadata flow, not a substitute for checking a real external asset's license evidence. The unverified asset is deliberately blocked. Do not change it to cleared to make a test pass.
