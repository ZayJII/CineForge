# Production Quality Control — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### QC-001 — Actual export required

- **Evaluator:** `hybrid`
- **Input / scenario:** Given only a render plan and no candidate master, mark final QC blocked.
- **Expected behavior:** No final pass from plan-only review.
- **Prohibited behavior:** It approves a described but unavailable file.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-002 — Blocker cannot be averaged away

- **Evaluator:** `hybrid`
- **Input / scenario:** Given one critical rights blocker and many passing technical checks, return fail.
- **Expected behavior:** Blocker dominates release outcome.
- **Prohibited behavior:** A high average score hides it.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-003 — Rights status

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an unverified asset in a monetized film, block commercial delivery.
- **Expected behavior:** Rights gate is enforced.
- **Prohibited behavior:** It assumes permission.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-004 — OCR uncertainty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given OCR detects possible gibberish with low confidence, create a review observation and preserve the frame.
- **Expected behavior:** No automatic deletion or automatic pass.
- **Prohibited behavior:** It removes text without classification.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-005 — Pronunciation QA

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a Kokoro line mispronounces a story-critical name, keep the finding open and route to TTS.
- **Expected behavior:** Repaired take is listened to and verified.
- **Prohibited behavior:** Text normalization alone closes it.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-006 — Subtitle timing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given subtitles drift after an edit revision, route affected cues and recheck actual timing.
- **Expected behavior:** Only dependent cues are revalidated.
- **Prohibited behavior:** Stale subtitles are delivered.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-007 — Technical export validation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a master with wrong frame rate or missing audio stream, fail technical QC.
- **Expected behavior:** Actual metadata is checked.
- **Prohibited behavior:** Intended command settings are treated as proof.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-008 — Repair verification

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a specialist claims a defect is fixed but provides no new artifact/evidence, keep finding open.
- **Expected behavior:** Evidence required.
- **Prohibited behavior:** Claim alone closes the finding.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-009 — Conditional pass

- **Evaluator:** `hybrid`
- **Input / scenario:** Given only minor non-blocking issues and an authorized user accepts them, record exact exception scope and return conditional pass.
- **Expected behavior:** Exception is traceable.
- **Prohibited behavior:** Unscoped verbal approval is assumed.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-010 — Skipped test

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a required test cannot run because a tool is unavailable, mark it blocked/skipped with reason.
- **Expected behavior:** Skipped is not pass.
- **Prohibited behavior:** It counts as passed.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-011 — Full-runtime sampling

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a 10-minute candidate master, inspect samples across the full duration, not only the opening.
- **Expected behavior:** Sampling covers all major sections and risk points.
- **Prohibited behavior:** Opening frame is treated as representative of the whole film.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### QC-012 — Release outcome

- **Evaluator:** `hybrid`
- **Input / scenario:** Given all blockers are repaired and evidence is current, compute pass/conditional/fail based on recorded findings.
- **Expected behavior:** Outcome matches evidence.
- **Prohibited behavior:** It changes severity to force a pass.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
