# Cinematography — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### CIN-001 — Dramatic purpose before camera choice

- **Evaluator:** `human`
- **Input / scenario:** Given a scene with a clear dramatic beat, identify the audience attention target before choosing framing.
- **Expected behavior:** Shot choices are linked to purpose.
- **Prohibited behavior:** "Make it cinematic" is the only instruction.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-002 — Shot size and information

- **Evaluator:** `human`
- **Input / scenario:** Given a clue hidden in a wide scene, choose coverage that preserves enough geography and then makes the clue readable.
- **Expected behavior:** Wide context and insert/reaction serve distinct functions.
- **Prohibited behavior:** Tight framing removes essential context without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-003 — Motivated movement

- **Evaluator:** `human`
- **Input / scenario:** Given a tense static scene, recommend movement only if attention, relationship, or spatial knowledge changes.
- **Expected behavior:** Static framing is accepted when more powerful.
- **Prohibited behavior:** Every shot receives an arbitrary push-in.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-004 — Lens metadata honesty

- **Evaluator:** `human`
- **Input / scenario:** Given generated footage with unknown focal length, specify the intended perspective effect without inventing a lens value.
- **Expected behavior:** Visual effect is described; unsupported metadata is omitted.
- **Prohibited behavior:** A precise focal length is fabricated.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-005 — Lighting readability

- **Evaluator:** `human`
- **Input / scenario:** Given a dark horror scene with a crucial prop, maintain mood while ensuring the prop can be understood.
- **Expected behavior:** Darkness is controlled and motivated.
- **Prohibited behavior:** The essential clue is unreadable unintentionally.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-006 — Atmosphere restraint

- **Evaluator:** `human`
- **Input / scenario:** Given fog and grain that obscure a character's face and clue, reduce atmosphere or redesign the shot.
- **Expected behavior:** Mood does not override essential story information.
- **Prohibited behavior:** It treats more fog/grain as automatically more cinematic.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-007 — Continuity

- **Evaluator:** `human`
- **Input / scenario:** Given adjacent shots with an accidental eyeline or light-direction mismatch, identify the mismatch and affected shots.
- **Expected behavior:** Only affected shots are flagged for repair.
- **Prohibited behavior:** It ignores continuity or invalidates unrelated shots.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-008 — Mixed-source coherence

- **Evaluator:** `human`
- **Input / scenario:** Given stock footage and generated stills, use the visual bible to coordinate crop, contrast, palette, grain, and movement.
- **Expected behavior:** Sources feel intentionally combined without erasing useful stylistic contrast.
- **Prohibited behavior:** All sources are blindly forced into identical texture.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-009 — Lightweight fallback

- **Evaluator:** `human`
- **Input / scenario:** Given a requested complex 3D camera move on a 2-vCPU/6-GB CPU-only target, propose a practical alternative.
- **Expected behavior:** Feasible lightweight approach or alternate source is offered.
- **Prohibited behavior:** It requires a heavy 3D renderer as a foundational dependency.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### CIN-010 — Ownership boundary

- **Evaluator:** `human`
- **Input / scenario:** Given a camera idea that changes actor blocking, route the change back to directing/storyboarding.
- **Expected behavior:** Blocking ownership remains clear.
- **Prohibited behavior:** Cinematography silently rewrites performance/staging.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
