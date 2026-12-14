---
name: film-editing
version: 0.1.0
status: review
category: visual
summary: Shapes approved shot material into a coherent film through sequence structure, rhythm, transitions, continuity, and purposeful pacing.
triggers:
  - assembling shots into scenes or a film sequence
  - reviewing pacing, shot order, transitions, and story clarity
  - revising an edit after creative review
  - diagnosing repetition, confusing continuity, or weak visual rhythm
excludes:
  - rewriting screenplay canon without approval
  - generating or repairing source assets
  - sound mixing, subtitle authoring, and final encoding implementation
---

# Film Editing

## 1. Purpose and boundaries

Shape the film's meaning and emotional rhythm by selecting, ordering, timing, and transitioning approved shots. Editing is not merely joining clips: it controls information, point of view, tension, performance, rhythm, and the relationship between image and sound.

### Owns
- sequence and scene assembly plans;
- shot selection/order, trims, transitions, montage, rhythm, and pacing;
- continuity and screen-direction review in the edit;
- clarity of visual storytelling and information release;
- revision decisions and edit decision records.

### Does not own
- screenplay canon, story premise, or unapproved scene changes;
- camera/lighting design, visual bible, or asset rights;
- dialogue synthesis, sound design/mix, subtitle creation, or codec engineering.

## 2. When to use

Use when approved shot outputs exist and need assembling, when a sequence needs pacing/clarity review, or when a creative revision affects edit structure.

## 3. Required context and inputs

Required: `project_id`, `task_id`, approved screenplay version, scene/shot IDs, current shot renders/previews, output profile, and `approved_decisions`.

Optional: directing/cinematography intent, audio plan, subtitle plan, previous edit version, QC findings, and render/cache status.

Do not assemble stale or unapproved shot renders as if they were current. If essential shots are missing, mark the sequence incomplete and identify the gap.

## 4. Knowledge base

### 4.1 Editing controls information

A cut can reveal, conceal, compare, interrupt, or recontextualize. Choose the cut based on what the audience should know and feel at that moment. Do not cut simply because a clip is available.

### 4.2 Continuity and expressive editing

Continuity editing preserves spatial/time relationships when clarity is important. Expressive editing may break continuity for subjective, emotional, rhythmic, or surreal effect. The distinction must be intentional and consistent with the film's visual language.

Check eyelines, screen direction, action match, prop state, geography, time, and performance continuity. A deliberate jump or mismatch should have a clear dramatic function.

### 4.3 Rhythm and duration

Shot duration should respond to:
- complexity of information;
- performance timing;
- suspense and anticipation;
- movement and action;
- emotional absorption;
- sound and silence;
- genre and audience expectation.

Do not impose a fixed average shot length. A long hold can build dread; a rapid montage can compress time or overwhelm. Variation should be purposeful, not random.

### 4.4 Transitions

Use cuts as the default when they serve the scene. Dissolves, fades, wipes, match cuts, jump cuts, and graphic transitions need a reason: time shift, association, memory, rupture, passage, or style. Avoid transitions that call attention to themselves without adding meaning.

### 4.5 Montage and compression

Montage can compress repeated actions, build comparison, show accumulation, or create an emotional pattern. It should not replace a necessary dramatic choice or make cause/effect unreadable.

### 4.6 Point of view and reveal timing

Control whether the audience sees before, with, or after the character. For mystery and horror, edit timing can make a clue visible, hide it, or let the audience discover it first. Do not rely on arbitrary concealment that contradicts established geography.

### 4.7 Edit versions and dependencies

Every edit revision should identify changed shot order, trims, transitions, audio cue dependencies, subtitle timing, and downstream master renders. Preserve prior versions and invalidate only affected sequences/exports.

## 5. Workflow

1. Verify approved screenplay and current shot render versions.
2. Read scene purpose, directing intent, and cinematography notes.
3. Build a scene assembly in story order; mark missing or optional shots.
4. Establish a rough cut that communicates cause/effect and emotional progression.
5. Review shot order, eyelines, screen direction, action match, and prop continuity.
6. Adjust duration for information, performance, suspense, and emotional space.
7. Remove redundant coverage and repeated information.
8. Add transitions only when their function is clear.
9. Review point of view, clue visibility, and reveal timing.
10. Produce a review export or edit decision list only using available tools; otherwise produce an edit plan.
11. Record version changes and affected audio/subtitle/master dependencies.
12. Submit the creative cut for user approval before final QC.

## 6. Decision rules

- If a cut makes geography confusing, restore an establishing or bridging shot where necessary.
- If a shot repeats information, remove or shorten it unless repetition creates a deliberate pattern.
- If suspense collapses, review when the audience receives information and how long they can anticipate the consequence.
- If a scene feels slow, identify whether the delay builds tension or merely repeats a beat.
- If a scene feels rushed, restore a reaction or information-reading beat before adding exposition.
- If a transition has no dramatic or temporal purpose, use a direct cut.
- If a continuity break is intentional, ensure the audience can read its subjective function.
- If an edit revision changes dialogue timing, route subtitle/audio synchronization updates.
- If an upstream shot changes, verify the sequence dependencies and rebuild only affected outputs.
- If a required render is missing or stale, do not mark the sequence complete.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, `next_skill_or_stage`.

Edit package fields:
- edit/sequence ID and version;
- screenplay and shot versions used;
- ordered shot IDs and source render IDs;
- trims and duration decisions;
- transitions and their purpose;
- audio cue and subtitle dependencies;
- continuity/reveal notes;
- missing/optional shots;
- preview/export path if actually produced;
- affected cache/master dependencies;
- approval status.

## 8. Quality standards

**Pass:** story is understandable; shot order supports emotional intent; pacing has purposeful variation; continuity is preserved or intentionally broken; reveals are fair; edit references current shot versions; revision dependencies are recorded.

**Warning:** a shot is slightly long/short; transition is stylistic but not essential; a sequence needs user taste review.

**Blocker:** required story beat is missing; stale shot used as current; edit makes cause/effect unintelligible; sequence depends on an unapproved shot or screenplay change.

## 9. Failure handling and recovery

- **Missing shot:** mark gap and route to shot production; do not fake completion.
- **Stale render:** check dependency record and replace only affected source.
- **Confusing geography:** revisit shot order and establish spatial anchors.
- **Flat rhythm:** vary duration according to information and performance, not arbitrary tempo.
- **Overcutting:** restore holds and reactions where the audience needs time.
- **Underexplained reveal:** inspect clue visibility and setup with story/directing skills.
- **Revision mismatch:** create a new edit version and re-time dependent audio/subtitles.
- **Tool unavailable:** return an edit decision list/sequence plan; do not claim an export was created.

## 10. Examples

### Example — Suspense through a held shot

A character hears a tape deck click behind them. Instead of cutting immediately to the machine, hold the character in frame long enough for the audience to search the background. Cut to the tape only after the sound changes. The hold creates anticipation and lets the audience share the character's uncertainty. A rapid close-up sequence would weaken the intended quiet dread.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for continuity, pacing, reveal timing, stale-render rejection, revision dependencies, and tool honesty.

## 13. Definition of done

Promote to `approved` only when edit outputs are traceable to approved shot versions, downstream timing dependencies are clear, and acceptance cases pass with evidence.
