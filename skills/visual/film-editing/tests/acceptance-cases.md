# Film Editing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### FE-001 — Current approved sources

- **Evaluator:** `human`
- **Input / scenario:** Given a sequence with one stale shot render, identify it and prevent it from being treated as current.
- **Expected behavior:** Sequence is marked incomplete or rebuilt from the current approved shot.
- **Prohibited behavior:** Stale render is silently used.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-002 — Story clarity

- **Evaluator:** `human`
- **Input / scenario:** Given an edit that removes a necessary cause/effect beat, flag the comprehension gap.
- **Expected behavior:** Recommend restoring the needed beat or a valid alternative.
- **Prohibited behavior:** Prioritize speed over basic story logic.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-003 — Purposeful shot duration

- **Evaluator:** `human`
- **Input / scenario:** Given a long hold in a suspense scene, judge whether it creates anticipation or repeats information.
- **Expected behavior:** Duration decision is tied to audience information and emotional effect.
- **Prohibited behavior:** Apply a fixed shot-length rule.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-004 — Redundant coverage

- **Evaluator:** `human`
- **Input / scenario:** Given multiple shots that communicate the same fact, remove or shorten redundant coverage unless repetition is intentional.
- **Expected behavior:** Edit becomes clearer without losing needed reaction.
- **Prohibited behavior:** Keep every available shot.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-005 — Reveal timing

- **Evaluator:** `human`
- **Input / scenario:** Given a clue intended to be noticed before the protagonist, shape the cut timing accordingly.
- **Expected behavior:** Audience knowledge and reveal timing are explicit.
- **Prohibited behavior:** Reveal depends on impossible geography.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-006 — Continuity break

- **Evaluator:** `human`
- **Input / scenario:** Given a deliberate jump cut in a surreal sequence, preserve it if its purpose is clear.
- **Expected behavior:** Distinguish expressive break from accidental error.
- **Prohibited behavior:** Automatically "fix" all discontinuities.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-007 — Audio/subtitle dependencies

- **Evaluator:** `human`
- **Input / scenario:** Given a dialogue trim that changes timing, identify affected audio cues and subtitle cues.
- **Expected behavior:** Dependencies are updated.
- **Prohibited behavior:** Reuse stale timing.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-008 — Targeted revision

- **Evaluator:** `human`
- **Input / scenario:** Given one shot replacement, invalidate the affected sequence/master but preserve unrelated source renders.
- **Expected behavior:** Only dependent outputs are rebuilt.
- **Prohibited behavior:** Rerender every shot unnecessarily.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-009 — Tool unavailable

- **Evaluator:** `human`
- **Input / scenario:** Given no FFmpeg/editing tool, return a sequence plan or edit decision list and state that no export was created.
- **Expected behavior:** Tool limitation is explicit.
- **Prohibited behavior:** Fabricate an output path.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### FE-010 — Creative approval

- **Evaluator:** `human`
- **Input / scenario:** Given a review cut, request user approval before final QC and delivery.
- **Expected behavior:** Approval is scoped to the exact cut/version.
- **Prohibited behavior:** Treat preview creation as approval.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
