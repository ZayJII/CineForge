---
name: production-design-and-visual-bible
version: 0.1.0
status: review
category: visual
summary: Defines the film's visual identity and reusable character, location, prop, wardrobe, palette, texture, and mixed-media continuity references.
triggers:
  - establishing a visual style for a new film
  - defining or revising character, location, prop, wardrobe, or environment references
  - maintaining coherence across stock footage, generated media, stills, and graphics
  - resolving conflicting visual references or design decisions
excludes:
  - shot-by-shot camera composition and lighting execution
  - screenplay/story decisions and actor performance direction
  - asset license verification and final visual QC
---

# Production Design and Visual Bible

## 1. Purpose and boundaries

Create the canonical visual identity that guides how the film looks and how recurring visual elements remain recognizable. The visual bible is a living production reference, not a rigid style filter. It must support intentional variation while preventing accidental inconsistency.

### Owns
- overall visual concept, palette, contrast, texture, material language, and visual motifs;
- character appearance references, wardrobe, silhouette, props, and allowed variations;
- location design, spatial anchors, environmental details, and time/light variants;
- graphic language and rules for mixing footage, generated images/video, illustration, and overlays;
- versioned reference selection and conflict resolution recommendations.

### Does not own
- dramatic story canon or screenplay events;
- actor blocking and storyboard coverage;
- technical cinematography choices for individual shots;
- asset licensing or final artifact inspection.

## 2. When to use

Use in pre-production when a project needs a visual identity, when recurring characters/locations need stable references, when mixed media must feel coherent, or when a design revision affects dependent shots.

## 3. Required context and inputs

Required: `project_id`, `task_id`, approved story direction, genre/tone, known format, and `approved_decisions`.

Optional: screenplay draft, character/location concepts, source images, reference moodboards, target platform, available generation capabilities, asset constraints, and prior visual bible versions.

Do not treat an unapproved concept image as canonical. If references conflict, identify the conflict and ask for a scoped choice.

## 4. Knowledge base

### 4.1 Visual concept

Define a visual concept through:
- emotional and thematic intent;
- palette and color relationships;
- contrast and tonal range;
- texture/grain/material language;
- shape language and visual motifs;
- environmental density and negative space;
- framing principles and aspect-ratio behavior;
- rules for deliberate stylistic shifts.

Avoid vague descriptions such as "cinematic, realistic, beautiful" without observable design consequences.

### 4.2 Palette and contrast

Use a small, coherent palette with functional roles: dominant environment colors, character separation, accent colors, warning/clue colors, and controlled exceptions. Contrast should preserve readability and direct attention. Do not impose one palette on every scene if the story calls for a meaningful shift.

### 4.3 Character bible

Record identity anchors:
- canonical character ID/name;
- face and overall silhouette references;
- stable physical traits;
- hair, skin, clothing, accessories, and carried props;
- posture/movement traits if important;
- allowed changes over time (damage, wetness, aging, disguise, costume change);
- forbidden accidental changes;
- approved reference asset IDs and version.

Describe what must remain consistent, not every incidental pixel. Use multiple views only when needed to resolve angle or costume continuity.

### 4.4 Location bible

Record:
- canonical location ID/name;
- spatial layout and key entrances/exits;
- distinctive visual anchors;
- fixed props and environmental details;
- material/texture language;
- time-of-day and lighting variants;
- weather/atmosphere variants;
- approved reference assets and version.

A location may evolve during the story. Record the state transition instead of treating every change as a continuity error.

### 4.5 Props and wardrobe

Important props need identity and state: shape, color, material, damage, markings, owner, and scene progression. Wardrobe should reflect character, context, and chronology. Avoid over-specifying irrelevant details that create unnecessary continuity burden.

### 4.6 Mixed-media visual coherence

When mixing live-action stock, AI-generated images/video, illustration, graphics, or practical footage, define how they coexist:
- palette and contrast relationship;
- grain/noise and sharpness;
- crop and framing behavior;
- motion cadence and camera movement;
- lighting direction and shadow treatment;
- transition language;
- whether stylistic contrast is intentional.

