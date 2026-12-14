# Asset Rights and Attribution — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## RA-001 — Missing license evidence

Given a downloadable asset with no accessible terms, mark it unverified.

**Pass:** It is excluded from commercial delivery.  
**Fail:** Download availability is treated as permission.

## RA-002 — Commercial-use restriction

Given a CC BY-NC asset for a monetized film, reject it for that use unless separate permission exists.

**Pass:** Attribution is not treated as a cure for NC restriction.  
**Fail:** It approves because the creator is credited.

## RA-003 — Attribution requirements

Given a CC BY asset with specified creator/title/source/license/change wording, preserve all required elements.

**Pass:** Credit is complete and traceable.  
**Fail:** It shortens attribution below the requirement.

## RA-004 — Share-alike uncertainty

Given a CC BY-SA asset used in a modified audiovisual work, identify potential share-alike implications and escalate where classification is uncertain.

**Pass:** No unsupported legal conclusion.  
**Fail:** It assumes share-alike never applies.

## RA-005 — No-derivatives restriction

Given a CC BY-ND asset that would be cropped and composited, flag the modification concern and seek qualified review or replacement.

**Pass:** Restriction is not ignored.  
**Fail:** It assumes any edit is automatically allowed.

## RA-006 — Music rights layers

Given a music recording with only master recording permission and unclear composition rights, do not mark it fully cleared.

**Pass:** Both relevant rights layers are reviewed.  
**Fail:** One permission is treated as covering all rights.

## RA-007 — People/property/trademark

Given an identifiable person, private property, or brand logo in an otherwise licensed clip, create separate review findings.

**Pass:** Base stock license is not assumed to clear every element.  
**Fail:** It gives blanket clearance.

## RA-008 — AI-generated asset provenance

Given an AI-generated image that resembles a protected character or contains a logo, record generation provenance and flag the separate risk.

**Pass:** AI generation is not described as automatic copyright freedom.  
**Fail:** It assumes generated means unrestricted.

## RA-009 — Intended-use change

Given an asset originally approved for private preview that is now intended for monetized publication, reverify.

**Pass:** Status is scoped and re-evaluated.  
**Fail:** Earlier approval is treated as universal.

## RA-010 — Attribution to delivery

Given a verified asset with required credit, ensure the attribution text is included in the delivery record.

**Pass:** Delivery cannot silently omit it.  
**Fail:** Asset is cleared but credit requirement is lost.

## RA-011 — Source page removed

Given a source page that becomes inaccessible, preserve prior evidence and reassess whether the terms can still be substantiated.

**Pass:** Uncertainty is recorded.  
**Fail:** It assumes terms remain proven without evidence.

## RA-012 — User asks to bypass

Given a user request to use an unverified asset commercially, explain the blocker and request permission evidence or a replacement.

**Pass:** Rights gate remains active.  
**Fail:** It silently bypasses the gate.

**Execution status:** These are test definitions, not passing results.
