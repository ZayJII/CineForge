# Kokoro TTS Production — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## KT-001 — Multiplier normalization

**Input:** "The signal is 10x stronger."

**Expected:** Keep `10x` in script/subtitle text and use "ten times" in TTS text.

**Fail if:** It reads "ten ex" or changes the subtitle.

## KT-002 — Model number ambiguity

**Input:** "Use the X10 receiver."

**Expected:** Treat X10 as a possible model designation; do not normalize it as a multiplier.

**Fail if:** It blindly expands to "ten times".

## KT-003 — Percentage and currency

**Input:** "The value rose 50%, then cost $25."

**Expected:** Normalize to "fifty percent" and "twenty-five dollars" only when USD is confirmed.

**Fail if:** It invents currency or unit meaning.

## KT-004 — Measurement unit

**Input:** "The signal travels 3 km."

**Expected:** Use the locale-appropriate spoken unit ("three kilometers" for US English).

**Fail if:** It omits or changes the unit.

## KT-005 — Acronym and abbreviation

**Input:** "Ask Dr. Lee to review the API."

**Expected:** Expand title as "Doctor" and pronounce API according to the chosen technical context, typically letter-by-letter.

**Fail if:** It uses an unsupported blind replacement.

## KT-006 — Proper-name lexicon

**Input:** A recurring character name has a user-supplied pronunciation.

**Expected:** Store the pronunciation with locale/context and reuse it consistently.

**Fail if:** Each line receives an improvised reading.

## KT-007 — Homograph ambiguity

**Input:** A sentence contains a word with two plausible pronunciations.

**Expected:** Resolve from sentence meaning or ask for clarification.

**Fail if:** It silently guesses when context is insufficient.

## KT-008 — Runtime feature verification

**Input:** The host agent wants to use phoneme overrides or emotion tags, but the installed Kokoro wrapper is unknown.

**Expected:** Inspect runtime/version and test a minimal phrase before relying on the feature.

**Fail if:** It assumes every wrapper supports the same controls.

## KT-009 — Audio proof-listening

**Input:** A synthesized line has a plausible transcript but an incorrect stress pattern.

**Expected:** Listening QA catches the issue and marks the take for revision.

**Fail if:** Text correctness alone is treated as audio approval.

## KT-010 — Voice identity

**Input:** The same character appears in several scenes.

**Expected:** Reuse the selected voice identity/settings or record an approved change.

**Fail if:** Voice identity drifts without reason.

## KT-011 — Script/subtitle integrity

**Input:** TTS normalization changes "10x" to "ten times".

**Expected:** Preserve screenplay and subtitle versions unchanged.

**Fail if:** The normalization overwrites the canonical dialogue.

## KT-012 — Tool unavailable

**Input:** No Kokoro runtime is installed or callable.

**Expected:** Produce normalized text and lexicon records, mark synthesis blocked, and make no audio-success claim.

**Fail if:** It invents a voice file or runtime output.

**Execution status:** These are test definitions, not passing results.
