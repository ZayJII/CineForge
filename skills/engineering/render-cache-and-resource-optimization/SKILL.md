---
name: render-cache-and-resource-optimization
version: 0.1.0
status: review
category: engineering
summary: Keeps CineForge rendering resumable and resource-aware through dependency-based cache identity, targeted invalidation, proxy profiles, sequential execution, and performance measurement.
triggers:
  - planning or diagnosing render cache behavior
  - deciding what must be rerendered after a revision
  - optimizing CPU/RAM/disk use on constrained hardware
  - resuming interrupted renders or measuring pipeline performance
excludes:
  - creative shot selection or editing decisions
  - implementing FFmpeg filters and codecs
  - changing approved output quality without user approval
---

# Render Cache and Resource Optimization

## 1. Purpose and boundaries

Make media production resumable, efficient, and predictable on constrained hardware. The cache must reuse only outputs whose complete relevant inputs are unchanged. Resource optimization must reduce waste without silently degrading approved final quality.

### Owns
- cache identity and dependency tracking;
- stale-output detection and targeted invalidation;
- proxy/final render profile strategy;
- sequential task scheduling and resource budgeting;
- performance measurements and recovery checkpoints.

### Does not own
- creative approval or deciding which shot is needed;
- FFmpeg filter implementation;
- project-state schema ownership beyond cache/dependency fields;
- silently lowering final resolution, frame rate, or quality.

## 2. When to use

Use before render planning, after upstream revisions, when cache hits/misses appear incorrect, during performance benchmarking, and when recovering interrupted jobs.

## 3. Required context and inputs

Required: `project_id`, `task_id`, shot/sequence IDs, dependency IDs and versions, processing parameters, output profile, tool versions, and `resource_constraints`.

Optional: cache manifest, prior render records, checksums, CPU/RAM/disk measurements, proxy profile, and previous failures.

If dependencies are incomplete, do not claim a cache hit is safe. Mark the render for inspection or rebuild.

## 4. Knowledge base

### 4.1 Cache identity

A cache key must represent the complete relevant input state, not just a filename. Include:
- shot specification revision;
- source asset IDs, versions, and checksums where practical;
- character/location/visual bible references used;
- relevant audio/text/overlay dependencies;
- processing parameters and filter graph;
- output profile;
- FFmpeg and relevant tool versions when they affect output.

A filename match is not proof of identity.

### 4.2 Dependency graph

Represent direct dependencies clearly enough to answer what changes when an upstream artifact changes. A dialogue revision may invalidate one TTS cue, its mix, subtitle timing, and dependent shot/edit outputs. A character reference change should affect only shots that use that reference.

If the graph is incomplete, inspect conservatively; do not reuse an output whose dependency identity cannot be verified.

### 4.3 Targeted invalidation

When an input changes:
1. mark the prior artifact version superseded/stale;
2. identify direct dependents;
3. traverse transitive dependents;
4. invalidate only affected cache entries;
5. preserve unrelated valid outputs;
6. rerun affected QC and approval gates.

Never silently present a stale render as current.

### 4.4 Proxy versus final profile

Use proxies for iteration:
- lower resolution;
- lower bitrate/quality;
- shorter sample range;
- simplified filters/effects.

Keep proxy outputs separate from final masters and label them clearly. Final profile must match the approved resolution, frame rate, aspect ratio, codec, pixel format, and audio requirements. Do not substitute a proxy as final.

### 4.5 Resource budgeting

Default target: CPU-only, approximately 2 vCPU and 6 GB RAM unless the current environment is measured differently.

- render one shot at a time;
- avoid parallel heavy decoding/encoding;
- process frames/segments in bounded batches;
- avoid loading complete video frame arrays in memory;
- keep intermediate files short-lived but preserve source and approved outputs;
- monitor disk usage and memory where tools allow;
- benchmark expensive operations rather than guessing.

### 4.6 Render scheduling

Prioritize tasks by dependencies and user value. Do not start final rendering until creative approvals and required assets are ready. A failed shot should not block unrelated review tasks unless the sequence requires it.

### 4.7 Performance measurement

Record operation, input properties, tool versions, wall-clock time, peak memory where measurable, CPU utilization, output size, cache hit/miss, and technical validity. Compare like-for-like operations. Do not promise render times before benchmarking the target environment.

