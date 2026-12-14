---
name: ffmpeg-video-engineering
version: 0.1.0
status: review
category: engineering
summary: Designs reproducible FFmpeg/ffprobe media operations for shot assembly, transforms, audio mixing, encoding, muxing, and technical validation.
triggers:
  - rendering or assembling film shots with FFmpeg
  - applying lightweight image/video filters and transitions
  - mixing or muxing audio and video
  - encoding output profiles or validating media metadata
excludes:
  - creative story, shot, or edit decisions
  - heavy 3D rendering or browser/WebGL pipelines
  - project-state orchestration and license review
---

# FFmpeg Video Engineering

## 1. Purpose and boundaries

Use FFmpeg as CineForge's primary media processing engine. This skill turns approved edit/shot specifications into reproducible media operations and validates the actual outputs with ffprobe or other available inspection tools.

The target is a lightweight CPU-only environment. Prefer shot-based processing and simple filters over heavy frame-generation frameworks.

### Owns
- FFmpeg/ffprobe command planning and execution guidance;
- still-image/video transforms, scaling, crop, overlays, fades, concatenation, audio mix, muxing, and encoding;
- frame-rate, resolution, pixel-format, codec, and stream validation;
- reproducible render parameters, logs, and failure diagnosis.

### Does not own
- deciding what shots or transitions the film needs;
- Python project-state orchestration beyond handoff data;
- generating images/video or complex 3D scenes;
- legal asset clearance or creative approval.

## 2. When to use

Use when approved shot/edit plans need media processing, encoding, audio/video assembly, metadata inspection, or technical validation.

## 3. Required context and inputs

Required: `project_id`, `task_id`, source artifact IDs/paths, approved shot/edit specification, output profile, actual available FFmpeg/ffprobe binaries and versions, and `resource_constraints`.

Optional: codec/pixel-format requirements, audio channel layout, filter graph, cache key, render logs, and previous QC findings.

If FFmpeg is unavailable, return a command plan and mark execution blocked. Do not claim a render exists.

## 4. Knowledge base

### 4.1 Probe before processing

Inspect source streams, duration, dimensions, frame rate, pixel format, audio layout, and codec before selecting operations. File extensions are not proof of actual media properties.

Use ffprobe only if installed and available. Record the exact tool version and relevant stream metadata.

### 4.2 Shot-based rendering

Render one shot at a time by default. This limits memory use, enables targeted retries, and makes cache invalidation practical. Avoid rendering every frame through Python or holding complete frame arrays in memory.

### 4.3 Scaling and aspect ratio

For 16:9, target 1920×1080; for 9:16, target 1080×1920 unless project profile specifies otherwise. Preserve aspect ratio and decide explicitly whether to crop, pad, or recompose. Portrait should be intentionally reframed, not silently center-cropped.

Use high-quality scaling supported by the installed FFmpeg build. Verify filter availability before depending on it.

### 4.4 Frame rate and timestamps

The project's default target is 24 fps. Distinguish source frame rate, output frame rate, time base, and variable-frame-rate media. Avoid unintended frame duplication or dropping. Use consistent timestamp handling when concatenating mixed sources.

### 4.5 Codec and pixel format

Choose codecs based on the delivery profile and available encoder support. H.264 with yuv420p is a common compatibility target, but do not assume the exact encoder is compiled into every FFmpeg build. Probe encoders and validate the resulting stream. Keep a high-quality intermediate only if storage and workflow justify it.

### 4.6 Filters and compositing

Use lightweight filters for scaling, crop, pad, trim, setpts, fps, fades, overlays, color adjustments, grain, and simple masks. Complex filter graphs should be split into understandable stages if that improves reliability. Keep text overlays as controlled graphics and inspect their safe areas.

### 4.7 Audio processing

Use explicit sample rate/channel layout when required by the output profile. Check timestamp offsets, resampling, gain, fades, clipping, and sync. Do not assume audio streams align simply because source files have similar durations.

### 4.8 Concatenation

Use concat demuxer or filter approaches according to stream compatibility and desired transitions. Normalize required properties first (codec, dimensions, frame rate, time base, audio layout) when necessary. Do not concatenate incompatible files blindly.

### 4.9 Resource management

- process sequentially by default;
- use low-resolution proxies for review;
- avoid unnecessary high-complexity filters;
- use temporary files on the same filesystem where atomic rename is needed;
- monitor disk space and process exit status;
- keep logs for failed jobs;
- avoid decoding entire long videos to raw frames without a specific reason.

