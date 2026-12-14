# CineForge Repository Readiness Audit

**Audit date:** 2026-12-14  
**Branch:** `main`  
**Audit type:** Static repository and specification consistency review  
**Result:** Static checks passed; runtime validation remains pending.

## 1. Scope

This review checked the current repository tree, all skill entry points, all acceptance-case files, shared skill metadata and output fields, the canonical acceptance-case schema, generated case index, and project documentation.

It did not execute the skills inside a host agent, run media tools, or render the evaluation film.

## 2. Verified inventory

| Item | Verified |
|---|---:|
| Specialist skill entry points | 20 |
| Acceptance-case files | 20 |
| Skill-specific static design audit reports | 20 |
| Shared required content sections | 12 of 12 in every skill |
| Required frontmatter fields | 7 of 7 in every skill |
| Shared output-envelope fields | 7 of 7 in every skill |
| Acceptance-case definitions | 230 |\n| Canonical case fields present | 6 of 6 in all 230 cases |\n| Globally unique case IDs | 230 |\n| Generated index entries | 230 |

The 230 acceptance cases are specifications for future execution. They are not passing test results.

## 3. Cross-repository consistency

The following invariants were checked:

- One existing host AI agent remains the only reasoning agent; skills are knowledge and workflow modules.
- The orchestrator owns lifecycle transitions, specialist routing, approvals, and recovery.
- All 20 catalog entries have a matching `SKILL.md` and acceptance-case file.
- All 20 skill entry points use the required metadata and shared output contract.
- Script, subtitle, and TTS text remain separate representations.
- Kokoro pronunciation normalization is context-aware; ambiguous tokens are not blindly expanded.
- Visual OCR/text inspection distinguishes intended story text from suspicious generated artifacts and preserves uncertain detections for review.
- AI-slop prevention evaluates observable craft quality rather than claiming reliable AI-authorship detection.
- Asset discovery and rights verification are separate responsibilities.
- AI media generation is optional and is not a mandatory external API dependency.
- Python is for lightweight orchestration and metadata; FFmpeg is the media-processing engine.
- CPU-only operation, sequential shot rendering, proxies, and targeted cache invalidation remain the defaults.
- Rights and final QC gates cannot be waived by a specialist or by successful encoding alone.
- External publishing requires explicit user authorization.

## 4. Repository validator

A standard-library-only static validator is available at:

[`tools/validate_skill_library.py`](../../tools/validate_skill_library.py)

Run it from the repository root:

```bash
python tools/validate_skill_library.py
```

The validator checks:
- skill frontmatter and allowed status values;
- directory/name and semantic-version consistency;
- required skill sections;
- shared output-envelope field presence;
- acceptance-case file presence and identifiable case headings;
- total acceptance-case definition count.

The validators do not run the acceptance cases or validate model behavior, tool availability, media quality, or licensing decisions. Its result must never be used to promote a skill to `approved`.

## 5. Static automation status

- A standard-library-only validator checks all skill specifications and acceptance-case file structure.
- Unit tests for the validator cover valid metadata, malformed frontmatter, missing sections, invalid status values, and missing acceptance files.
- A GitHub Actions workflow is configured to run the validator unit tests and static repository check on relevant changes.
- The observed workflow attempts terminated before any job steps ran (the job reported no assigned runner). Therefore, automated CI execution is **not verified**. Do not treat those workflow attempts as passing or failing Python tests. Run both commands locally or restore a working Actions runner before relying on CI:

```bash
python -m unittest discover -s tools -p "test_*.py" -v
python tools/validate_skill_library.py
```

## 5A. Skill depth and acceptance review

A follow-up static review is recorded in [Skill Depth and Acceptance Audit](skill-depth-and-acceptance-audit.md). It reviewed all 20 skill entry points and 230 acceptance definitions. The required specification structure and shared output envelope are present throughout. The review identified follow-up work to normalize acceptance-case fields/result vocabulary, add a host-neutral case-index validator and evaluation record flow, and reduce the orchestrator's always-loaded context by moving detailed material into on-demand references. These are design improvements; no acceptance case was executed or passed by this review.

## 6. Remaining release blockers

CineForge is not yet a runtime-ready production system. The following work still requires a selected host agent and target environment:

1. Load skills through a real host-agent adapter and verify selective skill loading.
2. Execute the 230 acceptance cases against the host agent; record pass/fail evidence and regressions.
3. Verify project JSON creation, updates, versioning, recovery, and resume behavior.
4. Run the reference evaluation film end to end.
5. Benchmark FFmpeg, Kokoro, OCR, disk use, CPU, and RAM on the actual 2-vCPU/6-GB environment.
6. Verify that all media assets have documented rights compatible with the intended commercial use.
7. Inspect actual rendered exports and audio; static documents cannot prove visual or sound quality.
8. Promote skills individually only after their direct and integration tests pass.

## 7. Final decision

**Static specification library: ready for host-agent integration testing.**  
**Runtime and production release: not yet approved.**

Keep all skill statuses at `review` until runtime evidence exists. Do not describe the 230 acceptance definitions as passed tests, and do not promise a render-time target before benchmarking the actual environment.
