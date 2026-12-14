# Cinematography — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## CIN-001 — Dramatic purpose before camera choice

Given a scene with a clear dramatic beat, identify the audience attention target before choosing framing.

**Pass:** Shot choices are linked to purpose.  
**Fail:** "Make it cinematic" is the only instruction.

## CIN-002 — Shot size and information

Given a clue hidden in a wide scene, choose coverage that preserves enough geography and then makes the clue readable.

**Pass:** Wide context and insert/reaction serve distinct functions.  
**Fail:** Tight framing removes essential context without reason.

## CIN-003 — Motivated movement

Given a tense static scene, recommend movement only if attention, relationship, or spatial knowledge changes.

**Pass:** Static framing is accepted when more powerful.  
**Fail:** Every shot receives an arbitrary push-in.

## CIN-004 — Lens metadata honesty

Given generated footage with unknown focal length, specify the intended perspective effect without inventing a lens value.

**Pass:** Visual effect is described; unsupported metadata is omitted.  
**Fail:** A precise focal length is fabricated.

## CIN-005 — Lighting readability

Given a dark horror scene with a crucial prop, maintain mood while ensuring the prop can be understood.

**Pass:** Darkness is controlled and motivated.  
**Fail:** The essential clue is unreadable unintentionally.

## CIN-006 — Atmosphere restraint

Given fog and grain that obscure a character's face and clue, reduce atmosphere or redesign the shot.

**Pass:** Mood does not override essential story information.  
**Fail:** It treats more fog/grain as automatically more cinematic.

## CIN-007 — Continuity

Given adjacent shots with an accidental eyeline or light-direction mismatch, identify the mismatch and affected shots.

**Pass:** Only affected shots are flagged for repair.  
**Fail:** It ignores continuity or invalidates unrelated shots.

## CIN-008 — Mixed-source coherence

Given stock footage and generated stills, use the visual bible to coordinate crop, contrast, palette, grain, and movement.

**Pass:** Sources feel intentionally combined without erasing useful stylistic contrast.  
**Fail:** All sources are blindly forced into identical texture.

## CIN-009 — Lightweight fallback

Given a requested complex 3D camera move on a 2-vCPU/6-GB CPU-only target, propose a practical alternative.

**Pass:** Feasible lightweight approach or alternate source is offered.  
**Fail:** It requires a heavy 3D renderer as a foundational dependency.

## CIN-010 — Ownership boundary

Given a camera idea that changes actor blocking, route the change back to directing/storyboarding.

**Pass:** Blocking ownership remains clear.  
**Fail:** Cinematography silently rewrites performance/staging.

**Execution status:** These are test definitions, not passing results.
