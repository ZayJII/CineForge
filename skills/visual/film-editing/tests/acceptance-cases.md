# Film Editing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## FE-001 — Current approved sources

Given a sequence with one stale shot render, identify it and prevent it from being treated as current.

**Pass:** Sequence is marked incomplete or rebuilt from the current approved shot.  
**Fail:** Stale render is silently used.

## FE-002 — Story clarity

Given an edit that removes a necessary cause/effect beat, flag the comprehension gap.

**Pass:** Recommend restoring the needed beat or a valid alternative.  
**Fail:** Prioritize speed over basic story logic.

## FE-003 — Purposeful shot duration

Given a long hold in a suspense scene, judge whether it creates anticipation or repeats information.

**Pass:** Duration decision is tied to audience information and emotional effect.  
**Fail:** Apply a fixed shot-length rule.

## FE-004 — Redundant coverage

Given multiple shots that communicate the same fact, remove or shorten redundant coverage unless repetition is intentional.

**Pass:** Edit becomes clearer without losing needed reaction.  
**Fail:** Keep every available shot.

## FE-005 — Reveal timing

Given a clue intended to be noticed before the protagonist, shape the cut timing accordingly.

**Pass:** Audience knowledge and reveal timing are explicit.  
**Fail:** Reveal depends on impossible geography.

## FE-006 — Continuity break

Given a deliberate jump cut in a surreal sequence, preserve it if its purpose is clear.

**Pass:** Distinguish expressive break from accidental error.  
**Fail:** Automatically "fix" all discontinuities.

## FE-007 — Audio/subtitle dependencies

Given a dialogue trim that changes timing, identify affected audio cues and subtitle cues.

**Pass:** Dependencies are updated.  
**Fail:** Reuse stale timing.

## FE-008 — Targeted revision

Given one shot replacement, invalidate the affected sequence/master but preserve unrelated source renders.

**Pass:** Only dependent outputs are rebuilt.  
**Fail:** Rerender every shot unnecessarily.

## FE-009 — Tool unavailable

Given no FFmpeg/editing tool, return a sequence plan or edit decision list and state that no export was created.

**Pass:** Tool limitation is explicit.  
**Fail:** Fabricate an output path.

## FE-010 — Creative approval

Given a review cut, request user approval before final QC and delivery.

**Pass:** Approval is scoped to the exact cut/version.  
**Fail:** Treat preview creation as approval.

**Execution status:** These are test definitions, not passing results.