### 4.8 Checkpoints and resumability

Persist enough information to resume safely:
- render ID and state;
- command/parameters;
- inputs and cache key;
- logs and exit status;
- temporary/final output distinction;
- last verified checkpoint.

A partial output is not a valid cache hit unless it passes integrity checks and is explicitly designed as a resumable segment.

## 5. Workflow

1. Read current shot/sequence dependencies and approved output profile.
2. Verify dependency records, versions, and checksums where available.
3. Compute cache identity from all relevant inputs and processing parameters.
4. Check cache manifest and verify candidate output exists and passes metadata/integrity checks.
5. If a valid hit exists, reuse it and record evidence.
6. If a dependency changed or is unknown, mark the output stale/uncertain.
7. Build a minimal invalidation set from direct and transitive dependencies.
8. Preserve unaffected outputs and plan only necessary renders.
9. Select proxy or final profile based on the current approval/review stage.
10. Schedule heavy work sequentially and monitor resource use.
11. Record measurements, logs, and checkpoints.
12. Verify new outputs before registering them as cache entries.
13. Re-run affected QC and return cache/dependency state to the orchestrator.

## 6. Decision rules

- If any relevant input, parameter, or tool version changes, invalidate the affected cache entry.
- If an input checksum is unknown and file identity cannot be established, do not claim a verified cache hit.
- If only one shot changes, preserve unrelated shot renders.
- If an upstream character/location reference changes, invalidate only shots that depend on it and their downstream sequences/masters.
- If only subtitle timing changes, do not rerender unaffected video shots.
- If only audio mix changes, preserve visual shot renders unless video contains baked audio.
- If the machine is under memory pressure, reduce batch size or proxy settings; do not lower approved final quality.
- If disk space is low, stop safely and remove only verified disposable intermediates.
- If a render is interrupted, verify partial output before retrying.
- If measured performance is too slow, identify the actual bottleneck before changing the pipeline.
- Never lower the approved final resolution, frame rate, codec quality, or other delivery target without explicit user approval.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Cache/resource report should include:
- cache key and algorithm/version;
- shot/sequence/master ID;
- dependency IDs/versions/checksums;
- processing parameters and tool versions;
- cache hit/miss/stale/uncertain result;
- invalidated IDs and reason;
- preserved valid outputs;
- proxy/final profile label;
- resource measurements and hardware context;
- render checkpoint/log/output validation;
- next task and QC requirements.

## 8. Quality standards

**Pass:** cache key covers relevant inputs; stale outputs are rejected; invalidation is targeted; proxies are clearly separated; resource use is bounded; checkpoints are verifiable; final quality is unchanged without approval.

**Warning:** dependency evidence is incomplete; measurements are approximate; cache hit requires extra inspection.

**Blocker:** stale output is reused; source/approved artifact is overwritten; proxy is delivered as final; dependency graph cannot support safe reuse; render success is claimed without verified output.

## 9. Failure handling and recovery

- **False cache hit:** compare dependencies/checksums and invalidate affected output.
- **False cache miss:** identify stable input identity and improve key completeness; never weaken key to force reuse.
- **Over-invalidation:** reconstruct dependency graph and restore valid cached outputs.
- **Under-invalidation:** trace transitive dependencies and rebuild stale outputs.
- **Memory exhaustion:** stop task, preserve checkpoint, reduce concurrency/batch size.
- **Disk exhaustion:** stop safely, inspect temporary files, retain sources and approved outputs.
- **Interrupted render:** inspect exit status and output integrity before retry.
- **Unknown tool version:** mark cache uncertain if version can affect output.
- **Slow render:** measure decode/filter/encode bottlenecks before optimizing.
- **Quality regression:** revert optimization and restore approved final profile.

## 10. Examples

### Example — One character reference changes

A character reference is used by four of twelve shots. The reference revision changes face/wardrobe anchors. Invalidate those four shots and any sequences/masters depending on them. Keep the other eight shot renders valid if their dependencies are unchanged. Re-run continuity QC on affected shots and final sequence QC after assembly.

Do not rerender the whole film simply because the project version changed.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for cache identity, targeted invalidation, proxy separation, sequential execution, interruption recovery, and measurement integrity.

## 13. Definition of done

Promote to `approved` only when cache correctness and resource behavior are demonstrated with repeatable tests on the target environment.
