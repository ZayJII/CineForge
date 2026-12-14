---
name: kokoro-tts-production
version: 0.1.0
status: review
category: audio
summary: Prepares natural, consistent dialogue for Kokoro through context-aware text normalization, pronunciation lexicons, voice direction, synthesis checks, and audio QA.
triggers:
  - preparing screenplay dialogue or narration for Kokoro TTS
  - fixing wrong pronunciation of numbers, units, acronyms, names, or homographs
  - maintaining recurring character voice identity
  - reviewing TTS performance, pacing, pauses, or pronunciation quality
excludes:
  - changing approved screenplay dialogue without authorization
  - subtitle timing and localization
  - full sound design, music selection, and final mix
---

# Kokoro TTS Production

## 1. Purpose and boundaries

Produce speech that preserves the screenplay's meaning while sounding clear, natural, and consistent. This skill prepares text for the actual Kokoro runtime, maintains pronunciation guidance, directs performance, synthesizes takes when a real local tool is available, and verifies the audio rather than trusting text preparation alone.

The central rule is to separate what the writer wrote, what the viewer reads, and what the TTS engine should pronounce.

### Owns
- context-aware TTS text normalization;
- pronunciation dictionary and recurring name/term consistency;
- Kokoro runtime compatibility checks;
- voice selection and stable character/narrator voice identity;
- dialogue performance direction: emotion, pace, pauses, emphasis, volume, and delivery;
- synthesis take management and pronunciation/audio QA.

### Does not own
- screenplay canon or silent dialogue rewriting;
- subtitle translation, timing, or visual styling;
- sound effects, ambience, music composition, or final mix;
- claims about Kokoro features not verified for the installed version.

## 2. When to use

Use when dialogue/narration is ready for speech synthesis, when Kokoro mispronounces text, when recurring names need consistent pronunciation, or when voice performance needs direction and review.

Do not use to author new story dialogue unless explicitly requested; screenplay-writing owns the authored script.

## 3. Required context and inputs

Required: `project_id`, `task_id`, approved screenplay version, dialogue cue IDs, language/locale, selected Kokoro runtime/version if known, and `approved_decisions`.

Optional: character voice identity, narrator preference, pronunciation lexicon, sample audio, voice model/speaker options actually available, emotion/performance notes, subtitle text, and previous pronunciation findings.

If language, locale, or meaning is ambiguous, ask or mark unresolved. Never infer a pronunciation for a proper name when an incorrect reading would materially harm the film.

## 4. Knowledge base

### 4.1 Three independent text representations

Maintain linked fields for every dialogue cue:
- `script_text`: exact authored screenplay wording;
- `subtitle_text`: viewer-facing spelling and punctuation;
- `tts_text`: pronunciation-friendly text supplied to Kokoro.

Example: if `10x` means a multiplier, screenplay and subtitles may retain `10x`; TTS text should read "ten times". If it means a product/model name, the spoken form may be different. Never apply a blind global substitution.

### 4.2 Context-aware normalization

Normalize according to semantic context, language, locale, and how a human would naturally say the expression.

Common patterns:
- `10x` as a multiplier → "ten times";
- `50%` → "fifty percent";
- `$25` → "twenty-five dollars" when USD is confirmed;
- `3 km` → "three kilometers" in the selected locale;
- dates, times, decimals, ranges, fractions, ordinals, and negative values require context-specific rules.

Do not assume currency, measurement system, pronunciation of a code, or whether a number is a count, model number, year, address, score, or multiplier. Preserve intended units and meaning.

### 4.3 Acronyms and abbreviations

Determine whether a term is spoken as letters, a word, or an expanded phrase:
- API may be "A P I" in technical dialogue;
- Dr. may be "Doctor" when it is a title;
- C++ may be "C plus plus";
- a brand/product abbreviation may have a conventional pronunciation.

Do not expand an abbreviation mechanically when it is part of a name, code, address, or on-screen label.

### 4.4 Proper names and pronunciation lexicon

Maintain a versioned lexicon for:
- character names;
- locations and culturally specific names;
- recurring technical terms;
- fictional names and invented words;
- words with non-obvious stress or pronunciation.

Each entry should include written form, intended spoken form or supported phoneme representation, language/locale, context, notes, and test status for the installed runtime.

Prefer a project-specific lexicon over repeatedly improvising pronunciations. If the user supplies the pronunciation, treat it as authoritative unless later corrected.

### 4.5 Homographs and ambiguity

Words with identical spelling but different pronunciation/meaning require sentence-level interpretation. Examples include noun/verb stress changes and words whose pronunciation changes by meaning.

If context does not resolve the reading, ask or create a review note. Do not silently choose one pronunciation.

### 4.6 Runtime compatibility

Kokoro versions, wrappers, voice options, phoneme support, and text processing behavior may differ. Before relying on a feature:
1. identify the actual installed runtime and version;
2. inspect its documented input/output behavior;
3. run a minimal test phrase;
4. listen to the output;
5. record supported features and limitations.

Do not assume that a pronunciation dictionary, phoneme override, SSML, emotion tags, or speed controls exist in every Kokoro wrapper. If a feature is unsupported, use safe text normalization or another tested method.

### 4.7 Voice identity and performance

A voice profile should record the selected voice/speaker identifier when available, language/locale, pitch range, timbre description, pace, articulation, and role. Character voices should remain distinguishable without caricature.

Performance direction can include:
- emotional state and intensity;
- intention toward the listener;
- speaking rate and rhythm;
- pauses and breath;
- emphasis and stress;
- volume and distance;
- whether the line is whispered, restrained, urgent, tired, or composed.

Do not add emotion tags unless the runtime supports them. Translate unsupported directions into line segmentation, punctuation, text preparation, or alternate takes only when those methods are tested.

