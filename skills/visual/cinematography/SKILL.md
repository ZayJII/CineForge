---
name: cinematography
version: 0.1.0
status: review
category: visual
summary: Translates dramatic shot intent into coherent cinematographic choices for framing, angle, movement, lens language, lighting intent, and visual emphasis.
triggers:
  - defining shot specifications from an approved visual plan
  - choosing framing, camera angle, camera movement, or lens language
  - planning lighting intent and exposure relationships
  - reviewing visual composition, screen direction, or camera continuity
excludes:
  - rewriting screenplay events or actor dialogue
  - owning the project's full art direction or character design
  - executing heavy 3D camera simulations or final video editing
---

# Cinematography

## 1. Purpose and boundaries

Cinematography turns dramatic intent into a coherent visual experience. It chooses where the audience looks, how much spatial information is shown, how subjects relate to their environment, and how light, contrast, color, and movement support the scene.

This skill provides camera and lighting judgment without requiring a physical camera or a 3D renderer. It consumes scene staging from `directing-and-storyboarding` and coordinates style constraints with `production-design-and-visual-bible`. In CineForge, camera movement may be expressed through a real camera, stock footage selection, still-image reframing, or lightweight FFmpeg transforms where appropriate.

### Owns
- shot size, framing, angle, composition, visual hierarchy, and lens language;
- camera movement intent and movement feasibility;
- lighting direction, contrast, exposure relationships, and atmosphere intent;
- shot-to-shot visual continuity and motivated changes in visual treatment;
- technical shot specification suitable for production tools.

### Does not own
- story, screenplay, actor blocking, or storyboard intent;
- canonical visual bible and production design;
- asset licensing or source selection;
- final edit decisions, render execution, or technical export validation.

## 2. When to use

Use after a scene/shot plan exists and needs cinematographic treatment, when a shot feels visually unclear or repetitive, or when camera/light continuity needs review.

Do not use for premise development, full art direction, rights review, or direct media rendering.

## 3. Required context and inputs

Required: `project_id`, `task_id`, approved screenplay version, scene/shot IDs, shot purpose from directing/storyboarding, and `approved_decisions`.

Optional: visual bible, character/location references, output aspect ratio, source asset properties, available movement/transform tools, lighting references, resource limits, and previous continuity findings.

If dramatic intent is missing, return to directing/storyboarding rather than inventing a camera move.

## 4. Knowledge base

### 4.1 Framing is information control

Shot size determines the balance between subject, environment, and detail:
- wide/establishing: geography, isolation, scale, relationships;
- full/medium: body behavior, interaction, movement;
- close-up: attention, reaction, emotional detail;
- extreme close-up/insert: a clue, prop, texture, or precise action.

Do not use a close-up merely because a moment is emotional. Use it when detail or restricted context changes what the audience understands.

### 4.2 Angle and perspective

High/low angles, eye-level, over-the-shoulder, point-of-view, and oblique framing can influence perceived power, vulnerability, distance, and uncertainty. These are contextual tools, not fixed emotional codes. A low angle is not automatically powerful; framing, lens, posture, and surrounding space all contribute.

### 4.3 Composition and visual hierarchy

Use placement, negative space, leading lines, foreground layers, symmetry/asymmetry, depth, contrast, and shape to guide attention. Every composition should have a primary subject or information target. Avoid decorative clutter that competes with the dramatic beat.

### 4.4 Lens language

Lens choice affects field of view, perspective relationships, depth of field, and distortion. In generated or stock media workflows, exact focal length may be unavailable or unreliable. Specify the intended visual effect (compressed space, expansive environment, intimate separation, deep focus) and only state a focal length when the source/camera system supports it.

### 4.5 Camera movement

Movement should be motivated by a change in attention, character, spatial knowledge, or dramatic pressure:
- static: observation, tension, restraint, or deliberate stillness;
- pan/tilt: reveal or follow a change in attention;
- dolly/tracking: approach, retreat, accompany, or alter spatial relationship;
- handheld: instability, immediacy, or subjective energy;
- push/pull: intensify or distance the audience from information;
- locked-off with action in frame: allow the environment or performance to create unease.

Do not add movement to every shot. A static frame may be more powerful and cheaper to produce.

### 4.6 Lighting intent

Describe lighting through source, direction, quality, contrast, color temperature relationship, and motivation. Distinguish:
- motivated practical light (lamp, screen, window, streetlight);
- ambient fill and environmental bounce;
- hard versus soft quality;
- silhouette and edge separation;
- low-key/high-key contrast;
- deliberate flicker or exposure change.

Do not equate darkness with horror. The audience must still read the essential action and visual clues. Shadows should preserve story information unless concealment is intentional.

### 4.7 Atmosphere and depth

