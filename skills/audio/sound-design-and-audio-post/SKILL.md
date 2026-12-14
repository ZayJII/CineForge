---
name: sound-design-and-audio-post
version: 0.1.0
status: review
category: audio
summary: Designs and assembles dialogue, ambience, foley, sound effects, music, synchronization, and balanced audio post for cinematic scenes.
triggers:
  - planning or producing sound design for a scene or film
  - selecting ambience, foley, sound effects, or music cues
  - mixing dialogue, ambience, effects, and music
  - diagnosing clipping, masking, timing, or audio-visual synchronization
excludes:
  - writing screenplay dialogue or normalizing Kokoro pronunciation
  - subtitle timing and localization
  - final codec/export implementation and legal license verification
---

# Sound Design and Audio Post

## 1. Purpose and boundaries

Create an intentional sonic world that supports story, space, emotion, and rhythm. Sound design includes what the audience hears and what the absence of sound makes them anticipate. Audio post organizes dialogue, ambience, foley, effects, and music into a clear, controlled mix.

### Owns
- sound concept and cue planning;
- diegetic/non-diegetic ambience, foley, effects, and music placement;
- dialogue cleanup and intelligibility;
- audio-visual synchronization for impacts, footsteps, movement, and scene changes;
- mixing balance, dynamics, fades, and stem organization;
- audio QC findings and repair recommendations.

### Does not own
- authored dialogue or TTS pronunciation lexicon;
- subtitle writing/timing;
- asset-rights clearance;
- final export/codec implementation.

## 2. When to use

Use during pre-production sound planning, when audio assets are selected, during post-production mixing, and during final audio review.

## 3. Required context and inputs

Required: `project_id`, `task_id`, scene/shot IDs, approved edit/shot timing, dialogue/audio cue references, output profile, and `approved_decisions`.

Optional: Kokoro takes, source audio, ambience/SFX/music candidates, source rights records, desired loudness target, channel layout, sample rate, and previous QC findings.

If no final edit timing exists, produce a cue plan or rough mix plan; do not claim frame-accurate synchronization.

## 4. Knowledge base

### 4.1 Sound has narrative function

Every cue should support space, action, point of view, emotion, information, rhythm, or transition. A sound may be realistic, stylized, subjective, or symbolic. Define its function before adding it.

### 4.2 Diegetic and non-diegetic sound

Diegetic sound belongs to the story world: footsteps, room tone, a door, a radio. Non-diegetic sound is presented outside that world, such as score. A sound may shift between categories intentionally. Do not use music to explain every emotion.

### 4.3 Ambience and acoustic space

Ambience establishes location, scale, time, and atmosphere. Use layered but restrained beds:
- room tone or environmental base;
- distant activity;
- localized events;
- environmental movement such as wind, rain, machinery, or insects.

Different locations should not share an identical generic ambience unless continuity or style requires it. Avoid a constant loud ambience that masks dialogue.

### 4.4 Foley and material-specific sound

Foley should reflect material, weight, movement, and contact. Footsteps on wood differ from gravel, wet concrete, carpet, or metal. Props should sound plausible in the scene's physical context. Do not add a sound for every movement; prioritize actions the audience needs to feel or understand.

### 4.5 Sound effects and perspective

Choose effects by distance, environment, and point of view. A nearby impact has different transient/detail than a distant impact. Reverberation and filtering can establish space, but should not obscure the source or dialogue.

### 4.6 Music and silence

Music should have a dramatic purpose: establish, contrast, build, interrupt, or release. Silence may be literal silence or a deliberate reduction of the sound field. Use silence to focus attention, create vulnerability, or make a later sound meaningful.

Avoid continuous music by default. A scene may become more tense when music stops.

### 4.7 Dialogue intelligibility

Dialogue should remain intelligible without sounding unnaturally isolated. Control competing ambience/music, plosives, hiss, harshness, room resonance, and level changes. Do not over-process until the voice sounds artificial.

### 4.8 Synchronization

Check:
- footsteps against foot contact;
- impacts against visible contact;
- prop handling against hand/object motion;
- doors and environmental events;
- dialogue timing against mouth movement when visible;
- music transitions against scene and edit changes.

Use the actual timeline/frame rate. A sound that is a few frames early or late can change the perceived weight of an action.

### 4.9 Mixing and delivery stems

