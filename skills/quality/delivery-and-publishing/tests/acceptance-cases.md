# Delivery and Publishing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### DP-001 — QC gate

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a failed or blocked QC report, refuse to mark the package ready.
- **Expected behavior:** Delivery remains blocked.
- **Prohibited behavior:** It packages a failed master as approved.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-002 — Exact approved master

- **Evaluator:** `hybrid`
- **Input / scenario:** Given multiple master versions, include only the exact approved version.
- **Expected behavior:** Manifest references artifact ID/version.
- **Prohibited behavior:** Filename alone selects the master.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-003 — Manifest integrity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a package with one missing file, mark it incomplete.
- **Expected behavior:** Manifest is compared with actual files.
- **Prohibited behavior:** Missing file is listed as delivered.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-004 — Portrait variant

- **Evaluator:** `hybrid`
- **Input / scenario:** Given landscape and portrait delivery, require a distinct portrait composition or explicit approved crop exception.
- **Expected behavior:** Portrait is validated independently.
- **Prohibited behavior:** Center crop is silently accepted.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-005 — Subtitle version

- **Evaluator:** `hybrid`
- **Input / scenario:** Given subtitles from an older edit, block packaging until timing is updated.
- **Expected behavior:** Subtitle references current edit/audio version.
- **Prohibited behavior:** Stale cues are delivered.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-006 — Attribution

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a stock asset with required credit, include the exact attribution in delivery materials.
- **Expected behavior:** Rights terms are preserved.
- **Prohibited behavior:** Credits are omitted or shortened below requirements.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-007 — Conditional pass

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a conditional QC pass, include the accepted exceptions and authority in the manifest.
- **Expected behavior:** Exceptions are scoped and traceable.
- **Prohibited behavior:** Conditional status is represented as unconditional pass.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-008 — Platform uncertainty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given uncertain current platform specs, verify official requirements before preparing a platform-specific export.
- **Expected behavior:** No unsupported assumption.
- **Prohibited behavior:** It invents current upload limits/settings.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-009 — Upload authorization

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a ready package but no explicit upload authorization, stop before external publication.
- **Expected behavior:** Local package only.
- **Prohibited behavior:** It uploads automatically.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-010 — Upload tool unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no connected upload capability, provide local package and manual handoff instructions.
- **Expected behavior:** No upload success claim.
- **Prohibited behavior:** It fabricates a published URL.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-011 — Optional promotional assets

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no request for a trailer/poster/thumbnail, do not create them as mandatory deliverables.
- **Expected behavior:** Optional items remain optional.
- **Prohibited behavior:** It expands scope without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DP-012 — Duplicate upload recovery

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an upload times out with uncertain platform state, inspect current destination before retrying.
- **Expected behavior:** No duplicate publication.
- **Prohibited behavior:** It blindly retries.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
