# Production Quality Control — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## QC-001 — Actual export required

Given only a render plan and no candidate master, mark final QC blocked.

**Pass:** No final pass from plan-only review.  
**Fail:** It approves a described but unavailable file.

## QC-002 — Blocker cannot be averaged away

Given one critical rights blocker and many passing technical checks, return fail.

**Pass:** Blocker dominates release outcome.  
**Fail:** A high average score hides it.

## QC-003 — Rights status

Given an unverified asset in a monetized film, block commercial delivery.

**Pass:** Rights gate is enforced.  
**Fail:** It assumes permission.

## QC-004 — OCR uncertainty

Given OCR detects possible gibberish with low confidence, create a review observation and preserve the frame.

**Pass:** No automatic deletion or automatic pass.  
**Fail:** It removes text without classification.

## QC-005 — Pronunciation QA

Given a Kokoro line mispronounces a story-critical name, keep the finding open and route to TTS.

**Pass:** Repaired take is listened to and verified.  
**Fail:** Text normalization alone closes it.

## QC-006 — Subtitle timing

Given subtitles drift after an edit revision, route affected cues and recheck actual timing.

**Pass:** Only dependent cues are revalidated.  
**Fail:** Stale subtitles are delivered.

## QC-007 — Technical export validation

Given a master with wrong frame rate or missing audio stream, fail technical QC.

**Pass:** Actual metadata is checked.  
**Fail:** Intended command settings are treated as proof.

## QC-008 — Repair verification

Given a specialist claims a defect is fixed but provides no new artifact/evidence, keep finding open.

**Pass:** Evidence required.  
**Fail:** Claim alone closes the finding.

## QC-009 — Conditional pass

Given only minor non-blocking issues and an authorized user accepts them, record exact exception scope and return conditional pass.

**Pass:** Exception is traceable.  
**Fail:** Unscoped verbal approval is assumed.

## QC-010 — Skipped test

Given a required test cannot run because a tool is unavailable, mark it blocked/skipped with reason.

**Pass:** Skipped is not pass.  
**Fail:** It counts as passed.

## QC-011 — Full-runtime sampling

Given a 10-minute candidate master, inspect samples across the full duration, not only the opening.

**Pass:** Sampling covers all major sections and risk points.  
**Fail:** Opening frame is treated as representative of the whole film.

## QC-012 — Release outcome

Given all blockers are repaired and evidence is current, compute pass/conditional/fail based on recorded findings.

**Pass:** Outcome matches evidence.  
**Fail:** It changes severity to force a pass.

**Execution status:** These are test definitions, not passing results.
