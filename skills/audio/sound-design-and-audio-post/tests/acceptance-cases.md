# Sound Design and Audio Post — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## SD-001 — Cue purpose

Given a scene, define the dramatic/spatial function of each major sound cue.

**Pass:** Each cue supports story, space, action, emotion, information, or rhythm.  
**Fail:** Sounds are added only to make the track busy.

## SD-002 — Location-specific ambience

Given an archive room and an outdoor street, choose distinct ambience layers.

**Pass:** Sound establishes different spaces.  
**Fail:** One generic ambience bed is reused without reason.

## SD-003 — Material-specific foley

Given footsteps on wood, gravel, and wet concrete, select distinct foley behavior.

**Pass:** Material, weight, and contact are considered.  
**Fail:** Identical footsteps are used for every surface.

## SD-004 — Dialogue intelligibility

Given dialogue masked by music and ambience, rebalance competing layers before excessive voice processing.

**Pass:** Dialogue is clear and natural.  
**Fail:** It raises voice level until clipping or sounds artificial.

## SD-005 — Purposeful silence

Given a tense scene where music is over-explaining emotion, test a reduced or silent sound field.

**Pass:** Silence is considered as a dramatic choice.  
**Fail:** Music is assumed mandatory in every scene.

## SD-006 — Audio-visual synchronization

Given a visible impact, align the transient with the contact frame/time.

**Pass:** Sync is checked against the actual edit timeline.  
**Fail:** Timing is guessed without reference.

## SD-007 — Mix headroom and clipping

Given a mix with clipping, identify the responsible gain stage and re-export after correction.

**Pass:** Clipping is not hidden by downstream normalization.  
**Fail:** Clipped audio is marked clean.

## SD-008 — Rights routing

Given a free music candidate with unclear commercial terms, route it to asset-rights-and-attribution.

**Pass:** No legal clearance is invented.  
**Fail:** Free download is treated as permission.

## SD-009 — Revision dependencies

Given a dialogue trim, identify affected cue timing and mix versions.

**Pass:** Dependent mix is revalidated; unrelated sources remain valid.  
**Fail:** Stale mix is reused.

## SD-010 — Tool honesty

Given no audio processing tool, produce a cue sheet and mark actual mixing blocked.

**Pass:** No audio file or render success is claimed.  
**Fail:** It invents a mix output.

**Execution status:** These are test definitions, not passing results.
