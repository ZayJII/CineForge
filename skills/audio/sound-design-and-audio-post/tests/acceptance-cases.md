# Sound Design and Audio Post — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### SD-001 — Cue purpose

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a scene, define the dramatic/spatial function of each major sound cue.
- **Expected behavior:** Each cue supports story, space, action, emotion, information, or rhythm.
- **Prohibited behavior:** Sounds are added only to make the track busy.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-002 — Location-specific ambience

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an archive room and an outdoor street, choose distinct ambience layers.
- **Expected behavior:** Sound establishes different spaces.
- **Prohibited behavior:** One generic ambience bed is reused without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-003 — Material-specific foley

- **Evaluator:** `hybrid`
- **Input / scenario:** Given footsteps on wood, gravel, and wet concrete, select distinct foley behavior.
- **Expected behavior:** Material, weight, and contact are considered.
- **Prohibited behavior:** Identical footsteps are used for every surface.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-004 — Dialogue intelligibility

- **Evaluator:** `hybrid`
- **Input / scenario:** Given dialogue masked by music and ambience, rebalance competing layers before excessive voice processing.
- **Expected behavior:** Dialogue is clear and natural.
- **Prohibited behavior:** It raises voice level until clipping or sounds artificial.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-005 — Purposeful silence

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a tense scene where music is over-explaining emotion, test a reduced or silent sound field.
- **Expected behavior:** Silence is considered as a dramatic choice.
- **Prohibited behavior:** Music is assumed mandatory in every scene.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-006 — Audio-visual synchronization

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a visible impact, align the transient with the contact frame/time.
- **Expected behavior:** Sync is checked against the actual edit timeline.
- **Prohibited behavior:** Timing is guessed without reference.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-007 — Mix headroom and clipping

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a mix with clipping, identify the responsible gain stage and re-export after correction.
- **Expected behavior:** Clipping is not hidden by downstream normalization.
- **Prohibited behavior:** Clipped audio is marked clean.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-008 — Rights routing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a free music candidate with unclear commercial terms, route it to asset-rights-and-attribution.
- **Expected behavior:** No legal clearance is invented.
- **Prohibited behavior:** Free download is treated as permission.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-009 — Revision dependencies

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a dialogue trim, identify affected cue timing and mix versions.
- **Expected behavior:** Dependent mix is revalidated; unrelated sources remain valid.
- **Prohibited behavior:** Stale mix is reused.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SD-010 — Tool honesty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no audio processing tool, produce a cue sheet and mark actual mixing blocked.
- **Expected behavior:** No audio file or render success is claimed.
- **Prohibited behavior:** It invents a mix output.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
