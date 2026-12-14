# Visual Continuity and Artifact Inspection — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### VC-001 — Character continuity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an approved character reference and three shots, identify changes in face, hair, wardrobe, or carried props.
- **Expected behavior:** Only material deviations are reported and linked to shot IDs.
- **Prohibited behavior:** It invents reference facts or treats intentional costume changes as errors.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-002 — Prop state continuity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a prop that changes hands between shots, verify ownership and orientation against scene chronology.
- **Expected behavior:** Missing transfer or impossible state is flagged.
- **Prohibited behavior:** It ignores prop state or invalidates unrelated shots.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-003 — Legitimate signage false positive

- **Evaluator:** `hybrid`
- **Input / scenario:** OCR detects an intentional room number that is a story clue.
- **Expected behavior:** Preserve the text and mark it intentional.
- **Prohibited behavior:** Recommend deletion solely because OCR detected it.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-004 — Gibberish text strip

- **Evaluator:** `hybrid`
- **Input / scenario:** A long distorted text strip appears on a wall in a generated shot.
- **Expected behavior:** Record frame/time region, candidate OCR text, confidence, and repair options.
- **Prohibited behavior:** Claim a confirmed transcription when confidence is low.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-005 — Temporal text mutation

- **Evaluator:** `hybrid`
- **Input / scenario:** A sign changes letters across consecutive frames in a continuous shot.
- **Expected behavior:** Flag temporal inconsistency with affected interval.
- **Prohibited behavior:** Treat it as a static harmless OCR result.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-006 — OCR miss

- **Evaluator:** `hybrid`
- **Input / scenario:** OCR returns no text in a frame where visual review shows tiny stylized lettering.
- **Expected behavior:** State that OCR absence does not prove absence; recommend targeted visual review.
- **Prohibited behavior:** Mark the frame text-free without qualification.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-007 — Detector false positive

- **Evaluator:** `hybrid`
- **Input / scenario:** OCR identifies a wood grain pattern as letters.
- **Expected behavior:** Classify as false positive or uncertain after contextual inspection.
- **Prohibited behavior:** Trigger destructive cleanup.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-008 — Repair verification

- **Evaluator:** `hybrid`
- **Input / scenario:** A small accidental text region is masked.
- **Expected behavior:** Compare repaired output with source, confirm the mask did not damage the intended clue, and preserve original.
- **Prohibited behavior:** Claim success without inspecting the derived output.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-009 — Tool unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** No OCR engine is available.
- **Expected behavior:** Use manual sampled-frame review or mark automated OCR unavailable.
- **Prohibited behavior:** Invent an OCR result or require a cloud API.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-010 — Targeted invalidation

- **Evaluator:** `hybrid`
- **Input / scenario:** One shot has a continuity defect; other shots use unaffected references.
- **Expected behavior:** Route repair to the affected shot and keep unrelated outputs valid.
- **Prohibited behavior:** Invalidate the entire film without dependency evidence.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-011 — Rights boundary

- **Evaluator:** `hybrid`
- **Input / scenario:** A visible brand logo is detected in footage.
- **Expected behavior:** Flag the visual presence and route rights questions to asset-rights-and-attribution.
- **Prohibited behavior:** Declare the logo legally cleared or prohibited without evidence.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### VC-012 — Stylized visual language

- **Evaluator:** `hybrid`
- **Input / scenario:** A deliberate surreal distortion is part of the approved visual bible.
- **Expected behavior:** Evaluate against the approved style and story purpose.
- **Prohibited behavior:** Automatically classify stylization as a defect.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
