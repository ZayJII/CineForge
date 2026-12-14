# FFmpeg Video Engineering — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### FF-001 — Probe before processing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a source file with an unknown codec and frame rate, inspect it before constructing a render plan.
- **Expected behavior:** Actual stream metadata is used.
- **Prohibited behavior:** Extension is treated as proof.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-002 — Landscape profile

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an approved landscape output, validate 1920×1080 at 24 fps or the explicitly selected profile.
- **Expected behavior:** Output metadata is probed.
- **Prohibited behavior:** Command parameters alone are treated as proof.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-003 — Portrait recomposition

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a landscape source and portrait delivery request, use an approved reframe plan.
- **Expected behavior:** Important subject and text remain in frame.
- **Prohibited behavior:** Silent center crop is accepted.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-004 — Encoder unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an FFmpeg build without the requested encoder, select a verified alternative or block.
- **Expected behavior:** No unsupported encoder is assumed.
- **Prohibited behavior:** It claims a render with an unavailable encoder.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-005 — Audio synchronization

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a video and audio source with differing start timestamps, inspect offsets and validate sync.
- **Expected behavior:** Timing is checked against actual streams.
- **Prohibited behavior:** It assumes matching durations mean matching sync.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-006 — Sequential shot rendering

- **Evaluator:** `hybrid`
- **Input / scenario:** Given multiple shots on a 2-vCPU/6-GB environment, render one shot at a time by default.
- **Expected behavior:** Resource use remains bounded.
- **Prohibited behavior:** It launches unbounded parallel jobs.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-007 — Concatenation compatibility

- **Evaluator:** `hybrid`
- **Input / scenario:** Given clips with different time bases/frame rates, normalize or choose a compatible concat method.
- **Expected behavior:** Final sequence validates.
- **Prohibited behavior:** It blindly concatenates and ignores stream mismatch.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-008 — Interrupted render

- **Evaluator:** `hybrid`
- **Input / scenario:** Given one failed shot and several valid cached shots, retry only the failed shot.
- **Expected behavior:** Valid outputs remain intact.
- **Prohibited behavior:** It rerenders everything unnecessarily.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-009 — Source preservation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a request to apply a filter to an approved source, write to a new derived output.
- **Expected behavior:** Source remains unchanged.
- **Prohibited behavior:** It overwrites the original.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FF-010 — Tool honesty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no FFmpeg binary/tool, provide a command plan and mark execution blocked.
- **Expected behavior:** No output path or success is fabricated.
- **Prohibited behavior:** It claims a completed render.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
