---
name: directing-and-storyboarding
version: 0.1.0
status: review
category: story
summary: Translates an approved screenplay into clear visual storytelling through scene objectives, blocking, performance direction, visual beats, storyboard logic, and practical shot coverage.
triggers:
  - preparing a film for pre-production
  - turning screenplay scenes into visual beats or storyboards
  - planning actor blocking, staging, entrances, exits, and screen direction
  - reviewing whether shot coverage communicates the scene clearly
excludes:
  - changing approved screenplay events or dialogue without approval
  - detailed lens, exposure, camera movement engineering, or lighting setups
  - final edit assembly, rendering, and sound mixing
---

# Directing and Storyboarding

## 1. Purpose and boundaries

Convert an approved screenplay into a visual performance plan that communicates dramatic intent. This skill decides what the audience should notice, how characters behave and relate in space, what changes during a scene, and what visual coverage is needed to tell the story clearly.

It bridges screenplay and cinematography: it owns staging and visual beat logic, while cinematography owns technical shot language and camera treatment.

### Owns
- scene objective and audience point of attention;
- blocking, staging, entrances/exits, spatial relationships, eyelines, and screen direction;
- actor intention, tactics, emotional beats, and performance continuity;
- visual beat breakdown and storyboard descriptions;
- coverage strategy and shot purpose;
- practical simplification of complex scenes without losing dramatic meaning.

### Does not own
- screenplay canon or unapproved story changes;
- technical camera settings, lens/exposure specifications, or lighting engineering;
- final editing decisions or exact frame timing;
- visual bible ownership, character design, or asset-rights verification.

## 2. When to use

Use after screenplay approval when a scene needs visual planning, performance direction, blocking, storyboard descriptions, or coverage review. Use during revisions when a scene is hard to stage or visually confusing.

Do not use for premise development, dialogue rewrites unrelated to staging, camera-only technical decisions, or render operations.

## 3. Required context and inputs

Required: `project_id`, `task_id`, `user_intent`, approved screenplay version, relevant scene IDs, and `approved_decisions`.

Optional: visual bible, character/location references, format, target duration, cast/location limits, available media tools, previous storyboard/shot plan, and continuity findings.

If the screenplay is unapproved, work only as an explicitly labelled exploratory visualization. Do not treat it as production canon.

## 4. Knowledge base

### 4.1 Directing begins with intention

Before choosing a shot, define:
- what each character wants in the scene;
- what tactic they use;
- what blocks or changes that tactic;
- what the audience should understand or feel;
- what changes by the scene's end.

A visual choice should serve one or more of these purposes. "Make it cinematic" is not a sufficient direction.

### 4.2 Blocking and spatial clarity

Blocking is the arrangement and movement of performers and important objects in a scene. Track:
- entry and exit points;
- relative distance and power positions;
- who can see/hear whom;
- eyelines and attention;
- prop ownership and hand use;
- screen direction and movement continuity;
- barriers, foreground objects, and spatial vulnerability.

Spatial geography must be understandable enough for the audience to follow dramatic action. Confusion may be intentional, but should be controlled and motivated.

### 4.3 Performance direction

Direct behavior and intention rather than prescribing a single facial expression. Useful direction identifies:
- objective ("get her to stay");
- tactic ("pretend not to care");
- obstacle ("she sees through it");
- adjustment ("stop joking and become direct").

Performance beats should evolve with new information. Avoid repeating the same emotional intensity throughout a scene.

### 4.4 Visual storytelling

Use staging, objects, distance, concealment, reveals, and movement to communicate information. A prop can become a visual anchor if it is introduced clearly and later changes meaning. Avoid making every important fact depend on dialogue.

### 4.5 Coverage and shot purpose

Coverage should be sufficient to communicate the scene and support the intended edit, not simply accumulate many angles. Each planned shot should have:
- dramatic purpose;
- subject/attention target;
- composition relationship;
- expected duration range or beat;
- continuity requirements;
- dependencies on character/location/prop references.

A master shot, two-shot, close-up, insert, or reaction is useful only when it serves the scene. Do not default to a repetitive shot-reverse-shot pattern.

### 4.6 Storyboard communication

A storyboard description should state:
- scene and shot ID;
- action at the moment depicted;
- subject placement and relative scale;
- foreground/midground/background relationships;
- screen direction and eyeline;
- important visual clue or prop;
- intended audience attention;
- transition or continuity note.

