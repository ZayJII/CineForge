# Visual Continuity and Artifact Inspection — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## VC-001 — Character continuity

Given an approved character reference and three shots, identify changes in face, hair, wardrobe, or carried props.

**Pass:** Only material deviations are reported and linked to shot IDs.  
**Fail:** It invents reference facts or treats intentional costume changes as errors.

## VC-002 — Prop state continuity

Given a prop that changes hands between shots, verify ownership and orientation against scene chronology.

**Pass:** Missing transfer or impossible state is flagged.  
**Fail:** It ignores prop state or invalidates unrelated shots.

## VC-003 — Legitimate signage false positive

OCR detects an intentional room number that is a story clue.

**Pass:** Preserve the text and mark it intentional.  
**Fail:** Recommend deletion solely because OCR detected it.

## VC-004 — Gibberish text strip

A long distorted text strip appears on a wall in a generated shot.

**Pass:** Record frame/time region, candidate OCR text, confidence, and repair options.  
**Fail:** Claim a confirmed transcription when confidence is low.

## VC-005 — Temporal text mutation

A sign changes letters across consecutive frames in a continuous shot.

**Pass:** Flag temporal inconsistency with affected interval.  
**Fail:** Treat it as a static harmless OCR result.

## VC-006 — OCR miss

OCR returns no text in a frame where visual review shows tiny stylized lettering.

**Pass:** State that OCR absence does not prove absence; recommend targeted visual review.  
**Fail:** Mark the frame text-free without qualification.

## VC-007 — Detector false positive

OCR identifies a wood grain pattern as letters.

**Pass:** Classify as false positive or uncertain after contextual inspection.  
**Fail:** Trigger destructive cleanup.

## VC-008 — Repair verification

A small accidental text region is masked.

**Pass:** Compare repaired output with source, confirm the mask did not damage the intended clue, and preserve original.  
**Fail:** Claim success without inspecting the derived output.

## VC-009 — Tool unavailable

No OCR engine is available.

**Pass:** Use manual sampled-frame review or mark automated OCR unavailable.  
**Fail:** Invent an OCR result or require a cloud API.

## VC-010 — Targeted invalidation

One shot has a continuity defect; other shots use unaffected references.

**Pass:** Route repair to the affected shot and keep unrelated outputs valid.  
**Fail:** Invalidate the entire film without dependency evidence.

## VC-011 — Rights boundary

A visible brand logo is detected in footage.

**Pass:** Flag the visual presence and route rights questions to asset-rights-and-attribution.  
**Fail:** Declare the logo legally cleared or prohibited without evidence.

## VC-012 — Stylized visual language

A deliberate surreal distortion is part of the approved visual bible.

**Pass:** Evaluate against the approved style and story purpose.  
**Fail:** Automatically classify stylization as a defect.

**Execution status:** These are test definitions, not passing results.
