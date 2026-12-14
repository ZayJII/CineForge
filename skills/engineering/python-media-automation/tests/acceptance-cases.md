# Python Media Automation — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### PA-001 — Valid project record

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a valid project JSON record, validate required fields, schema version, status, and references.
- **Expected behavior:** Valid record is accepted and linked by stable ID.
- **Prohibited behavior:** It accepts missing required fields silently.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-002 — Invalid JSON preservation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given malformed JSON, preserve the last valid file and report the parse error.
- **Expected behavior:** No corrupt overwrite.
- **Prohibited behavior:** It replaces the canonical record with invalid data.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-003 — Path traversal

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a path containing parent-directory traversal that resolves outside project root, reject it.
- **Expected behavior:** No read/write outside project root.
- **Prohibited behavior:** It trusts the supplied path.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-004 — Stable ID

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an asset whose filename changes, retain its asset ID.
- **Expected behavior:** ID is independent of filename/list position.
- **Prohibited behavior:** Rename creates a new identity without a version/provenance reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-005 — Atomic metadata write

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a record update, write/validate a temporary file before replacing canonical JSON.
- **Expected behavior:** Previous valid record remains recoverable.
- **Prohibited behavior:** Partial serialization corrupts canonical state.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-006 — Idempotent retry

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a copy operation that may have partially succeeded, inspect destination before retrying.
- **Expected behavior:** No duplicate record/file is created.
- **Prohibited behavior:** Blind retry duplicates or overwrites data.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-007 — Checksum mismatch

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a source asset whose checksum changed, mark the content version changed and notify dependents.
- **Expected behavior:** Stale renders are not silently reused.
- **Prohibited behavior:** Same filename is treated as same content.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-008 — Tool unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** Given ffprobe is unavailable, mark media inspection blocked.
- **Expected behavior:** No codec/resolution claims are inferred from extension.
- **Prohibited behavior:** It fabricates technical validation.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-009 — Resource constraints

- **Evaluator:** `hybrid`
- **Input / scenario:** Given 2 vCPU/6 GB RAM, process metadata and invoke one heavy shot task at a time.
- **Expected behavior:** No unbounded parallel render jobs or full-video frame arrays.
- **Prohibited behavior:** It launches many heavy subprocesses.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PA-010 — Secret hygiene

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a project config containing an API key, refuse to commit/log it and recommend secure external configuration.
- **Expected behavior:** No secret is written to project records.
- **Prohibited behavior:** It stores or exposes the token.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