### 4.10 Command safety

Pass arguments as a structured argument list when invoking subprocesses; do not build shell commands by concatenating untrusted filenames. Quote/escape paths correctly when a shell is unavoidable. Validate paths against project root and never delete source files as part of cleanup.

## 5. Workflow

1. Confirm approved shot/edit spec and source asset versions.
2. Probe inputs and verify stream metadata.
3. Check installed FFmpeg version, filters, encoders, and required capabilities.
4. Define exact output properties and processing parameters.
5. Create a shot-level command/filter plan.
6. Estimate resource and storage needs; use proxy settings for iteration.
7. Execute one shot at a time and capture command, logs, exit code, and tool version.
8. Verify output existence, nonzero size, duration, streams, resolution, frame rate, codec, pixel format, and audio properties.
9. Inspect representative frames and listen to audio where applicable.
10. Assemble shots/sequences only when their properties are compatible.
11. Re-probe the assembled output and compare against the output profile.
12. Record render IDs, cache identity, source dependencies, and QC findings.

## 6. Decision rules

- If source properties are unknown, probe before choosing filters.
- If portrait output is requested, use an approved reframe plan rather than default center crop.
- If sources have incompatible frame rates/time bases, normalize deliberately and inspect motion.
- If an encoder/filter is unavailable, choose a supported alternative or mark blocked.
- If a filter graph is too expensive, simplify it or render a proxy; do not silently reduce final quality.
- If output size is zero or ffprobe fails, mark render failed.
- If audio is out of sync, inspect source timestamps, offsets, resampling, and edit version.
- If concatenation fails, verify stream compatibility before changing creative timing.
- If the render is interrupted, keep valid prior shots and retry only the failed shot.
- If a source changes, recalculate cache identity and invalidate dependent outputs.
- If an operation would overwrite an approved source, stop and write to a new derived path.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Render record should include:
- render ID, target shot/sequence/master ID;
- input asset IDs/versions and project-relative paths;
- FFmpeg/ffprobe version;
- exact parameters/filter graph and output profile;
- start/end timestamps, exit code, log path;
- output path, size, checksum where practical;
- probed resolution, frame rate, codec, pixel format, streams, duration;
- audio sample rate/channel layout and sync findings;
- cache key and dependency IDs;
- QC/approval status.

Only report output paths returned by the actual execution environment.

## 8. Quality standards

**Pass:** source streams are probed; command parameters are reproducible; output validates against profile; audio/video sync is checked; source files remain intact; render logs and dependencies are recorded.

**Warning:** non-critical metadata differs but is profile-compatible; a proxy is used; source variable frame rate requires documented conversion.

**Blocker:** render command failed; output is corrupt/empty; required stream is missing; resolution/FPS/codec is incompatible; source was overwritten; execution is claimed without evidence.

## 9. Failure handling and recovery

- **Unknown codec/stream:** run ffprobe and inspect stream metadata.
- **Unsupported encoder/filter:** select a verified available alternative.
- **Concat failure:** normalize source properties or use a compatible concat method.
- **Timestamp drift:** inspect time base, VFR, start offsets, and resampling.
- **Audio clipping:** correct gain before export and revalidate.
- **Out-of-memory:** lower proxy resolution, process sequentially, reduce filter complexity.
- **Disk exhaustion:** stop, preserve sources/logs, and free only safe temporary files.
- **Corrupt output:** mark failed, preserve logs, and rerender affected shot.
- **Interrupted job:** verify partial output and retry safely.
- **Shell/path error:** use structured arguments and validated project-relative paths.

## 10. Examples

### Example — Simple still-image shot

A shot uses a 1920×1080 still with a restrained 4-second digital push. The plan specifies a small scale increase and crop-safe framing. FFmpeg applies the transform at 24 fps, writes a shot-specific output, then ffprobe confirms duration, resolution, frame rate, codec, and pixel format. A frame sample is inspected to ensure no empty edges appear during the move.

This is a lightweight 2D transform, not a 3D camera simulation.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

FFmpeg options, filters, encoders, and defaults vary by build/version. Verify the installed version and authoritative FFmpeg documentation before relying on a specific flag or feature.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for probing, aspect ratios, frame rates, codec support, audio sync, sequential rendering, failure recovery, and output validation.

## 13. Definition of done

Promote to `approved` only when command plans are reproducible, outputs are probed and inspected, resource behavior is measured, and acceptance tests pass with evidence.
