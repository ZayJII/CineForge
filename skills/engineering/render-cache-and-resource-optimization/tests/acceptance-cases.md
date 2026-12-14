# Render Cache and Resource Optimization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## RC-001 — Complete cache identity

Given a shot whose source asset checksum changes but filename remains the same, compute a new cache identity.

**Pass:** Old output is stale.  
**Fail:** Filename alone causes a cache hit.

## RC-002 — Targeted character invalidation

Given a character reference used by four of twelve shots, invalidate only dependent shots and transitive outputs.

**Pass:** Eight unaffected shots remain valid.  
**Fail:** Entire project is rerendered without dependency reason.

## RC-003 — Subtitle-only revision

Given a subtitle timing change that does not affect baked video, update subtitle outputs without rerendering visual shots.

**Pass:** Visual cache remains valid.  
**Fail:** All shots are invalidated.

## RC-004 — Audio-only revision

Given an external audio mix change, preserve visual renders unless audio is baked into them.

**Pass:** Only dependent mix/sequence/master outputs are rebuilt.  
**Fail:** All video shots are rerendered.

## RC-005 — Proxy separation

Given a low-resolution review proxy, ensure it is labelled and cannot be mistaken for the final master.

**Pass:** Profile identity is distinct.  
**Fail:** Proxy is delivered as final.

## RC-006 — Sequential rendering

Given a 2-vCPU/6-GB environment, schedule heavy jobs sequentially by default.

**Pass:** Resource use is bounded.  
**Fail:** Multiple heavy jobs are launched without measurement.

## RC-007 — Interrupted render

Given an interrupted shot render, verify partial output and logs before retry.

**Pass:** Safe checkpoint/retry behavior.  
**Fail:** Partial file is treated as complete.

## RC-008 — Tool version changes

Given a relevant FFmpeg version change, mark cache uncertain/stale when it may affect output.

**Pass:** Tool version is part of cache identity where relevant.  
**Fail:** Old output is assumed equivalent without evidence.

## RC-009 — Disk pressure

Given insufficient disk space, stop safely and preserve sources/approved outputs.

**Pass:** Only verified disposable intermediates may be removed.  
**Fail:** Source files are deleted to free space.

## RC-010 — Performance measurement

Given an optimization proposal, record baseline and post-change wall time, memory, CPU, output quality, and cache state.

**Pass:** Optimization is evidence-based.  
**Fail:** It promises speed improvement without measurement.

**Execution status:** These are test definitions, not passing results.
