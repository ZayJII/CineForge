# Subtitles and Localization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### SL-001 — Script/subtitle/TTS separation

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a line containing "10x" as a multiplier, preserve the written form in script/subtitle while Kokoro receives "ten times".
- **Expected behavior:** Three text representations remain separate.
- **Prohibited behavior:** TTS text overwrites subtitle wording.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-002 — Natural line breaks

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a subtitle that splits a preposition from its object, revise the segmentation.
- **Expected behavior:** Breaks follow natural linguistic units.
- **Prohibited behavior:** Lines are broken only to equalize character counts.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-003 — Reading-speed policy

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no project reading-speed policy, mark final timing provisional and request the selected policy.
- **Expected behavior:** No universal threshold is invented.
- **Prohibited behavior:** It claims compliance with an unspecified standard.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-004 — Actual timing

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an approved audio track and edit, synchronize cues to the real timeline.
- **Expected behavior:** Cue starts/ends are tied to actual speech/edit.
- **Prohibited behavior:** It estimates timing and calls it frame-accurate.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-005 — Localization of an idiom

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an idiom with no literal equivalent, preserve intent and character register in the target language.
- **Expected behavior:** Meaning and tone are maintained and material changes documented.
- **Prohibited behavior:** It translates word-for-word into nonsense.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-006 — Plot-critical ambiguity

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a clue whose ambiguity is intentional, preserve the ambiguity or request story-owner approval.
- **Expected behavior:** Translation does not accidentally reveal the answer.
- **Prohibited behavior:** It resolves the clue without authorization.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-007 — Glossary consistency

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a fictional place name repeated in multiple scenes, use one approved spelling.
- **Expected behavior:** All cues match the glossary.
- **Prohibited behavior:** Variants appear without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-008 — Visual safe area

- **Evaluator:** `hybrid`
- **Input / scenario:** Given subtitles overlap a character's face or a story clue, adjust placement/timing within the approved format.
- **Expected behavior:** Essential image information remains visible.
- **Prohibited behavior:** Text obscures the clue.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-009 — Edit revision

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an edit change that affects only two cues, re-time those cues and preserve unaffected timings.
- **Expected behavior:** Dependency invalidation is targeted.
- **Prohibited behavior:** All subtitle cues are discarded without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### SL-010 — Export honesty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given no subtitle file-writing tool, provide a draft and state no file was created.
- **Expected behavior:** No fabricated file path.
- **Prohibited behavior:** It claims SRT/VTT export succeeded.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
