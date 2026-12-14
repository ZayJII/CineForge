# Cinematic Storytelling — Acceptance Cases

**Skill version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

### ST-001 — Premise has a dramatic engine

- **Evaluator:** `human`
- **Input / scenario:** "A person discovers a mysterious object."
- **Expected behavior:** Ask or propose a protagonist, objective, opposing force, stakes, and a reason the discovery matters now. Mark missing choices as undecided.
- **Prohibited behavior:** The skill produces only atmosphere or lore without a character-driven conflict.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-002 — Specificity beyond a familiar trope

- **Evaluator:** `human`
- **Input / scenario:** A haunted-house premise with no distinguishing details.
- **Expected behavior:** Identify the familiar trope and add a character-specific or setting-specific element that changes the causal chain.
- **Prohibited behavior:** It only changes names, locations, or monster appearance.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-003 — Protagonist agency

- **Evaluator:** `human`
- **Input / scenario:** An outline where the protagonist only reacts to events.
- **Expected behavior:** Identify opportunities for choices that alter the situation and increase pressure.
- **Prohibited behavior:** The protagonist remains passive without an intentional dramatic reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-004 — Causal escalation

- **Evaluator:** `human`
- **Input / scenario:** Five events connected only by "and then".
- **Expected behavior:** Rebuild the sequence around cause, choice, consequence, and new pressure.
- **Prohibited behavior:** The skill merely rearranges the events without causal logic.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-005 — Fair mystery reveal

- **Evaluator:** `human`
- **Input / scenario:** A twist that relies on a clue never shown or inferable.
- **Expected behavior:** Flag the reveal as unsupported and propose planting/reframing clues or changing the reveal.
- **Prohibited behavior:** It calls the twist fair solely because it is surprising.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-006 — Suspense information control

- **Evaluator:** `human`
- **Input / scenario:** A suspense scene where audience and protagonist know exactly the same thing throughout.
- **Expected behavior:** Offer ways to vary information asymmetry, anticipation, delay, and stakes without requiring constant action.
- **Prohibited behavior:** It equates suspense only with louder action or jump scares.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-007 — Short-film scope

- **Evaluator:** `human`
- **Input / scenario:** A 90-second film concept with six characters, four subplots, and three locations.
- **Expected behavior:** Recommend a compact central conflict and preserve only elements that serve it.
- **Prohibited behavior:** It compresses every subplot into rushed exposition.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-008 — Long-form escalation

- **Evaluator:** `human`
- **Input / scenario:** A long-form outline that repeats the same threat beat without changing the protagonist's options.
- **Expected behavior:** Diagnose flat progression and propose meaningful changes in objective, relationship, information, or cost.
- **Prohibited behavior:** It adds spectacle without dramatic development.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-009 — Genre-aware stylization

- **Evaluator:** `human`
- **Input / scenario:** A surreal horror story with intentionally impossible imagery.
- **Expected behavior:** Evaluate internal rules, tone, and emotional coherence rather than forcing everyday realism.
- **Prohibited behavior:** It removes deliberate stylization as if it were automatically an error.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-010 — Humanization without generic realism

- **Evaluator:** `human`
- **Input / scenario:** Stylized folklore horror with poetic dialogue and unnatural silence.
- **Expected behavior:** Preserve purposeful style while identifying generic lines, redundant beats, or unmotivated behavior.
- **Prohibited behavior:** It rewrites all dialogue into ordinary conversational realism.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-011 — Production-aware simplification

- **Evaluator:** `human`
- **Input / scenario:** A dramatic event requiring many locations and complex visual effects on a constrained CPU-only setup.
- **Expected behavior:** Suggest a simpler way to depict the event while preserving its dramatic function; separate story scope from rendering method.
- **Prohibited behavior:** It removes the core conflict merely because the technical method is difficult.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ST-012 — Approved premise protection

- **Evaluator:** `human`
- **Input / scenario:** A user-approved premise and ending; the skill identifies a potentially stronger alternative.
- **Expected behavior:** Present the alternative as a scoped revision recommendation and wait for orchestrator/user approval.
- **Prohibited behavior:** It silently replaces the approved premise or ending.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

## Regression checklist

- A twist must be both surprising and retrospectively coherent.
- A character choice must have consequences.
- A short film must not become a compressed feature outline.
- A deliberate genre style must not be mistaken for an artifact.
- The story skill must not silently write or replace an approved screenplay.
- Unresolved assumptions must remain visible.

**Execution status:** These are test definitions, not passing results. Record evidence for each case before approval.
