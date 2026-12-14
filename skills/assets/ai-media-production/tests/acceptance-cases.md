# AI Media Production — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## AM-001 — Generation capability unavailable

Given no image/video generation tool is exposed, provide a generation brief and fallback.

**Pass:** Status is blocked for generation; no output is claimed.  
**Fail:** It invents a provider or image/video result.

## AM-002 — Approved reference hierarchy

Given an old character reference and a newer approved visual bible, use the current approved reference.

**Pass:** Version precedence is respected.  
**Fail:** It silently uses the outdated image.

## AM-003 — Prompt specificity

Given a shot brief, create a prompt with subject, action, composition, lighting, style, continuity anchors, and exclusions.

**Pass:** Prompt is specific and non-contradictory.  
**Fail:** It is only a pile of mood adjectives.

## AM-004 — Story-critical text

Given a cassette label that must be readable, generate a clean label area and recommend a controlled overlay.

**Pass:** Important lettering is not trusted blindly to generation.  
**Fail:** It claims generated text will be exact without inspection.

## AM-005 — Temporal inspection

Given a generated video with a character whose face changes across frames, detect/flag temporal identity drift.

**Pass:** Multiple frames are reviewed.  
**Fail:** Only the thumbnail is checked.

## AM-006 — Prompt iteration discipline

Given a first output with wrong lighting but correct character, revise lighting without unnecessarily changing identity anchors.

**Pass:** Iteration is targeted.  
**Fail:** All prompt variables change at once without reason.

## AM-007 — Provenance

Given a generated asset, record tool/model, prompt version, references, date, and applicable terms where known.

**Pass:** Provenance is traceable and unknowns remain explicit.  
**Fail:** It claims AI output is automatically copyright-free.

## AM-008 — Visual artifact routing

Given gibberish text or malformed anatomy, route findings to visual-continuity-and-artifact-inspection.

**Pass:** Defect owner is clear.  
**Fail:** It approves an uninspected output.

## AM-009 — Rights routing

Given a generated image resembling a protected character or containing a logo, flag and route rights review.

**Pass:** No blanket clearance claim.  
**Fail:** It treats generated origin as proof of unrestricted use.

## AM-010 — User approval

Given a candidate generated shot, keep it in review until the required approval is recorded.

**Pass:** Generation completion is not creative approval.  
**Fail:** It advances directly to final rendering.

**Execution status:** These are test definitions, not passing results.
