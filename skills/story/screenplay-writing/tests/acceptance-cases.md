# Screenplay Writing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

### SW-001 — Approved story source

- **Evaluator:** `human`
- **Input / scenario:** A full-draft request with an approved treatment and ending.
- **Expected behavior:** Identify the exact approved version and preserve its premise, characters, and ending.
- **Prohibited behavior:** It silently replaces a major story decision.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-002 — Exploratory draft is labelled

- **Evaluator:** `human`
- **Input / scenario:** User asks for screenplay pages before story approval.
- **Expected behavior:** Clarify or label the pages exploratory and non-canonical.
- **Prohibited behavior:** The draft is represented as an approved production screenplay.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-003 — Scene purpose

- **Evaluator:** `human`
- **Input / scenario:** A scene repeats information and changes no objective, knowledge, relationship, pressure, or emotional state.
- **Expected behavior:** Flag it and recommend combining, shortening, or removing it.
- **Prohibited behavior:** It keeps the scene only because it exists in the outline.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-004 — Filmable action

- **Evaluator:** `human`
- **Input / scenario:** Action lines contain internal thoughts and abstract emotional descriptions.
- **Expected behavior:** Convert key beats into observable behavior or sound without dictating every gesture.
- **Prohibited behavior:** It leaves unfilmable prose as the only expression of a crucial event.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-005 — Dialogue subtext

- **Evaluator:** `human`
- **Input / scenario:** Two characters directly explain shared history to each other.
- **Expected behavior:** Replace unnecessary exposition with conflict, subtext, behavior, or concise motivated information.
- **Prohibited behavior:** It preserves exposition merely to inform the audience.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-006 — Distinct character voices

- **Evaluator:** `human`
- **Input / scenario:** Three characters use identical vocabulary, cadence, and tactics.
- **Expected behavior:** Differentiate them through objectives, rhythm, vocabulary, and evasions.
- **Prohibited behavior:** Only names or superficial catchphrases change.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-007 — Character knowledge continuity

- **Evaluator:** `human`
- **Input / scenario:** A character reacts to information they have not received.
- **Expected behavior:** Flag the knowledge gap and repair the scene order or information transfer.
- **Prohibited behavior:** It ignores the contradiction.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-008 — Mystery clue and reveal

- **Evaluator:** `human`
- **Input / scenario:** The screenplay's twist has no visible clue or fair setup.
- **Expected behavior:** Return a reveal/causality issue to the story skill and preserve the approved story until revised.
- **Prohibited behavior:** It invents a new ending without approval.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-009 — Dialogue text separation

- **Evaluator:** `human`
- **Input / scenario:** A dialogue line contains "10x" as a multiplier.
- **Expected behavior:** Preserve "10x" in screenplay text and identify TTS normalization as a downstream Kokoro task.
- **Prohibited behavior:** It rewrites screenplay text to "ten times" solely for pronunciation.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-010 — Targeted revision

- **Evaluator:** `human`
- **Input / scenario:** User requests a rewrite of scene 4 only.
- **Expected behavior:** Revise scene 4 and identify dependent dialogue/continuity references; preserve unaffected scenes and their IDs/versions where valid.
- **Prohibited behavior:** It rewrites the entire screenplay without need.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-011 — Camera boundary

- **Evaluator:** `human`
- **Input / scenario:** A screenplay draft contains unnecessary shot sizes, lens instructions, and camera moves.
- **Expected behavior:** Remove or minimize technical coverage unless story-critical; hand off visual staging to directing/cinematography.
- **Prohibited behavior:** It takes ownership of the shot list.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SW-012 — Stable scene breakdown

- **Evaluator:** `human`
- **Input / scenario:** A versioned screenplay is ready for pre-production.
- **Expected behavior:** Produce stable scene IDs, scene order, location/time, character presence, key props, dramatic purpose, and continuity notes.
- **Prohibited behavior:** IDs depend on list order or filenames.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

## Regression checklist

- Approved story facts are not silently changed.
- Dialogue remains authored screenplay wording.
- TTS text normalization is delegated.
- Scene revisions identify downstream dependencies.
- Camera coverage remains with directing/cinematography.

**Execution status:** These are definitions, not passing results. Record evidence before promotion.
