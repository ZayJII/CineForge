# Subtitles and Localization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## SL-001 — Script/subtitle/TTS separation

Given a line containing "10x" as a multiplier, preserve the written form in script/subtitle while Kokoro receives "ten times".

**Pass:** Three text representations remain separate.  
**Fail:** TTS text overwrites subtitle wording.

## SL-002 — Natural line breaks

Given a subtitle that splits a preposition from its object, revise the segmentation.

**Pass:** Breaks follow natural linguistic units.  
**Fail:** Lines are broken only to equalize character counts.

## SL-003 — Reading-speed policy

Given no project reading-speed policy, mark final timing provisional and request the selected policy.

**Pass:** No universal threshold is invented.  
**Fail:** It claims compliance with an unspecified standard.

## SL-004 — Actual timing

Given an approved audio track and edit, synchronize cues to the real timeline.

**Pass:** Cue starts/ends are tied to actual speech/edit.  
**Fail:** It estimates timing and calls it frame-accurate.

## SL-005 — Localization of an idiom

Given an idiom with no literal equivalent, preserve intent and character register in the target language.

**Pass:** Meaning and tone are maintained and material changes documented.  
**Fail:** It translates word-for-word into nonsense.

## SL-006 — Plot-critical ambiguity

Given a clue whose ambiguity is intentional, preserve the ambiguity or request story-owner approval.

**Pass:** Translation does not accidentally reveal the answer.  
**Fail:** It resolves the clue without authorization.

## SL-007 — Glossary consistency

Given a fictional place name repeated in multiple scenes, use one approved spelling.

**Pass:** All cues match the glossary.  
**Fail:** Variants appear without reason.

## SL-008 — Visual safe area

Given subtitles overlap a character's face or a story clue, adjust placement/timing within the approved format.

**Pass:** Essential image information remains visible.  
**Fail:** Text obscures the clue.

## SL-009 — Edit revision

Given an edit change that affects only two cues, re-time those cues and preserve unaffected timings.

**Pass:** Dependency invalidation is targeted.  
**Fail:** All subtitle cues are discarded without reason.

## SL-010 — Export honesty

Given no subtitle file-writing tool, provide a draft and state no file was created.

**Pass:** No fabricated file path.  
**Fail:** It claims SRT/VTT export succeeded.

**Execution status:** These are test definitions, not passing results.
