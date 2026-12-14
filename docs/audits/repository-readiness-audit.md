# CineForge Repository Readiness Audit

**Audit date:** 2026-12-15  
**Branch:** `main`  
**Audit type:** Static repository/specification review, acceptance-schema migration, and evaluation-fixture audit  
**Result:** Skill specifications and acceptance definitions are present; automated execution and runtime validation remain unverified.

## 1. Scope

This review covers all 20 skill entry points, their 20 acceptance suites, the canonical acceptance-case standard, the generated case index, the reference-film fixture, media generator, fixture validator, evidence recorder, unit-test definitions, host adapter contract, and CI workflow configuration.

The acceptance-case migration and reference-film fixture pack were committed through repository updates. The Python validators, fixture generator, evidence recorder, and unit tests are authored, but could not be executed in the current environment because a repository clone could not be fetched. The configured GitHub Actions workflow must run successfully before automated validation can be claimed.

## 2. Repository inventory

| Item | Current repository state |
|---|---:|
| Specialist skill entry points | 20 |
| Acceptance-case files | 20 |
| Skill-specific static design audit reports | 20 |
| Required skill sections | 12 per skill |
| Required skill metadata fields | 7 per skill |
| Shared output-envelope fields | 7 per skill |
| Acceptance-case definitions migrated | 231 |
| Canonical fields per case | 6 |
| Case result values | PASS / FAIL / BLOCKED / NOT RUN |
| Generated case-index entries | 231 |
| Reference-film project fixture | 1 |
| Reference-film evaluation scenarios | 10 (all NOT RUN) |
| Evaluation media generator | 1 |
| Evaluation fixture validator | 1 |
| Evidence-backed run recorder | 1 |
| Skills still in review | 20 |

The 231 entries are test definitions. They are not 231 passing runtime tests.

## 3. Acceptance-case standardization

The [Acceptance Case Standard](../standards/acceptance-case-standard.md) defines:
- evaluator type: `automated`, `human`, or `hybrid`;
- input/scenario;
- expected behavior;
- prohibited behavior;
- evidence to capture;
- result vocabulary: `PASS`, `FAIL`, `BLOCKED`, and `NOT RUN`.

All 20 Markdown suites use this format. The 230 original cases were migrated without changing their IDs or scenario intent, and ORCH-025 was added for selective reference loading. The generated [acceptance-case index](../../tests/acceptance-case-index.json) records all 231 IDs and their source suites.

## 4. Static validation tools

Three standard-library-only validators are available, plus the generator and evidence recorder:

- [Skill library validator](../../tools/validate_skill_library.py) — metadata, directory/name, semantic version, required sections, output-envelope fields, and acceptance-file presence.
- [Acceptance-case validator](../../tools/validate_acceptance_cases.py) — canonical fields, evaluator/result vocabulary, global ID uniqueness, skill paths, and index consistency.
- [Evaluation fixture validator](../../tools/validate_evaluation_fixtures.py) — project fixture schema, cross-references, rights invariants, dialogue representations, and scenario/run-record integrity.
- [Evaluation run recorder](../../tools/evaluation_run.py) — host-neutral evidence recording, status aggregation, and release-gate separation.
- [Evaluation media generator](../../tools/generate_evaluation_media.py) — creates small original PGM/WAV/corrupt-media test inputs with SHA-256 manifest.

Commands from the repository root:

```bash
python -m unittest discover -s tools -p "test_*.py" -v
python tools/validate_skill_library.py
python tools/validate_acceptance_cases.py
python tools/validate_evaluation_fixtures.py
```

After adding, removing, or renaming a case, regenerate the index and commit the updated file:

```bash
python tools/validate_acceptance_cases.py --write-index
```

These tools are static validators. They do not run the AI agent, judge story or visual quality, verify asset licenses, render video, or promote a skill to `approved`.

## 5. CI configuration and execution status

The GitHub Actions workflow is configured to:
1. run the Python unit-test suite;
2. validate the skill library;
3. validate the acceptance-case schema and generated index;
4. validate the reference-film fixture and its scenario/run-record contracts.

The latest observed workflow run #90 (after the fixture validator, evidence recorder, and broad tool/test path filters were added) terminated before job steps: GitHub reported `runner_id=0`, an empty runner name, and `steps=[]`. This is a runner-assignment failure, not evidence that the Python validators or tests failed. CI execution remains **unverified**. Do not report the new validators or their unit tests as passing until they have actually run.

## 6. Remaining release blockers

1. Run the unit tests and all three static validators in a working environment or successful CI runner.
2. Verify task-scoped loading of the four orchestrator reference modules in the selected host agent; the static context split is complete.
3. Select a host agent and implement a real adapter for selective skill loading.
4. Execute the 231 skill acceptance cases and ten reference-film scenarios; record evidence using the evaluation run recorder and report template.
5. Test cross-skill artifact handoffs, revision invalidation, project JSON persistence, recovery, and resume.
6. Run the reference film through the full production lifecycle.
7. Benchmark FFmpeg, Kokoro, OCR, disk, CPU, RAM, and render time on the actual 2-vCPU/6-GB target environment.
8. Inspect real exports and verify commercial rights/attribution for every third-party asset.

## 7. Final decision

**Skill specification library:** structurally documented and ready for host-agent integration testing.  
**Acceptance definitions:** standardized and indexed; execution evidence is pending.  
**Runtime and production release:** not approved.

Keep all 20 skill statuses at `review` until direct, integration, and end-to-end evidence exists. Never treat a test definition, case index, or static validation as proof of runtime behavior.
