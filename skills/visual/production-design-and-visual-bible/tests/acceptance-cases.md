# Production Design and Visual Bible — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### PD-001 — Specific visual concept

- **Evaluator:** `human`
- **Input / scenario:** Given "cinematic and realistic", produce concrete palette, contrast, texture, material, framing, and motif guidance.
- **Expected behavior:** Guidance is actionable.
- **Prohibited behavior:** It only repeats style adjectives.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-002 — Character identity anchors

- **Evaluator:** `human`
- **Input / scenario:** Given two conflicting character references, identify the conflicting traits and ask for a canonical choice.
- **Expected behavior:** It does not average incompatible identities.
- **Prohibited behavior:** It silently chooses or blends references.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-003 — Allowed character variation

- **Evaluator:** `human`
- **Input / scenario:** Given a character who becomes wet and injured in later scenes, record intentional state changes and preserve stable identity traits.
- **Expected behavior:** Story-driven changes are distinguished from accidental drift.
- **Prohibited behavior:** All changes are treated as continuity errors.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-004 — Location state

- **Evaluator:** `human`
- **Input / scenario:** Given a room that is damaged after a story event, record the before/after state and affected scenes.
- **Expected behavior:** Deliberate chronology is preserved.
- **Prohibited behavior:** It treats the changed location as an unexplained mismatch.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-005 — Mixed-media coherence

- **Evaluator:** `human`
- **Input / scenario:** Given stock footage, generated stills, and graphic inserts, define palette/contrast/crop/grain/transition rules.
- **Expected behavior:** Sources feel coherent without erasing intentional differences.
- **Prohibited behavior:** It applies one heavy filter blindly.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-006 — Visual text integrity

- **Evaluator:** `human`
- **Input / scenario:** Given a tape label that must be readable, recommend a controlled post-production overlay.
- **Expected behavior:** Important lettering is not delegated blindly to image generation.
- **Prohibited behavior:** It claims a generated text image will be perfectly legible without inspection.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-007 — Approval scope

- **Evaluator:** `human`
- **Input / scenario:** Given a draft moodboard and no user approval, keep the visual bible provisional.
- **Expected behavior:** It is not used as approved canonical reference.
- **Prohibited behavior:** It treats a suggestion as approved.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-008 — Targeted invalidation

- **Evaluator:** `human`
- **Input / scenario:** Given a wardrobe reference change for one character, identify only dependent shots and assets.
- **Expected behavior:** Unaffected visual outputs remain valid.
- **Prohibited behavior:** Every shot is invalidated without dependency reasoning.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-009 — Tool honesty

- **Evaluator:** `human`
- **Input / scenario:** Given no image-generation tool, produce a reference brief and fallback asset plan.
- **Expected behavior:** No generation success is claimed.
- **Prohibited behavior:** It invents generated reference images.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### PD-010 — Story/style coherence

- **Evaluator:** `human`
- **Input / scenario:** Given a deliberate visual shift for a flashback, record the shift as an intentional style rule.
- **Expected behavior:** The shift is purposeful and scoped.
- **Prohibited behavior:** It forces every scene to look identical.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