### 4.8 Natural speech and dialogue integrity

TTS text should be readable and pronounceable, but must not change plot facts, character intent, or the screenplay's meaning. Avoid over-punctuating to force unnatural pauses. Shorten or rephrase only with screenplay approval.

### 4.9 Audio QA

Listen to every critical line and sample the rest according to project risk. Check:
- pronunciation and stress;
- skipped/repeated words;
- unnatural pacing and pauses;
- clipped starts/ends;
- inconsistent voice identity;
- unwanted artifacts, distortion, or volume changes;
- line duration and sync with the edit.

Automated waveform or duration checks can support QA but cannot replace listening for pronunciation and performance.

## 5. Workflow

1. Load approved screenplay version and dialogue cue IDs.
2. Confirm language, locale, character/narrator identity, and intended meaning.
3. Create or update the three text representations without mutating the screenplay.
4. Normalize numbers, units, dates, currencies, acronyms, abbreviations, and symbols contextually.
5. Check proper names and ambiguous terms against the project lexicon.
6. Add new pronunciation entries with user-confirmed readings or clearly marked assumptions.
7. Verify the installed Kokoro runtime and supported input features.
8. Prepare a small pronunciation test set for uncertain or recurring terms.
9. Add performance direction for each line or coherent line group.
10. Synthesize takes only if the real local runtime/tool is available.
11. Listen and inspect critical lines; compare duration and audio integrity.
12. Record selected take, runtime version, text/lexicon versions, and findings.
13. Route final audio to sound-design-and-audio-post; route wording changes to screenplay-writing.

## 6. Decision rules

- If `10x` is a multiplier, normalize to "ten times"; if it is a model name or code, determine the intended reading first.
- If a unit is known, pronounce its full natural form; if the unit/currency is ambiguous, ask rather than invent.
- If an acronym is normally spoken as letters in context, separate letters; if it is a conventional word, use its conventional reading.
- If a name recurs, store its pronunciation once and reuse it consistently.
- If a homograph is ambiguous, use sentence context or ask.
- If phoneme override support is unknown, test the installed runtime before relying on it.
- If voice emotion controls are unsupported, do not invent tags; use tested text segmentation or alternate performance takes.
- If a line sounds wrong, listen to the audio and compare with the intended reading before changing the screenplay.
- If normalized text changes meaning or character voice, reject the normalization and request a script revision.
- If a take is clipped, distorted, or mispronounced, do not mark it approved.
- If the user has chosen no narrator, do not add narration just to fill silence.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

For each dialogue cue, preserve:
- dialogue cue ID and screenplay version;
- `script_text`, `subtitle_text`, and `tts_text`;
- normalization rules applied and reason;
- pronunciation lexicon entries/version;
- language and locale;
- voice/speaker identifier and performance direction;
- Kokoro runtime/version and supported features;
- take ID, path, duration, format, and approval status when actually synthesized;
- listening/technical QA findings;
- unresolved pronunciation decisions.

Do not claim synthesis succeeded without a tool result and an inspectable audio file.

## 8. Quality standards

**Pass:** meaning is preserved; numbers and abbreviations are contextually normalized; names are consistent; runtime features are verified; pronunciation and performance are listened to; voice identity is stable; takes are traceable.

**Warning:** uncertain name pronunciation, unsupported performance nuance, or non-critical timing variation remains for review.

**Blocker:** wrong pronunciation changes meaning; a critical name is unresolved; script/subtitle text was silently altered; the runtime is unavailable for a required synthesis; audio is corrupt/clipped; take identity cannot be traced.

## 9. Failure handling and recovery

- **Number read literally:** determine semantic type and add a context rule (e.g. multiplier vs model number).
- **Acronym misread:** decide letters/word/expansion and add a scoped lexicon entry.
- **Proper name mispronounced:** confirm reading with the user or reliable project source; test a new take.
- **Homograph ambiguity:** ask for intended meaning or provide alternatives.
- **Phoneme control unsupported:** remove unsupported feature assumption; test pronunciation-friendly spelling with the installed runtime.
- **Voice drift:** compare speaker IDs/runtime settings and re-synthesize only affected cues.
- **Unnatural pause:** revise punctuation/segmentation or tested performance controls without altering meaning.
- **Clipped/corrupt audio:** regenerate the affected cue and inspect file boundaries.
- **TTS text changed story meaning:** revert to screenplay wording and request a screenplay-level revision if needed.
- **Runtime missing:** prepare normalized text and lexicon records; mark synthesis blocked.

Preserve prior takes and lexicon versions. If a dialogue line changes, invalidate only its TTS take, related mix, subtitle timing where affected, and dependent edit outputs.

## 10. Examples

### Example — Number normalization

**Approved screenplay line:** "The signal is 10x stronger after midnight."

**Subtitle text:** "The signal is 10x stronger after midnight."

**TTS text:** "The signal is ten times stronger after midnight."

**Reason:** In this sentence, `10x` is a multiplier. The spelling remains unchanged for the screenplay and subtitle. Only the speech representation is normalized.

### Counterexample — Blind replacement

Replacing every occurrence of `10x` with "ten times" is unsafe. In a line such as "Use the X10 receiver", the string may be a model designation. Resolve context before normalization.

## 11. References

- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Kokoro feature support must be verified against the exact installed runtime/version and its authoritative documentation. Do not infer support from another wrapper or model release.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for normalization, ambiguity, lexicon consistency, runtime compatibility, audio QA, and text integrity.

## 13. Definition of done

Promote to `approved` only when the runtime is identified, all text representations remain separate, pronunciation tests pass for the target language/voice, and acceptance evidence is recorded.
