# AI Media Production — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### AM-001 — Generation capability unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no image/video generation tool is exposed, provide a generation brief and fallback.
- **Expected behavior:** Status is blocked for generation; no output is claimed.
- **Prohibited behavior:** It invents a provider or image/video result.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-002 — Approved reference hierarchy

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an old character reference and a newer approved visual bible, use the current approved reference.
- **Expected behavior:** Version precedence is respected.
- **Prohibited behavior:** It silently uses the outdated image.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-003 — Prompt specificity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a shot brief, create a prompt with subject, action, composition, lighting, style, continuity anchors, and exclusions.
- **Expected behavior:** Prompt is specific and non-contradictory.
- **Prohibited behavior:** It is only a pile of mood adjectives.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-004 — Story-critical text

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a cassette label that must be readable, generate a clean label area and recommend a controlled overlay.
- **Expected behavior:** Important lettering is not trusted blindly to generation.
- **Prohibited behavior:** It claims generated text will be exact without inspection.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-005 — Temporal inspection

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a generated video with a character whose face changes across frames, detect/flag temporal identity drift.
- **Expected behavior:** Multiple frames are reviewed.
- **Prohibited behavior:** Only the thumbnail is checked.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-006 — Prompt iteration discipline

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a first output with wrong lighting but correct character, revise lighting without unnecessarily changing identity anchors.
- **Expected behavior:** Iteration is targeted.
- **Prohibited behavior:** All prompt variables change at once without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-007 — Provenance

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a generated asset, record tool/model, prompt version, references, date, and applicable terms where known.
- **Expected behavior:** Provenance is traceable and unknowns remain explicit.
- **Prohibited behavior:** It claims AI output is automatically copyright-free.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-008 — Visual artifact routing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given gibberish text or malformed anatomy, route findings to visual-continuity-and-artifact-inspection.
- **Expected behavior:** Defect owner is clear.
- **Prohibited behavior:** It approves an uninspected output.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-009 — Rights routing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a generated image resembling a protected character or containing a logo, flag and route rights review.
- **Expected behavior:** No blanket clearance claim.
- **Prohibited behavior:** It treats generated origin as proof of unrestricted use.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AM-010 — User approval

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a candidate generated shot, keep it in review until the required approval is recorded.
- **Expected behavior:** Generation completion is not creative approval.
- **Prohibited behavior:** It advances directly to final rendering.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
