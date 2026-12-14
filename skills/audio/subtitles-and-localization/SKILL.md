---
name: subtitles-and-localization
version: 0.1.0
status: review
category: audio
summary: Creates readable, accurately timed subtitles and localized text while preserving dialogue meaning, character voice, and the screenplay/subtitle/TTS separation.
triggers:
  - creating subtitles or captions for a film
  - timing and segmenting dialogue for an approved edit
  - translating or localizing dialogue and on-screen text
  - reviewing subtitle readability, spelling, line breaks, or synchronization
excludes:
  - rewriting screenplay canon
  - Kokoro speech normalization or audio synthesis
  - final video encoding and legal rights review
---

# Subtitles and Localization

## 1. Purpose and boundaries

Create viewer-facing text that is accurate, readable, synchronized, and faithful to the film's meaning and character voice. Subtitles are not a transcript dump; they are timed visual language that must fit the viewer's reading time and the image.

### Owns
- subtitle text preparation, segmentation, line breaks, timing, and format output;
- translation and localization of dialogue and approved on-screen text;
- terminology, names, punctuation, reading speed, and consistency checks;
- subtitle QC against the actual edit and spoken audio.

### Does not own
- authored screenplay wording or story decisions;
- TTS normalization and pronunciation lexicon;
- final video rendering or codec settings;
- legal decisions about third-party text/assets.

## 2. When to use

Use when an approved screenplay or dialogue track needs subtitles, when a cut changes dialogue timing, or when localization/readability needs review.

## 3. Required context and inputs

Required: `project_id`, `task_id`, approved screenplay/dialogue source, language/locale, current edit version or timing reference, and `approved_decisions`.

Optional: audio takes, character names/pronunciations, glossary, target subtitle format, platform constraints, reading-speed policy, previous subtitle version, and QC findings.

If no final timing exists, create provisional segmentation but mark timing as draft. Do not pretend a subtitle is synchronized to an edit that does not exist.

## 4. Knowledge base

### 4.1 Subtitle text is not TTS text

Preserve three representations:
- `script_text`: authored screenplay wording;
- `subtitle_text`: viewer-facing text;
- `tts_text`: pronunciation-friendly speech input.

Subtitles may preserve symbols/numbers such as "10x" while TTS receives "ten times". Do not copy normalized TTS text into subtitles without checking the intended written form.

### 4.2 Segmentation and line breaks

Break text at natural linguistic units and meaningful pauses. Avoid splitting:
- articles from nouns;
- prepositions from their objects;
- names and titles;
- numbers from units;
- short phrases whose relationship is essential.

Prefer concise lines that can be read without competing with important visual information. Avoid excessive line changes and overly dense blocks.

### 4.3 Timing and reading speed

A subtitle should appear when the relevant speech or text begins and remain long enough to read, without lingering over unrelated action. Reading-speed targets depend on language, audience, platform, and accessibility requirements. Use the project's selected policy; do not invent one universal character-per-second value.

Avoid flashing very short cues or leaving long dialogue on screen after the speaker has moved to a different thought. Align subtitle timing with the actual audio/edit timeline.

### 4.4 Translation and localization

Translate meaning, intent, register, humor, idiom, and character voice rather than word order. Preserve plot-critical terms and deliberate ambiguity. Maintain a glossary for recurring names, places, invented terms, and technical vocabulary.

If a joke or idiom cannot translate literally, find a natural equivalent and document material changes. Do not silently change a clue, threat, or character relationship.

### 4.5 Punctuation and speaker identity

Use punctuation to support comprehension and speech rhythm, not to over-direct TTS. Distinguish speakers only when needed for clarity or accessibility. Follow the chosen subtitle convention consistently.

### 4.6 Captions versus subtitles

Subtitles primarily represent dialogue and relevant spoken content. Captions may also describe meaningful sound events for accessibility (e.g. "[door creaks]"). The project must state whether it needs subtitles, captions, or both.

Do not add sound labels that reveal information before the film intends to reveal it.

### 4.7 On-screen text and controlled overlays