Organize dialogue, ambience, foley/SFX, and music as separate logical groups where feasible. Use headroom and avoid clipping. The correct loudness, peak, sample rate, and channel layout depend on the delivery target; do not invent universal platform values. Follow the project's approved delivery profile and measure the actual export.

## 5. Workflow

1. Read approved edit timing, shot plan, dialogue cues, and audio intent.
2. Build a scene-by-scene cue sheet with function, source, timing, and perspective.
3. Identify dialogue that must remain intelligible.
4. Select ambience and effects from approved/original sources; record asset IDs for rights review.
5. Design foley for key physical actions and materials.
6. Decide where music supports, contrasts, or should be absent.
7. Place cues against the actual edit timeline.
8. Synchronize effects to visible action and dialogue where applicable.
9. Mix dialogue, ambience, effects, and music with controlled dynamics and headroom.
10. Create review mix and separate stems when the workflow supports it.
11. Listen for clipping, masking, unnatural processing, timing errors, and abrupt transitions.
12. Record mix version, tool settings, source IDs, and findings.
13. Route source rights questions to asset-rights-and-attribution and final technical export to FFmpeg engineering.

## 6. Decision rules

- If dialogue is masked, reduce competing elements before over-processing the voice.
- If a scene feels empty, identify whether it needs ambience, a meaningful sound event, or deliberate silence.
- If a sound does not support story, space, action, or rhythm, omit it.
- If a cue is visible and physical, synchronize it to the event rather than approximate by ear alone.
- If a sound feels too close or too distant, adjust perspective with level, filtering, and reverberation only as appropriate.
- If music dictates emotion too strongly, try removing it or using contrast.
- If the source asset's rights are unclear, do not clear it; route to rights review.
- If no final edit exists, label timing provisional.
- If the mix clips or obscures dialogue, do not pass audio QC.
- If an effect cannot be synchronized reliably, simplify or replace it.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Audio package should include:
- cue sheet ID/version;
- scene/shot/dialogue cue IDs;
- cue type, dramatic function, source asset ID, rights status reference;
- timeline start/end and sync anchor;
- perspective/space notes;
- dialogue/ambience/foley/SFX/music group levels or mix settings where available;
- stem paths and final mix path only if actually created;
- sample rate, channel layout, duration, and measured technical checks;
- clipping/masking/sync findings;
- runtime/tool version and approval status.

## 8. Quality standards

**Pass:** dialogue is intelligible; cues support the scene; ambience establishes space without masking; effects are synchronized; music/silence are purposeful; mix has no unintended clipping; stems/source records are traceable.

**Warning:** minor level or transition polish remains; source quality limits fidelity; synchronization is approximate because only a rough cut exists.

**Blocker:** dialogue is unintelligible; clipping/distortion is severe; critical effect is unsynchronized; rights status is unresolved for a commercial asset; final mix is missing or corrupt.

## 9. Failure handling and recovery

- **Dialogue masking:** rebalance ambience/music/effects, then adjust voice processing.
- **Clipping:** reduce gain at the responsible stage and re-export; do not normalize a clipped source as if repaired.
- **Sync drift:** verify frame rate, sample rate, timeline offsets, and edit version.
- **Generic ambience:** choose location-specific room tone or environmental layers.
- **Unconvincing foley:** match material, weight, and contact point.
- **Over-scored scene:** remove or reduce music and test silence.
- **Abrupt edit transition:** add a motivated fade, room-tone bridge, or intentional hard cut.
- **Missing rights evidence:** quarantine the asset and request replacement or verification.
- **Tool unavailable:** provide a cue sheet and mix instructions; do not claim a mix file exists.

## 10. Examples

### Example — Footsteps before a reveal

In a quiet archive hallway, the protagonist hears footsteps approach before the person is visible. Begin with location ambience, then introduce footsteps at a distance. Increase level and high-frequency detail as the source approaches. Stop the footsteps at a plausible position; leave a short silence before the door opens. The sound gives spatial information and anticipation without music announcing fear.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for dialogue intelligibility, cue purpose, material-specific foley, synchronization, mix headroom, rights routing, and tool honesty.

## 13. Definition of done

Promote to `approved` only when cue plans and mixes are traceable, synchronization is checked against the current edit, and acceptance cases pass with evidence.
