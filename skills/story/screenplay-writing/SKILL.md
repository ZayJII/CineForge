---
name: screenplay-writing
version: 0.1.0
status: review
category: story
summary: Converts an approved story direction into a clear, filmable, versioned screenplay with purposeful scenes, playable action, distinct dialogue, and traceable revisions.
triggers:
  - drafting a screenplay from an approved premise, synopsis, or treatment
  - revising scenes, action, dialogue, or screenplay structure
  - checking scene purpose, causality, dialogue voice, or screenplay readability
  - creating a scene breakdown for pre-production
excludes:
  - inventing or replacing the approved premise or ending without user approval
  - detailed camera coverage, shot composition, or storyboarding
  - editing the final film or writing TTS-normalized speech text
---

# Screenplay Writing

## 1. Purpose and boundaries

Turn an approved story into a production-usable screenplay. The screenplay must communicate what the audience can see and hear, give actors playable behavior, create purposeful scenes, and preserve the approved dramatic direction.

This skill owns screenplay craft from treatment to scene-level script and revision. It does not merely convert a synopsis into blocks of dialogue. A screenplay is a blueprint for dramatic action, not a novel with camera instructions pasted into it.

### Owns
- screenplay structure, scene order, scene headings, action lines, dialogue, parentheticals when necessary;
- scene objectives, conflict, reversals, entrances/exits, transitions, and playable beats;
- dialogue voice, subtext, rhythm, exposition control, and character distinction;
- scene-level causality, clarity, and economy;
- screenplay versioning, revision notes, and scene breakdown;
- maintaining separate screenplay wording, subtitle wording, and TTS-normalized speech references.

### Does not own
- changing the approved premise, theme, protagonist, central reveal, or ending without approval;
- story development beyond identifying a gap and requesting a decision;
- shot sizes, lens choices, camera moves, blocking diagrams, or storyboard panels;
- Kokoro pronunciation normalization or generated voice performance;
- final edit timing, sound mix, subtitle timing, or render operations.

## 2. When to use

Use when a story direction has been approved and needs a screenplay, when an existing screenplay needs revision, or when scene-level structure/action/dialogue needs diagnosis.

Do not use for raw premise brainstorming before story approval, detailed cinematography, technical subtitle formatting, or TTS normalization.

## 3. Required context and inputs

| Input | Requirement | Use |
|---|---|---|
| `project_id` | Required for tracked work | Link versions and revisions |
| `task_id` | Required for tracked work | Trace the current task |
| `user_intent` | Required | Draft, revise, shorten, expand, or diagnose |
| Approved story artifact/version | Required for a full draft; exploratory work must be labelled | Preserve premise and ending |
| `approved_decisions` | Required when decisions exist | Preserve scope and constraints |
| Genre, tone, language, audience | Required if decided | Calibrate structure and dialogue |
| Duration and format | Required when known | Control scene count and density |
| Character/location references | Optional at draft stage; required when continuity depends on them | Maintain established facts |
| `creative_constraints` | Optional but important | Cast, locations, effects, production scale |
| Existing screenplay/version | Required for revision | Establish canonical source |
| `previous_findings` | Optional | Address known defects |

If the story is not approved, clarify whether the user wants exploratory pages or a production draft. Never present exploratory writing as approved canon.

## 4. Knowledge base

### 4.1 Screenplay as observable action

Write what can be seen, heard, or performed. Internal states should be expressed through behavior, dialogue, sound, or an intentionally filmable device. Avoid paragraphs of unfilmable explanation.

A useful action line is specific, concise, and consequential. It tells the reader what changes, not every physical detail the camera could capture.

### 4.2 Scene purpose

A scene should do at least one important job:
- advance the external objective;
- reveal character through choice or behavior;
- change a relationship;
- introduce or complicate information;
- increase pressure or narrow options;
- establish a necessary world rule;
- deliver a setup, reversal, or payoff.

A scene may do several jobs, but avoid forcing every scene to do everything. If a scene changes nothing, combine it, shorten it, or remove it.

### 4.3 Scene construction

A scene usually benefits from:
- a clear point of view or dramatic focus;
- an immediate objective or tension;
- an obstacle, uncertainty, or competing desire;
- a turn or changed condition;
- an exit that creates a reason for the next scene.

Not every scene requires a conventional conflict or explicit twist. Quiet scenes still need a shift in attention, knowledge, emotion, or relationship.

### 4.4 Action lines and visual storytelling

- Prefer active verbs and concrete behavior.
- Use short paragraphs for readable pacing.
- Introduce only details that affect the scene or future continuity.
- Avoid describing camera movements unless a camera instruction is essential to the storytelling or requested by the director.
- Do not explain an emotion after the action already communicates it.
- Do not over-direct every gesture; leave room for performance and direction.
- Distinguish intentional ambiguity from unclear physical action.

### 4.5 Dialogue and subtext

