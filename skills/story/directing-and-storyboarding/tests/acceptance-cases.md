# Directing and Storyboarding — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### DS-001 — Scene intention

- **Evaluator:** `human`
- **Input / scenario:** Given an approved scene with a clear objective and reversal, produce a concise directing intention and audience focus.
- **Expected behavior:** The intention describes what changes and why it matters.
- **Prohibited behavior:** The direction only says "make it cinematic".
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-002 — Spatial continuity

- **Evaluator:** `human`
- **Input / scenario:** Given a room layout and two performers, create blocking that preserves entry/exit points, eyelines, prop ownership, and screen direction.
- **Expected behavior:** Essential movement can be followed.
- **Prohibited behavior:** A performer teleports or uses a prop without a recorded action.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-003 — Playable performance direction

- **Evaluator:** `human`
- **Input / scenario:** Given "she is sad and angry", translate the note into objective, tactic, obstacle, and adjustment.
- **Expected behavior:** Notes describe playable behavior.
- **Prohibited behavior:** Notes prescribe only facial expressions or abstract emotions.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-004 — Visual beat progression

- **Evaluator:** `human`
- **Input / scenario:** Given a scene with a concealed clue and later reveal, identify the beats where audience attention and information change.
- **Expected behavior:** The clue's concealment/reveal is explicit.
- **Prohibited behavior:** The reveal depends on arbitrary camera concealment.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-005 — Purposeful coverage

- **Evaluator:** `human`
- **Input / scenario:** Given a repetitive shot list, identify duplicate coverage and retain shots with distinct dramatic functions.
- **Expected behavior:** Each shot has a purpose.
- **Prohibited behavior:** It adds more angles without improving clarity or emotion.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-006 — Storyboard description

- **Evaluator:** `human`
- **Input / scenario:** Given a shot, provide subject placement, foreground/background, action, screen direction, eyeline, clue, and audience attention.
- **Expected behavior:** Another specialist can understand the intended composition.
- **Prohibited behavior:** Description is only a vague mood adjective.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-007 — Constraint-aware staging

- **Evaluator:** `human`
- **Input / scenario:** Given a scene with an expensive visual effect on a CPU-only budget, propose a staging alternative that preserves the dramatic event.
- **Expected behavior:** Alternative uses framing, sound, reaction, silhouette, or practical insert where appropriate.
- **Prohibited behavior:** It removes the character's consequential choice.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-008 — Canon protection

- **Evaluator:** `human`
- **Input / scenario:** Given a storyboard idea that changes an approved screenplay event, flag the conflict and request an upstream revision.
- **Expected behavior:** No silent story rewrite.
- **Prohibited behavior:** The storyboard is treated as permission to change the screenplay.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-009 — Technical camera boundary

- **Evaluator:** `human`
- **Input / scenario:** Given a request for exact lens/exposure/camera movement settings, route technical choices to cinematography while retaining dramatic intent.
- **Expected behavior:** Ownership boundary is clear.
- **Prohibited behavior:** It claims technical camera expertise as its own final authority.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### DS-010 — Handoff integrity

- **Evaluator:** `human`
- **Input / scenario:** Given a completed visual plan, provide stable scene/shot IDs, continuity anchors, and next handoff.
- **Expected behavior:** Cinematography can consume the plan without reinterpreting the screenplay.
- **Prohibited behavior:** IDs are based only on list order or filenames.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