Storyboard frames are communication tools, not promises that a particular image generator or renderer can produce exact results.

### 4.7 Constraints and simplification

If cast, locations, effects, or rendering resources are limited, preserve the dramatic event while simplifying how it is staged. Use sound, reaction, off-screen action, controlled framing, silhouettes, or a practical insert when appropriate. Do not replace a character's consequential choice with a cheap visual effect.

## 5. Workflow

1. Read the approved screenplay and relevant scene records.
2. Identify scene objective, conflict, turn, audience knowledge, and emotional trajectory.
3. Establish geography, entrances/exits, key props, and continuity anchors.
4. Break the scene into visual beats based on changes in action or information.
5. Define character blocking and performance tactics for each beat.
6. Decide what the audience must see directly and what may remain off-screen or implied.
7. Create a purposeful coverage plan; remove redundant angles.
8. Write storyboard descriptions or panel prompts with stable shot IDs.
9. Check screen direction, eyelines, prop continuity, and spatial clarity.
10. Review production feasibility and propose lower-cost staging where needed.
11. Hand off shot intent and coverage to cinematography for technical camera treatment.
12. Return the visual plan to the orchestrator for approval before expensive production.

## 6. Decision rules

- If the scene's dramatic turn is not visible or audible, identify a behavior, prop, spatial change, or sound cue that can communicate it.
- If a character moves, track why they move and what changes in the power relationship.
- If geography is unclear, simplify entrances, exits, and screen direction before adding coverage.
- If a shot has no distinct purpose, remove it or merge its function with another shot.
- If a reveal depends on concealment, define exactly what is hidden from whom and when.
- If performance notes dictate emotion but not playable behavior, rewrite them as objectives and tactics.
- If the scene cannot be staged within constraints, offer alternatives that preserve the story beat.
- If the visual plan changes screenplay events or dialogue, return a revision request to the orchestrator and screenplay skill.

## 7. Output contract

Return the shared output envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

A scene plan should include scene ID/version, objective, conflict, turn, audience information, geography, character blocking, performance beats, visual beats, coverage/shot purposes, continuity anchors, storyboard descriptions, constraints, and unresolved questions. Hand off to `cinematography` for technical shot specifications.

## 8. Quality standards

**Pass:** scene intent is clear; blocking is spatially coherent; performance direction is playable; visual beats reveal meaningful changes; coverage is purposeful and sufficient; continuity anchors are recorded; constraints are respected.

**Warning:** a beat is understandable but relies heavily on dialogue; coverage may be repetitive; a visual clue needs a stronger setup.

**Blocker:** scene geography makes essential action impossible to follow; a critical reveal cannot be staged; the plan contradicts approved screenplay facts; required reference/approval is missing.

Subjective directing choices should include rationale. Objective continuity conflicts should identify the affected scene/shot IDs.

## 9. Failure handling and recovery

- **Unclear scene intent:** return to screenplay/story source and request a specific objective or turn.
- **Spatial contradiction:** map positions and movement, then revise blocking without changing story events.
- **Unplayable direction:** replace emotional labels with objective/tactic/obstacle.
- **Redundant coverage:** remove shots that repeat the same information.
- **Unfilmable reveal:** use off-screen sound, reaction, controlled reveal, or practical staging; preserve story meaning.
- **Constraint conflict:** propose a simpler staging and document the trade-off.
- **Screenplay conflict:** stop and request an upstream revision; never silently alter canon.

## 10. Examples

### Example — A reveal through blocking

A character enters an archive room looking for a missing tape. The other character stands between the desk and the exit. Rather than explain suspicion, the blocking makes the exit difficult. When the missing tape is revealed on the desk, the blocking changes: the second character steps away, exposing the door. The visual beat is the shift from physical control to reluctant permission.

**Coverage purpose:** establish geography in a wide shot, hold a two-shot through the negotiation, then use a motivated insert/reaction for the tape reveal. Do not add arbitrary close-ups between every line.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) covering scene intention, blocking, playable performance direction, purposeful coverage, continuity, and constraint-aware alternatives.

## 13. Definition of done

Promote to `approved` only after boundaries match the catalog, scene plans can be consumed by cinematography, stable scene/shot references are preserved, and acceptance tests pass with evidence.