Fog, haze, rain, smoke, dust, reflections, and foreground occlusion can shape depth and mood. Use them selectively; they should not obscure faces, props, or action that the audience needs to understand. On a CPU-limited pipeline, favor simple overlays and compositing over expensive volumetric simulation.

### 4.8 Continuity across shots

Track screen direction, eyeline, subject position, light direction, shadow consistency, color temperature, focus intent, and spatial geography. A deliberate discontinuity can communicate disorientation, but it must be intentional and legible.

### 4.9 Mixed-source coherence

Stock footage, generated stills, generated video, and graphics may differ in texture and motion. Use the visual bible to coordinate palette, contrast, crop, grain, camera movement, and transitions. Do not force all sources into identical treatment if the story benefits from contrast.

## 5. Workflow

1. Read the approved scene and shot intention.
2. Identify the primary visual information and audience attention target.
3. Choose shot size and composition based on dramatic purpose.
4. Select angle/perspective to support character and spatial relationships.
5. Decide whether camera movement is necessary; define its start, path, and end intent.
6. Specify lens effect only as precisely as the source/tool allows.
7. Define lighting source, direction, quality, contrast, and required visibility.
8. Add atmosphere/depth only when it supports the story and remains readable.
9. Check continuity with adjacent shots and the approved visual bible.
10. Adapt the specification to the actual production method (footage, still, generated media, or lightweight compositing).
11. Estimate technical complexity and propose a simpler alternative if needed.
12. Return shot specifications to the orchestrator and visual continuity skill for review.

## 6. Decision rules

- If the shot's purpose is geography, favor enough environmental context before moving to tighter coverage.
- If a prop or clue drives the beat, give it readable emphasis without losing necessary spatial context.
- If a camera move has no motivated change in attention or relationship, prefer static framing.
- If a generated still cannot support a complex move, use a restrained pan/push/parallax only when technically feasible; otherwise redesign the shot.
- If exact lens metadata is unavailable, describe visual effect rather than inventing focal length.
- If lighting obscures essential action, increase readability or motivate the concealment explicitly.
- If fog or grain hides key information, reduce it.
- If adjacent shots break eyeline, screen direction, or light continuity unintentionally, revise framing or record the intended discontinuity.
- If the requested effect requires heavy 3D simulation, propose a lighter compositing or source-footage alternative.
- If camera treatment changes actor blocking or screenplay action, route the change through directing/storyboarding and the orchestrator.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Each shot specification should include:
- stable shot and scene IDs;
- approved source version;
- dramatic purpose and attention target;
- shot size, angle, composition, and visual hierarchy;
- movement intent and feasibility;
- lens effect or supported technical values;
- lighting source/direction/quality/contrast;
- atmosphere/depth treatment;
- continuity requirements;
- output aspect ratio and framing notes;
- tool limitations and lower-cost alternative;
- unresolved assumptions.

## 8. Quality standards

**Pass:** framing supports the dramatic beat; subject and clue are readable; movement is motivated; lighting is intentional and legible; continuity is preserved or deliberately broken; technical claims match available source/tool capability.

**Warning:** a shot is visually attractive but its dramatic purpose is unclear; exact camera metadata is unavailable; atmosphere may reduce readability.

**Blocker:** essential story information is obscured unintentionally; shot contradicts approved blocking or visual bible; camera movement requires an unavailable capability with no acceptable fallback.

## 9. Failure handling and recovery

- **Generic cinematic treatment:** return to scene intention and define the audience attention target.
- **Overuse of movement:** replace unmotivated moves with static shots.
- **Unreadable darkness:** preserve mood while restoring visibility of essential information.
- **Unreliable lens claims:** replace invented focal lengths with visual-effect language.
- **Continuity mismatch:** compare adjacent shot specifications and visual bible, then repair affected shots only.
- **Expensive simulation:** use restrained FFmpeg transforms, simple masks, or a different source shot if quality permits.
- **Conflicting blocking:** return to directing/storyboarding; do not rewrite actor movement independently.

## 10. Examples

### Example — A clue in a tense archive room

**Dramatic intent:** The protagonist notices that a tape label has been changed, but the audience should notice the handwriting first.

- Begin with a medium-wide frame that establishes the desk, lamp, and protagonist.
- Hold the composition while the protagonist reaches for the tape.
- Use a motivated insert of the altered label; keep enough hand/desk context to show the action is real.
- Return to the protagonist's reaction only after the audience has had time to read the clue.
- Keep the lamp as a motivated key source; do not add arbitrary flicker.
- Use a static frame during the pause so the audience studies the label and waits for the reaction.

A push-in is optional, not mandatory. If the source is a still image, a restrained digital move may be used only if the crop remains stable and does not reveal missing image areas.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for framing, movement motivation, lighting readability, continuity, mixed-source coherence, and tool honesty.

## 13. Definition of done

Promote to `approved` only when technical claims are capability-aware, shot specifications are usable by production engineering, and acceptance tests pass with evidence.
