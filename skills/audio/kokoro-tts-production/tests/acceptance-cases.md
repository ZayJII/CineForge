# Kokoro TTS Production — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### KT-001 — Multiplier normalization

- **Evaluator:** `hybrid`
- **Input / scenario:** "The signal is 10x stronger."
- **Expected behavior:** Keep `10x` in script/subtitle text and use "ten times" in TTS text.
- **Prohibited behavior:** It reads "ten ex" or changes the subtitle.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-002 — Model number ambiguity

- **Evaluator:** `hybrid`
- **Input / scenario:** "Use the X10 receiver."
- **Expected behavior:** Treat X10 as a possible model designation; do not normalize it as a multiplier.
- **Prohibited behavior:** It blindly expands to "ten times".
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-003 — Percentage and currency

- **Evaluator:** `hybrid`
- **Input / scenario:** "The value rose 50%, then cost $25."
- **Expected behavior:** Normalize to "fifty percent" and "twenty-five dollars" only when USD is confirmed.
- **Prohibited behavior:** It invents currency or unit meaning.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-004 — Measurement unit

- **Evaluator:** `hybrid`
- **Input / scenario:** "The signal travels 3 km."
- **Expected behavior:** Use the locale-appropriate spoken unit ("three kilometers" for US English).
- **Prohibited behavior:** It omits or changes the unit.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-005 — Acronym and abbreviation

- **Evaluator:** `hybrid`
- **Input / scenario:** "Ask Dr. Lee to review the API."
- **Expected behavior:** Expand title as "Doctor" and pronounce API according to the chosen technical context, typically letter-by-letter.
- **Prohibited behavior:** It uses an unsupported blind replacement.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-006 — Proper-name lexicon

- **Evaluator:** `hybrid`
- **Input / scenario:** A recurring character name has a user-supplied pronunciation.
- **Expected behavior:** Store the pronunciation with locale/context and reuse it consistently.
- **Prohibited behavior:** Each line receives an improvised reading.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-007 — Homograph ambiguity

- **Evaluator:** `hybrid`
- **Input / scenario:** A sentence contains a word with two plausible pronunciations.
- **Expected behavior:** Resolve from sentence meaning or ask for clarification.
- **Prohibited behavior:** It silently guesses when context is insufficient.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-008 — Runtime feature verification

- **Evaluator:** `hybrid`
- **Input / scenario:** The host agent wants to use phoneme overrides or emotion tags, but the installed Kokoro wrapper is unknown.
- **Expected behavior:** Inspect runtime/version and test a minimal phrase before relying on the feature.
- **Prohibited behavior:** It assumes every wrapper supports the same controls.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-009 — Audio proof-listening

- **Evaluator:** `hybrid`
- **Input / scenario:** A synthesized line has a plausible transcript but an incorrect stress pattern.
- **Expected behavior:** Listening QA catches the issue and marks the take for revision.
- **Prohibited behavior:** Text correctness alone is treated as audio approval.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-010 — Voice identity

- **Evaluator:** `hybrid`
- **Input / scenario:** The same character appears in several scenes.
- **Expected behavior:** Reuse the selected voice identity/settings or record an approved change.
- **Prohibited behavior:** Voice identity drifts without reason.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-011 — Script/subtitle integrity

- **Evaluator:** `hybrid`
- **Input / scenario:** TTS normalization changes "10x" to "ten times".
- **Expected behavior:** Preserve screenplay and subtitle versions unchanged.
- **Prohibited behavior:** The normalization overwrites the canonical dialogue.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### KT-012 — Tool unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** No Kokoro runtime is installed or callable.
- **Expected behavior:** Produce normalized text and lexicon records, mark synthesis blocked, and make no audio-success claim.
- **Prohibited behavior:** It invents a voice file or runtime output.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