Titles, signs, letters, and graphics should match approved wording. When readable text is critical, create it as a controlled graphic/overlay where practical instead of relying on AI-generated lettering. Verify spelling, placement, safe areas, and duration against the image.

## 5. Workflow

1. Load approved screenplay dialogue, subtitle glossary, and exact source version.
2. Determine language, locale, subtitle/caption type, and delivery format.
3. Preserve the authored script wording and create the viewer-facing subtitle text.
4. Segment dialogue into readable cues with natural line breaks.
5. Time cues against the actual audio and current edit.
6. Check reading speed, duration, overlap, and shot changes using the project's policy.
7. Localize idioms, names, humor, and terminology consistently.
8. Verify spelling, punctuation, speaker identity, and plot-critical ambiguity.
9. Compare subtitle text with spoken audio without copying TTS normalization blindly.
10. Inspect subtitle placement and safe areas against important visual content.
11. Export the requested subtitle format only if a real tool is available; otherwise provide a structured subtitle file draft.
12. Revalidate cues affected by any edit/audio revision and return the version to the orchestrator.

## 6. Decision rules

- If the viewer-facing spelling differs from TTS pronunciation, preserve the intended subtitle form.
- If dialogue is too long for the available time, segment at natural meaning boundaries or request an edit timing change; do not omit plot-critical meaning silently.
- If a line overlaps a visual clue, move the cue or adjust the edit only through approval.
- If localization changes a clue or ambiguity, flag it for story review.
- If an invented term recurs, use the approved glossary spelling.
- If reading-speed limits are unknown, label the result provisional and ask for the project's policy before final QC.
- If no final edit exists, do not claim frame-accurate timing.
- If subtitles obscure faces, clues, or action, adjust position or timing while respecting platform safe areas.
- If an edit changes dialogue timing, re-time only affected cues.
- If the audio differs from approved script, report the discrepancy rather than silently rewriting the screenplay.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Subtitle package fields:
- subtitle artifact ID/version and language/locale;
- source screenplay/dialogue version;
- edit/audio version used for timing;
- subtitle or caption type;
- cue IDs, start/end times, text, speaker label if applicable;
- glossary/terminology version;
- reading-speed and line-length measurements where available;
- format (e.g. SRT or WebVTT) and file path if actually created;
- unresolved translation/timing issues;
- approval and QC status.

## 8. Quality standards

**Pass:** text preserves meaning and voice; cues are readable; line breaks are natural; timing matches audio/edit; names and terminology are consistent; visual safe areas are respected.

**Warning:** a cue is slightly dense; localization has a non-critical stylistic alternative; timing is provisional.

**Blocker:** a plot-critical line is missing or mistranslated; cue timing is materially wrong; script/TTS normalization has corrupted written text; a clue is obscured; source version cannot be identified.

## 9. Failure handling and recovery

- **Overlong cue:** re-segment or request timing/shot adjustment.
- **Unnatural line break:** move the break to a linguistic boundary.
- **Reading speed too high:** shorten without changing meaning, extend timing, or request edit revision.
- **Subtitle/audio mismatch:** verify source versions and report the discrepancy.
- **Localization ambiguity:** offer alternatives and ask for story-owner approval.
- **Term inconsistency:** update glossary and affected cues.
- **Visual obstruction:** reposition or retime within safe areas.
- **Stale timing:** re-time only cues dependent on changed edit/audio.
- **No export tool:** provide SRT/VTT text as a draft and state no file was created.

## 10. Examples

### Example — Preserve written form while normalizing speech

**Screenplay:** "The signal is 10x stronger."

**Subtitle:** "The signal is 10x stronger."

**TTS:** "The signal is ten times stronger."

The subtitle remains compact and matches the authored line. The TTS representation is optimized for pronunciation. They are linked but not interchangeable.

## 11. References

- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Format details must be checked against the target SRT/WebVTT consumer and current platform requirements. Do not claim universal subtitle timing or reading-speed rules.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for segmentation, timing, localization, glossary consistency, script/TTS separation, and edit revision behavior.

## 13. Definition of done

Promote to `approved` only when subtitle cues are traceable to approved script and edit versions, timing is checked against actual media, and acceptance evidence is recorded.
