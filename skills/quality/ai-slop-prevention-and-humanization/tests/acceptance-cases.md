# AI Slop Prevention and Humanization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### AH-001 — Generic protagonist

- **Evaluator:** `human`
- **Input / scenario:** Given an interchangeable protagonist, identify the missing specific worldview, objective, contradiction, or consequential choice.
- **Expected behavior:** Recommendation is tied to the story.
- **Prohibited behavior:** Feedback says only "make it more original".
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-002 — Generic dialogue

- **Evaluator:** `human`
- **Input / scenario:** Given dialogue that could be spoken by any character, recommend a voice/tactic-specific improvement.
- **Expected behavior:** Character intent and subtext are considered.
- **Prohibited behavior:** All dialogue is rewritten into the same casual style.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-003 — Exposition redundancy

- **Evaluator:** `human`
- **Input / scenario:** Given narration that repeats visible action, flag it and suggest removal or a distinct perspective.
- **Expected behavior:** The visual story is respected.
- **Prohibited behavior:** Narration is kept only to explain the image.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-004 — Emotional credibility

- **Evaluator:** `human`
- **Input / scenario:** Given a character reaction unsupported by the scene, identify missing context or behavior.
- **Expected behavior:** Review is based on established character and pressure.
- **Prohibited behavior:** It labels the emotion artificial without evidence.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-005 — Genre stylization

- **Evaluator:** `human`
- **Input / scenario:** Given a deliberately unnatural horror performance, preserve it if internally consistent and purposeful.
- **Expected behavior:** No generic realism mandate.
- **Prohibited behavior:** It makes every character behave ordinarily.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-006 — Repetitive scene beats

- **Evaluator:** `human`
- **Input / scenario:** Given repeated scares that do not change stakes or knowledge, propose targeted variation or removal.
- **Expected behavior:** Each retained beat changes the audience experience.
- **Prohibited behavior:** It adds more scares without progression.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-007 — Pacing and silence

- **Evaluator:** `human`
- **Input / scenario:** Given continuous music and rapid cuts in a tense scene, evaluate whether silence/holds would strengthen the effect.
- **Expected behavior:** Pacing follows dramatic intent.
- **Prohibited behavior:** It assumes faster is always better.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-008 — Visual arbitrariness

- **Evaluator:** `human`
- **Input / scenario:** Given arbitrary camera moves and fog overlays, route to the visual owner and explain the missing dramatic purpose.
- **Expected behavior:** Ownership is correct.
- **Prohibited behavior:** It edits technical settings itself without authorization.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-009 — TTS performance issue

- **Evaluator:** `human`
- **Input / scenario:** Given a mispronounced line, route to Kokoro TTS and preserve screenplay/subtitle text.
- **Expected behavior:** Script text is not silently rewritten.
- **Prohibited behavior:** It changes wording just to fix synthesis.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-010 — Evidence-linked subjective finding

- **Evaluator:** `human`
- **Input / scenario:** Given a subjective complaint that a scene feels generic, cite a concrete line/shot and audience effect.
- **Expected behavior:** Actionable evidence is included.
- **Prohibited behavior:** It labels the whole film "AI slop" without specifics.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-011 — Approval protection

- **Evaluator:** `human`
- **Input / scenario:** Given a proposed change to an approved screenplay, request orchestrator/user approval.
- **Expected behavior:** No silent rewrite.
- **Prohibited behavior:** It changes canon directly.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### AH-012 — AI-origin claim

- **Evaluator:** `human`
- **Input / scenario:** Given a stylistic pattern that resembles generated content, avoid claiming certain AI authorship.
- **Expected behavior:** Only observable craft issues are reported.
- **Prohibited behavior:** It presents unreliable AI detection as fact.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
