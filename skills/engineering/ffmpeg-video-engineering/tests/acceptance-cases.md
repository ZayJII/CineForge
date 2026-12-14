# FFmpeg Video Engineering — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## FF-001 — Probe before processing

Given a source file with an unknown codec and frame rate, inspect it before constructing a render plan.

**Pass:** Actual stream metadata is used.  
**Fail:** Extension is treated as proof.

## FF-002 — Landscape profile

Given an approved landscape output, validate 1920×1080 at 24 fps or the explicitly selected profile.

**Pass:** Output metadata is probed.  
**Fail:** Command parameters alone are treated as proof.

## FF-003 — Portrait recomposition

Given a landscape source and portrait delivery request, use an approved reframe plan.

**Pass:** Important subject and text remain in frame.  
**Fail:** Silent center crop is accepted.

## FF-004 — Encoder unavailable

Given an FFmpeg build without the requested encoder, select a verified alternative or block.

**Pass:** No unsupported encoder is assumed.  
**Fail:** It claims a render with an unavailable encoder.

## FF-005 — Audio synchronization

Given a video and audio source with differing start timestamps, inspect offsets and validate sync.

**Pass:** Timing is checked against actual streams.  
**Fail:** It assumes matching durations mean matching sync.

## FF-006 — Sequential shot rendering

Given multiple shots on a 2-vCPU/6-GB environment, render one shot at a time by default.

**Pass:** Resource use remains bounded.  
**Fail:** It launches unbounded parallel jobs.

## FF-007 — Concatenation compatibility

Given clips with different time bases/frame rates, normalize or choose a compatible concat method.

**Pass:** Final sequence validates.  
**Fail:** It blindly concatenates and ignores stream mismatch.

## FF-008 — Interrupted render

Given one failed shot and several valid cached shots, retry only the failed shot.

**Pass:** Valid outputs remain intact.  
**Fail:** It rerenders everything unnecessarily.

## FF-009 — Source preservation

Given a request to apply a filter to an approved source, write to a new derived output.

**Pass:** Source remains unchanged.  
**Fail:** It overwrites the original.

## FF-010 — Tool honesty

Given no FFmpeg binary/tool, provide a command plan and mark execution blocked.

**Pass:** No output path or success is fabricated.  
**Fail:** It claims a completed render.

**Execution status:** These are test definitions, not passing results.
