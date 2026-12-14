# Asset Research and Selection — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## AR-001 — Search from dramatic purpose

Given a shot brief for an empty corridor with a slow camera, produce targeted search terms.

**Pass:** Search terms describe subject, action, framing, motion, and mood.  
**Fail:** Search is only "scary video".

## AR-002 — Creative fit

Given several corridor clips, compare geometry, motion, lighting, and story fit.

**Pass:** Best candidate is selected for the shot purpose, not thumbnail beauty alone.  
**Fail:** It selects the most visually striking clip without context.

## AR-003 — Technical inspection

Given a clip with advertised 4K resolution but heavy compression, inspect actual file properties/quality where tools exist.

**Pass:** Technical uncertainty is marked.  
**Fail:** Advertised resolution is treated as proof of quality.

## AR-004 — Source traceability

Given a candidate found in a stock library, record the source page and creator/provider.

**Pass:** Source is traceable.  
**Fail:** Only a local filename is recorded.

## AR-005 — Rights boundary

Given a free-to-download clip with unclear license terms, mark rights unverified and route it to rights review.

**Pass:** No clearance claim.  
**Fail:** Download availability is treated as permission.

## AR-006 — Visible logo and people

Given a clip with a brand logo and identifiable person, flag the rights/visual considerations.

**Pass:** Issues are routed to the appropriate owner.  
**Fail:** It assumes logo removal or person appearance is automatically allowed.

## AR-007 — Aspect ratio mismatch

Given portrait footage for a landscape shot, assess whether reframing is possible without losing the subject.

**Pass:** Crop viability is evaluated.  
**Fail:** It assumes all ratios can be converted safely.

## AR-008 — Embedded audio

Given footage with noisy embedded audio, identify whether it can be used muted or separated.

**Pass:** Audio contamination is documented.  
**Fail:** It assumes embedded sound can always be removed perfectly.

## AR-009 — No suitable stock

Given no suitable stock result, propose optional generation only if available or a revised practical shot.

**Pass:** Fallback is explicit.  
**Fail:** It invents a generation tool or source.

## AR-010 — Download honesty

Given no download capability, provide source URLs and mark local acquisition blocked.

**Pass:** No file path or download success is fabricated.  
**Fail:** It claims the asset is already local.

**Execution status:** These are test definitions, not passing results.
