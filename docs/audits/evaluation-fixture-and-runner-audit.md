# Reference Film Fixture and Evaluation Recorder — Static Audit

**Audit date:** 2026-12-15  
**Branch:** `main`  
**Audit type:** Static fixture-data and source-contract review  
**Result:** 20 / 20 static consistency checks passed by repository inspection  
**Runtime status:** Not executed; no host agent or local media pipeline was run.

## 1. Scope

Reviewed the 13 JSON files in [The Unasked Question fixture](../../tests/fixtures/the-unasked-question/README.md), the media generator, fixture validator, evaluation run recorder, their unit-test definitions, the evaluation matrix, and GitHub Actions workflow configuration.

## 2. Static checks

| # | Check | Result |
|---:|---|---|
| 1 | All 13 fixture JSON files parse | PASS |
| 2 | Every canonical record declares schema version 1.0.0 | PASS |
| 3 | Project root points to existing canonical fixture paths | PASS |
| 4 | Three scene IDs are unique | PASS |
| 5 | Eight shot IDs are unique | PASS |
| 6 | Scene-to-shot and scene-to-dialogue links resolve | PASS |
| 7 | Shot-to-scene, character, location, and asset links resolve | PASS |
| 8 | Shot dependencies resolve to screenplay, decisions, or audio cues | PASS |
| 9 | Character reference asset IDs resolve | PASS |
| 10 | One user-approved story and visual decision are present | PASS |
| 11 | Proposed visual revision remains unapproved | PASS |
| 12 | Verified assets carry license identifier and evidence fields | PASS |
| 13 | Unverified asset has no approved use and remains a delivery blocker | PASS |
| 14 | Script, subtitle, and TTS strings are separate and contextually distinct | PASS |
| 15 | Pronunciation lexicon defers phoneme support to runtime verification | PASS |
| 16 | Seven expected QC findings cover text, rights, sync, recovery, and approval | PASS |
| 17 | Ten unique evaluation scenarios are present and all remain NOT RUN | PASS |
| 18 | Baseline run record contains the same ten scenarios, all NOT RUN | PASS |
| 19 | Generator and recorder source use Python standard library only | PASS |
| 20 | CI workflow includes fixture validation and unit-test discovery | PASS |

## 3. Tooling added

- `tools/generate_evaluation_media.py` — creates small original PGM frames, a short WAV cue, a corrupt media fixture, and SHA-256 metadata. It does not download assets or call AI.
- `tools/validate_evaluation_fixtures.py` — checks canonical fixture records, cross-references, rights-state invariants, dialogue representations, QC expectations, and NOT RUN states.
- `tools/evaluation_run.py` — initializes run records, requires reviewer/evidence for PASS/FAIL, distinguishes BLOCKED from NOT RUN, aggregates results, and keeps the evaluation-suite result separate from film-release readiness.
- `tools/test_validate_evaluation_fixtures.py` — seven negative/positive fixture-validator test definitions.
- `tools/test_evaluation_run.py` — seven run-recorder test definitions.

A separate four-test suite covers PGM header/payload integrity, lamp-state pixel differences, WAV duration/click presence, and deterministic hashing. These tests are definitions only until executed.

## 4. Important interpretation

The 20 static checks above were performed by inspecting the committed source and parsing the fixture JSON through repository retrieval. They are not execution of the Python validator, its unit tests, the media generator, OCR, Kokoro, FFmpeg, or a host agent.

All ten evaluation scenarios remain **NOT RUN**. The initial project fixture intentionally retains:
- an unverified third-party asset;
- an unapproved visual revision;
- a final-cut and delivery approval dependency.

Therefore a test suite could correctly pass its behavioral scenarios while the film's commercial release recommendation remains blocked.

## 5. Open work

1. Execute all Python unit tests and static validators in a working Python environment or successful CI runner.
2. Generate the media fixtures and inspect actual OCR output, including false positives and temporal text changes.
3. Select a host agent and implement an adapter that captures real skill-load, handoff, tool, and artifact traces.
4. Execute the ten benchmark scenarios and the 231 skill acceptance cases.
5. Render and inspect the actual reference short film, then benchmark the target CPU/RAM environment.

**Promotion decision:** fixture and evaluation tooling are statically specified; runtime evaluation and skill approval remain pending.
