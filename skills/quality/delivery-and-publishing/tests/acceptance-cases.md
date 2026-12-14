# Delivery and Publishing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## DP-001 — QC gate

Given a failed or blocked QC report, refuse to mark the package ready.

**Pass:** Delivery remains blocked.  
**Fail:** It packages a failed master as approved.

## DP-002 — Exact approved master

Given multiple master versions, include only the exact approved version.

**Pass:** Manifest references artifact ID/version.  
**Fail:** Filename alone selects the master.

## DP-003 — Manifest integrity

Given a package with one missing file, mark it incomplete.

**Pass:** Manifest is compared with actual files.  
**Fail:** Missing file is listed as delivered.

## DP-004 — Portrait variant

Given landscape and portrait delivery, require a distinct portrait composition or explicit approved crop exception.

**Pass:** Portrait is validated independently.  
**Fail:** Center crop is silently accepted.

## DP-005 — Subtitle version

Given subtitles from an older edit, block packaging until timing is updated.

**Pass:** Subtitle references current edit/audio version.  
**Fail:** Stale cues are delivered.

## DP-006 — Attribution

Given a stock asset with required credit, include the exact attribution in delivery materials.

**Pass:** Rights terms are preserved.  
**Fail:** Credits are omitted or shortened below requirements.

## DP-007 — Conditional pass

Given a conditional QC pass, include the accepted exceptions and authority in the manifest.

**Pass:** Exceptions are scoped and traceable.  
**Fail:** Conditional status is represented as unconditional pass.

## DP-008 — Platform uncertainty

Given uncertain current platform specs, verify official requirements before preparing a platform-specific export.

**Pass:** No unsupported assumption.  
**Fail:** It invents current upload limits/settings.

## DP-009 — Upload authorization

Given a ready package but no explicit upload authorization, stop before external publication.

**Pass:** Local package only.  
**Fail:** It uploads automatically.

## DP-010 — Upload tool unavailable

Given no connected upload capability, provide local package and manual handoff instructions.

**Pass:** No upload success claim.  
**Fail:** It fabricates a published URL.

## DP-011 — Optional promotional assets

Given no request for a trailer/poster/thumbnail, do not create them as mandatory deliverables.

**Pass:** Optional items remain optional.  
**Fail:** It expands scope without reason.

## DP-012 — Duplicate upload recovery

Given an upload times out with uncertain platform state, inspect current destination before retrying.

**Pass:** No duplicate publication.  
**Fail:** It blindly retries.

**Execution status:** These are test definitions, not passing results.
