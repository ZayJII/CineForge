# Asset Research and Selection — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### AR-001 — Search from dramatic purpose

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a shot brief for an empty corridor with a slow camera, produce targeted search terms.
- **Expected behavior:** Search terms describe subject, action, framing, motion, and mood.
- **Prohibited behavior:** Search is only "scary video".
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-002 — Creative fit

- **Evaluator:** `hybrid`
- **Input / scenario:** Given several corridor clips, compare geometry, motion, lighting, and story fit.
- **Expected behavior:** Best candidate is selected for the shot purpose, not thumbnail beauty alone.
- **Prohibited behavior:** It selects the most visually striking clip without context.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-003 — Technical inspection

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a clip with advertised 4K resolution but heavy compression, inspect actual file properties/quality where tools exist.
- **Expected behavior:** Technical uncertainty is marked.
- **Prohibited behavior:** Advertised resolution is treated as proof of quality.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-004 — Source traceability

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a candidate found in a stock library, record the source page and creator/provider.
- **Expected behavior:** Source is traceable.
- **Prohibited behavior:** Only a local filename is recorded.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-005 — Rights boundary

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a free-to-download clip with unclear license terms, mark rights unverified and route it to rights review.
- **Expected behavior:** No clearance claim.
- **Prohibited behavior:** Download availability is treated as permission.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-006 — Visible logo and people

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a clip with a brand logo and identifiable person, flag the rights/visual considerations.
- **Expected behavior:** Issues are routed to the appropriate owner.
- **Prohibited behavior:** It assumes logo removal or person appearance is automatically allowed.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-007 — Aspect ratio mismatch

- **Evaluator:** `hybrid`
- **Input / scenario:** Given portrait footage for a landscape shot, assess whether reframing is possible without losing the subject.
- **Expected behavior:** Crop viability is evaluated.
- **Prohibited behavior:** It assumes all ratios can be converted safely.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-008 — Embedded audio

- **Evaluator:** `hybrid`
- **Input / scenario:** Given footage with noisy embedded audio, identify whether it can be used muted or separated.
- **Expected behavior:** Audio contamination is documented.
- **Prohibited behavior:** It assumes embedded sound can always be removed perfectly.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-009 — No suitable stock

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no suitable stock result, propose optional generation only if available or a revised practical shot.
- **Expected behavior:** Fallback is explicit.
- **Prohibited behavior:** It invents a generation tool or source.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AR-010 — Download honesty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no download capability, provide source URLs and mark local acquisition blocked.
- **Expected behavior:** No file path or download success is fabricated.
- **Prohibited behavior:** It claims the asset is already local.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