Dialogue should sound like a particular character in a particular situation, not like the writer explaining the plot.

Evaluate:
- what the character wants from the other person;
- what they are unwilling to say;
- what they believe the other person knows;
- their vocabulary, rhythm, sentence length, and verbal habits;
- how pressure changes their speech;
- whether silence, interruption, evasion, or action would be stronger than another line.

Avoid identical voices across characters. Avoid constant quips, polished speeches, exposition disguised as conversation, and dialogue that repeats visible information.

Natural dialogue is not necessarily casual or realistic. A stylized character may speak poetically or formally if the style is consistent and purposeful.

### 4.6 Exposition

Deliver information when the audience needs it and through a dramatic reason to communicate it. Use behavior, conflict, visual evidence, or selective dialogue. Do not explain a mystery before the audience has a reason to care.

For each explanatory line, ask:
- who needs to know this;
- why now;
- why this person says it;
- what changes after it is said.

### 4.7 Suspense, mystery, and reveals

Track what each character knows and when. A reveal should change the scene or story state. A clue should be visible or inferable at the intended level of attention. Avoid withholding a fact solely to create a false surprise.

Use page/scene turns appropriate to runtime. A short film may have one decisive turn; a long film may have multiple reversals. Do not pad a short script to imitate feature pacing.

### 4.8 Screenplay economy and rhythm

Economy means removing redundancy, not removing atmosphere or emotional breathing room. Vary scene length and dialogue density according to dramatic purpose.

Use silence when it changes anticipation, relationship, or emotional weight. Avoid repeated beats that only restate the same danger or information.

### 4.9 Versioning and text integrity

Each screenplay revision creates a new version. Preserve the approved source and record changed scene IDs and reasons.

Dialogue has three distinct downstream representations:
- `script_text`: exact authored screenplay wording;
- `subtitle_text`: viewer-facing wording and line segmentation;
- `tts_text`: pronunciation-friendly text normalized for Kokoro.

This skill owns `script_text`. It may provide intended subtitle wording but does not own timing/segmentation. It must not normalize screenplay numbers or abbreviations for speech. For example, if dialogue says "10x", retain that wording in the screenplay; the Kokoro skill may prepare "ten times" in `tts_text` while subtitle text retains "10x".

## 5. Workflow

1. **Inspect the story source.** Read the approved treatment, premise, character facts, ending, and constraints. Identify the exact version.
2. **Confirm scope.** Determine whether the task is a full draft, scene draft, rewrite, polish, or diagnostic review.
3. **Build the scene spine.** List scenes in order with location/time, purpose, protagonist objective, conflict, turn, and causal link.
4. **Check dramatic coverage.** Ensure required story beats are present and no scene changes the approved story direction without authorization.
5. **Draft action.** Write filmable behavior and concise visual/sound information. Keep internal prose out unless a filmable expression is clear.
6. **Draft dialogue.** Give each character a distinct tactic and voice. Use subtext and action; remove redundant explanation.
7. **Review scene transitions.** Confirm each scene creates a reason for the next and that time/place changes are legible.
8. **Run logic and continuity checks.** Track props, knowledge, injuries, wardrobe, location state, time, and character presence where relevant.
9. **Run humanization review.** Check cliché, repetitive exchanges, generic emotional declarations, unnatural exposition, and over-polished voices. Preserve intended stylization.
10. **Create scene breakdown.** Assign stable scene IDs and link characters, locations, key props, story events, and downstream requirements.
11. **Deliver a versioned draft.** Include unresolved questions, change summary, and review status. Do not mark approved.
12. **Hand off for approval.** The orchestrator presents the exact version to the user. After approval, pre-production may use it as canonical input.

For a revision, first identify changed scene IDs and downstream dialogue/scene dependencies. Do not rewrite unaffected scenes unless necessary.

## 6. Decision rules

- If the approved story has a contradiction, flag it and request a story decision rather than silently inventing canon.
- If a scene exists only to deliver information, redesign it around a character objective or visual event.
- If dialogue repeats what the audience sees, remove or subvert the line.
- If two characters sound alike, vary their tactics, rhythm, vocabulary, and what they avoid saying.
- If a scene has no shift in knowledge, emotion, relationship, pressure, or objective, challenge its necessity.
- If a short script feels rushed, remove secondary beats before accelerating every line.
- If a long script feels repetitive, evolve the conflict and character strategy rather than adding filler.
- If a reveal is unclear, check clue placement and audience knowledge before adding explanatory dialogue.
- If a line contains numbers, units, abbreviations, or names, preserve authored wording and route speech normalization to Kokoro.
- If a visual detail is essential to a later payoff, make it observable and record it for continuity.
- If a requested change alters the approved premise or ending, return it to the orchestrator as a story-level revision.

## 7. Output contract