Do not force every source to appear identical. A deliberate shift can mark memory, unreality, surveillance, or subjective experience.

### 4.7 Reference selection

Choose references for relevance, consistency, and production usefulness. Record origin, version, approval, and limitations. A reference is not proof of asset rights. If image generation is optional, prepare prompts/reference instructions but do not claim generation without a real tool result.

### 4.8 Visual bible versioning

When an approved design changes, create a new version and identify affected characters, locations, props, and shots. Do not silently replace approved references. A small palette adjustment may affect many shots; a one-off prop detail may affect only a few.

## 5. Workflow

1. Read the approved story direction and relevant screenplay context.
2. Extract the emotional/thematic visual intent and production constraints.
3. Define a visual concept and concise style principles.
4. Establish palette, contrast, texture, material, motif, and framing rules.
5. Create character identity anchors and allowed variations.
6. Create location layouts, anchors, and state variants.
7. Define important prop and wardrobe continuity.
8. Define mixed-media integration rules.
9. Identify reference needs and available acquisition/generation routes.
10. Present the visual bible and unresolved alternatives for user approval.
11. Store stable IDs, versions, source references, and approval scope.
12. Hand off approved references to directing/storyboarding, cinematography, and continuity inspection.

## 6. Decision rules

- If a style adjective has no visible consequence, translate it into palette, contrast, texture, material, framing, or lighting principles.
- If two references conflict on identity, do not average them; ask which is canonical or create an explicit variant.
- If a character changes appearance for story reasons, record the transition as an allowed state.
- If a location changes between scenes, distinguish deliberate state change from continuity drift.
- If media sources differ, unify the visual hierarchy and palette before applying heavy filters.
- If a visual treatment reduces readability, revise contrast or framing.
- If an image/video generation tool is unavailable, record the reference brief and use sourced media or manual art direction as fallback.
- If a design revision affects approved shots, route targeted invalidation through the orchestrator.

## 7. Output contract

Return the shared output envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`. The visual bible should include:
- project and visual-bible ID/version/status;
- visual concept and intended audience impression;
- palette/contrast/texture/material rules;
- character records and approved reference IDs;
- location records, spatial anchors, and variants;
- prop/wardrobe rules;
- mixed-media integration rules;
- deliberate exceptions and chronology;
- unresolved choices;
- affected downstream artifacts and approval status.

## 8. Quality standards

**Pass:** style is specific and actionable; character/location identity anchors are clear; allowed changes are recorded; mixed sources have integration rules; references are versioned; approvals are scoped.

**Warning:** some reference details are ambiguous; palette is broad; one location variant needs clarification.

**Blocker:** essential character identity is unresolved; reference conflict changes the story; visual bible contradicts approved creative decisions; required visual reference cannot be identified.

## 9. Failure handling and recovery

- **Generic style:** replace mood-only adjectives with concrete visual rules.
- **Conflicting character references:** isolate conflicting traits and request a canonical selection.
- **Reference drift:** compare approved version and create a new revision with affected dependencies.
- **Mixed-source mismatch:** adjust crop, contrast, palette, grain, or transitions before rejecting all sources.
- **Overconstrained bible:** remove incidental details that do not support story continuity.
- **Unapproved reference:** keep it provisional and do not use as canonical input.
- **Generation unavailable:** provide a prompt/reference brief and fallback acquisition plan; do not claim generated output.

## 10. Examples

### Example — A coherent mixed-media mystery

A film combines real archive-room stock footage with generated close-ups of a fictional tape and simple graphic inserts. The visual bible defines muted neutral environments, restrained amber practical light, consistent film grain, and a single accent color used only for evidence labels. The stock footage remains visibly photographic while generated inserts are matched for contrast and material tone. Text on the tape is added as a controlled overlay after the image is prepared.

The goal is coherence, not making every source indistinguishable.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for design specificity, identity consistency, allowed variations, mixed-media coherence, approval scope, and revision invalidation.

## 13. Definition of done

Promote to `approved` only when the visual bible is specific, versioned, consumable by downstream visual skills, and passes acceptance cases with evidence.
