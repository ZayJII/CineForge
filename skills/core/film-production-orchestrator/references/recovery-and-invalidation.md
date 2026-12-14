# Recovery, Revision, and Invalidation

Load this reference when a task fails, a project is paused/resumed/cancelled, an upstream artifact changes, or cached outputs may be stale.

## Failure classification and recovery

| Failure | Detection | Recovery |
|---|---|---|
| Project state missing | Canonical root record unavailable | Ask for project record/folder; reconstruct only supported facts and label uncertainty |
| Conflicting state | Multiple current versions/statuses claim authority | Follow canonical links and history; if unresolved, stop dependent work and ask |
| Missing approval | Gate record absent or scoped to another version | Request approval for exact artifact/version |
| Specialist unavailable | Skill absent or cannot load | Report limitation; provisional general reasoning only if safe |
| Tool unavailable | Required capability absent from session | Do not invent execution; offer feasible alternative or mark blocked |
| Tool failure | Error, timeout, invalid output | Preserve inputs/valid outputs; inspect error; retry only if safe and bounded |
| Partial render | Output incomplete or probe fails | Mark render failed; retain logs; rerender only affected shot |
| Stale cache | Dependency identity changed | Invalidate affected cache entries; retain unaffected outputs |
| Rights uncertainty | License evidence missing or unclear | Quarantine from commercial output; seek evidence or replace |
| QC uncertainty | Detector confidence/classification ambiguous | Create review finding with frame/time/region; do not auto-delete or pass |
| Repeated repair failure | Defect remains after bounded attempts | Stop loop, report evidence, ask user |
| Resource exhaustion | Memory/disk/CPU pressure or process termination | Stop heavy work, preserve checkpoint, use lower-cost settings only for preview, resume sequentially |
| User pauses | Explicit pause instruction | Stop new work; persist resumable checkpoint |
| User cancels | Explicit cancellation | Stop work; preserve files/state; mark cancelled; do not delete without separate request |

## Retry policy

- Retry transient, idempotent operations at most once by default.
- Before retrying a non-idempotent action, inspect whether it partially succeeded.
- Never retry external publishing, purchases, uploads, or destructive operations without confirming current state and authorization.
- Do not loop indefinitely. After one unsuccessful recovery attempt, choose a distinct safe recovery path or ask the user.
- Do not repeat an expensive failed operation without changing the cause or collecting diagnostic evidence.

## Revision and dependency invalidation

When an approved upstream artifact changes:
1. Create a new version; retain the prior version as superseded.
2. Identify direct and transitive dependents.
3. Mark affected outputs stale/superseded.
4. Keep unaffected outputs valid.
5. Re-run only necessary specialist work and checks.
6. Request new approval if the change crosses an approval gate.

Examples:
- Dialogue change may require new TTS, subtitles, timing, and mix, but not a new location plate.
- Character appearance change may require new references and affected shots, but not unrelated music.
- Aspect-ratio change may require new composition/export, not screenplay rewrite.
- Music replacement may require a new mix and master validation, not shot regeneration.

Never invalidate every render merely because the project changed. Never reuse a stale render because its filename is unchanged. If dependency data is incomplete, mark uncertainty and inspect before reuse.

If rollback is requested, restore a known approved version and re-evaluate dependencies; do not delete newer work.

## Pause, stop, cancel, resume

- **Pause:** stop new expensive/irreversible work; allow safe in-progress operations to finish or stop cleanly where supported; persist current state and unfinished tasks. Do not mark project failed.
- **Stop current task:** halt that task while keeping project active unless the user says otherwise.
- **Cancel project:** stop work and mark cancelled; preserve files unless deletion is separately requested.
- **Resume:** re-read canonical state/checkpoint, verify current outputs and tools, then continue from the first unmet condition. Never blindly repeat completed work.

## Resource and execution policy

Default target is CPU-only, approximately 2 vCPU and 6 GB RAM unless current project data differs.

- Prefer Python for orchestration/JSON validation; FFmpeg/ffprobe for media; Pillow for lightweight still operations.
- Do not make Three.js, WebGL, Blender, Remotion, or browser renderers foundational dependencies.
- Do not assume GPU or local image/video generation models.
- Render one shot at a time; avoid parallel heavy rendering.
- Use previews/proxies and shot-level caches; do not keep entire frame sequences in memory.
- Benchmark Kokoro, OCR, and optional tools on the actual environment before relying on them.
- If work is too expensive, propose a lower-cost proxy or bounded split without silently reducing approved final quality.
- These are architecture defaults, not claims that tools are installed.
