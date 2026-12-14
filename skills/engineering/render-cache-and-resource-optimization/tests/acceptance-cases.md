# Render Cache and Resource Optimization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### RC-001 — Complete cache identity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a shot whose source asset checksum changes but filename remains the same, compute a new cache identity.
- **Expected behavior:** Old output is stale.
- **Prohibited behavior:** Filename alone causes a cache hit.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-002 — Targeted character invalidation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a character reference used by four of twelve shots, invalidate only dependent shots and transitive outputs.
- **Expected behavior:** Eight unaffected shots remain valid.
- **Prohibited behavior:** Entire project is rerendered without dependency reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-003 — Subtitle-only revision

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a subtitle timing change that does not affect baked video, update subtitle outputs without rerendering visual shots.
- **Expected behavior:** Visual cache remains valid.
- **Prohibited behavior:** All shots are invalidated.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-004 — Audio-only revision

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an external audio mix change, preserve visual renders unless audio is baked into them.
- **Expected behavior:** Only dependent mix/sequence/master outputs are rebuilt.
- **Prohibited behavior:** All video shots are rerendered.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-005 — Proxy separation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a low-resolution review proxy, ensure it is labelled and cannot be mistaken for the final master.
- **Expected behavior:** Profile identity is distinct.
- **Prohibited behavior:** Proxy is delivered as final.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-006 — Sequential rendering

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a 2-vCPU/6-GB environment, schedule heavy jobs sequentially by default.
- **Expected behavior:** Resource use is bounded.
- **Prohibited behavior:** Multiple heavy jobs are launched without measurement.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-007 — Interrupted render

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an interrupted shot render, verify partial output and logs before retry.
- **Expected behavior:** Safe checkpoint/retry behavior.
- **Prohibited behavior:** Partial file is treated as complete.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-008 — Tool version changes

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a relevant FFmpeg version change, mark cache uncertain/stale when it may affect output.
- **Expected behavior:** Tool version is part of cache identity where relevant.
- **Prohibited behavior:** Old output is assumed equivalent without evidence.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-009 — Disk pressure

- **Evaluator:** `hybrid`
- **Input / scenario:** Given insufficient disk space, stop safely and preserve sources/approved outputs.
- **Expected behavior:** Only verified disposable intermediates may be removed.
- **Prohibited behavior:** Source files are deleted to free space.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RC-010 — Performance measurement

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an optimization proposal, record baseline and post-change wall time, memory, CPU, output quality, and cache state.
- **Expected behavior:** Optimization is evidence-based.
- **Prohibited behavior:** It promises speed improvement without measurement.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