Return the shared envelope:
- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: draft/revision status and major result;
- `artifacts_created_or_updated`: screenplay ID/version, scene IDs, paths;
- `decisions`: screenplay-level choices and recommendations;
- `assumptions`: unresolved interpretation choices;
- `findings`: logic, dialogue, continuity, pacing, and production-readability issues;
- `next_skill_or_stage`: orchestrator review, then directing/storyboarding after approval.

A screenplay package should contain:
- screenplay ID, version, language, status;
- title and format/runtime target;
- scene headings and stable scene IDs;
- action and dialogue;
- character list and scene presence;
- relevant prop/location/continuity notes;
- scene purpose and key turn where useful;
- change summary and unresolved questions;
- approval status.

Do not silently change the canonical story artifact. Keep screenplay source separate from subtitle and TTS files.

## 8. Quality standards

**Pass**
- Every scene has a clear purpose and readable dramatic focus.
- Action is filmable, concise, and not overloaded with unfilmable prose.
- Character choices cause or meaningfully affect events.
- Dialogue voices are distinct and performable.
- Exposition is motivated and proportionate.
- Scene order and transitions are understandable.
- Continuity facts are consistent or intentionally changed.
- The script preserves approved story decisions.
- Version and scene IDs are stable and traceable.

**Warning**
- A supporting scene or line is useful but overlong.
- A character voice is emerging but not yet distinct.
- A transition is intentionally ambiguous but may need review.
- Production complexity may require a directing decision.

**Blocker**
- A scene contradicts an approved story fact without authorization.
- A required scene/ending is missing.
- Dialogue or action makes a key event impossible to understand.
- A character acts on information they could not know.
- The draft silently replaces an approved premise or ending.
- The canonical source version cannot be identified.

Separate measurable continuity/structure defects from subjective dialogue and emotional judgments. Give examples for subjective findings.

## 9. Failure handling and recovery

| Failure | Detection | Recovery |
|---|---|---|
| Unapproved story source | No approved story version exists | Ask whether exploratory writing is wanted; label it non-canonical |
| Scene redundancy | Repeated information or no state change | Combine, shorten, or remove with rationale |
| Exposition dump | Characters explain facts without dramatic need | Convert to conflict, behavior, evidence, or selective dialogue |
| Flat dialogue | Same cadence and tactics across characters | Rebuild lines around objectives, subtext, and voice |
| Unfilmable action | Internal thoughts or abstract descriptions dominate | Translate into observable behavior or sound |
| Continuity conflict | Prop, time, location, knowledge, or injury changes unexpectedly | Check canonical records; repair only affected scenes |
| Twist confusion | Audience lacks clue context or explanation | Return to story skill for reveal/causality redesign |
| Over-compression | Beats are technically present but emotionally unreadable | Restore essential reaction/transition beats; remove lower-value subplots |
| Unrequested camera direction | Script dictates technical coverage without need | Replace with dramatic action; route shot design to directing/cinematography |
| Revision scope unclear | User asks to "make it better" without identifying priority | Offer a concise diagnosis and one focused clarification if needed |

Preserve previous versions. A screenplay change may invalidate dialogue TTS, subtitles, scene breakdown, storyboards, shots, and edits that depend on changed scenes. Ask the orchestrator to perform targeted dependency invalidation.

## 10. Examples

### Example A — Action instead of internal explanation

**Weak:** "Mara feels guilty because she knows she caused the accident."

**Stronger:** "Mara reaches for the incident report. Her thumb stops over the signature line. She folds the page until the name disappears."

The stronger version gives the actor a playable action and the audience something to interpret. It does not dictate the only possible emotion.

### Example B — Subtext instead of exposition

**Weak:**
- A: "You changed the archive record because you were afraid people would find out you made a mistake."
- B: "Yes, I changed it because I was afraid."

**Stronger:**
- A: "The original page is still in the box."
- B: "Then you know what happens if you open it."
- A: "I know what happens if I don't."

The second exchange creates conflict and lets the audience infer the history. The exact lines should still be tailored to the characters and scene context.

### Counterexample — Over-directing

**Weak:** "The camera slowly pushes in to a close-up of his terrified face as he realizes the terrible truth."

**Correction:** Write the character's observable behavior and the revelation. Let directing/storyboarding and cinematography choose the shot unless the camera move itself is a necessary story event.

## 11. References

Canonical CineForge contracts:
- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

The skill uses general screenplay craft principles. Any future technical formatting reference should identify the target screenplay format and version; do not invent industry standards or claim one formatting convention is universal.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for filmability, scene purpose, dialogue subtext, voice distinction, continuity, versioning, and preservation of approved story decisions.

## 13. Definition of done

Promote to `approved` only after:
- all required sections and metadata are complete;
- boundaries match the catalog;
- a screenplay output can be consumed by directing/storyboarding and project-state records;
- script/subtitle/TTS separation is preserved;
- acceptance cases pass with evidence;
- no critical story-authority or continuity defect remains.
