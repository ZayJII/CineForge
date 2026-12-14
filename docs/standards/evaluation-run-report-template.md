# CineForge Evaluation Run Report Template

**Status:** Template — not an evaluation result.  
**Purpose:** Ensure every skill, integration, and end-to-end run records reproducible evidence.

Copy this file for each test run and replace every placeholder. Delete no fields; use `Not applicable` with a reason where appropriate.

## 1. Run identity

| Field | Value |
|---|---|
| Run ID | `<unique-run-id>` |
| Date/time and timezone | `<ISO-8601>` |
| Repository revision | `<commit SHA>` |
| Test scope | `skill / integration / end-to-end / regression` |
| Skill(s) and version(s) | `<name@version>` |
| Host agent/runtime | `<name and version>` |
| Reviewer | `<reviewer>` |

## 2. Environment and capability inventory

| Item | Observed value | Evidence |
|---|---|---|
| OS/runtime | | |
| CPU/RAM/GPU | | |
| Python version | | |
| FFmpeg/ffprobe version | | |
| Kokoro runtime/model/version | | |
| OCR engine/version | | |
| Available connectors/tools | | |
| Project root and storage | | |

Do not list a tool as available merely because a skill mentions it. Record only capabilities verified in this run.

## 3. Test execution summary

| Result | Count |
|---|---:|
| PASS | 0 |
| FAIL | 0 |
| BLOCKED | 0 |
| NOT RUN | 0 |
| NOT APPLICABLE | 0 |

**Overall result:** `NOT RUN`

- A case is PASS only when the expected behavior is demonstrated and evidence is attached.
- BLOCKED means a required tool, fixture, permission, or environment is unavailable.
- NOT RUN means no execution evidence exists.
- NOT APPLICABLE requires a written scope-based reason.
- A test suite with any unresolved critical failure cannot pass its release gate.

## 4. Case-by-case evidence

Copy one block per case.

### `<TEST-ID>` — `<short title>`

- **Status:** `NOT RUN`
- **Evaluator type:** `automated / human / hybrid`
- **Skill version:** 
- **Input/fixture:** 
- **Expected behavior:** 
- **Prohibited behavior:** 
- **Observed behavior:** 
- **Evidence:** artifact IDs, paths, screenshots, logs, audio/video timecodes, or tool outputs.
- **Reviewer notes:** 
- **Defect severity:** `critical / major / minor / none`
- **Linked issue/fix:** 
- **Regression cases to rerun:** 

## 5. Artifact and approval trace

| Artifact ID | Version | Path/reference | Created or changed by | Approval scope/status |
|---|---|---|---|---|
| | | | | |

Record the exact version used by downstream work. Do not describe an unapproved draft as approved.

## 6. Defects and recovery

| Finding ID | Severity | Evidence | Affected artifact(s) | Repair | Verification result |
|---|---|---|---|---|---|
| | | | | | |

Preserve original artifacts. Record whether a repair invalidated dependent renders, subtitles, audio, or delivery outputs.

## 7. Performance measurements

| Operation | Input profile | Wall time | Peak RAM | CPU | Output size | Cache hit/miss |
|---|---|---:|---:|---:|---:|---|
| | | | | | | |

Use measured values only. Record unavailable measurements as unavailable; do not estimate them as observed facts.

## 8. Release gate

- **Critical failures remaining:** `<count and IDs>`
- **Rights blockers remaining:** `<count and IDs>`
- **Tool-honesty/data-integrity blockers:** `<count and IDs>`
- **Required evidence missing:** `<items>`
- **Exceptions explicitly approved by user:** `<scope, artifact version, approver>`
- **Recommendation:** `PASS / CONDITIONAL PASS / FAIL / NOT RUN`

A conditional pass is allowed only for explicitly accepted non-blocking issues. Rights uncertainty, invalid exports, fabricated execution claims, or unapproved destructive changes are blockers.

## 9. Final reviewer statement

`<Summarize what was actually demonstrated, what remains untested, and why the recommendation follows from the evidence.>`

---

**Important:** This report is an evidence record, not a self-certification. A written test definition, a successful static validator, or a fluent agent response does not prove runtime behavior or media quality.
