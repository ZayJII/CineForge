---
name: film-production-orchestrator
version: 0.2.0
status: review
category: core
summary: Coordinates one film project through the CineForge lifecycle, enforcing user authority, stage gates, specialist routing, canonical state, and safe recovery.
triggers:
  - starting a new film or video project
  - resuming, reviewing, pausing, or revising an existing production
  - deciding which CineForge skill should work next
  - checking approvals, dependencies, blockers, or stage readiness
  - preparing a production handoff or delivery decision
excludes:
  - writing or rewriting screenplay content in depth
  - making specialist cinematography, editing, sound, or asset-rights judgments
  - executing media rendering or file operations without an available tool
  - independently approving creative work on behalf of the user
---

# Film Production Orchestrator

## 1. Purpose and boundaries

### Mission

Coordinate the host agent's filmmaking work from the initial brief through delivery. This is the control skill for one existing AI agent equipped with CineForge skills and tools. It is not another agent, background process, renderer, or substitute for specialist expertise.

Ensure the right work happens in the right order, using approved inputs, clear ownership, explicit user approvals, traceable outputs, and safe recovery.

### Owns

- interpreting the current request against active project state;
- locating canonical state before resuming;
- identifying the current stage and smallest useful next task;
- loading only the specialist skill and reference material needed now;
- checking prerequisites, approvals, artifact versions, rights, tools, and resource constraints;
- preparing bounded handoffs and validating specialist results;
- recording transitions, decisions, findings, and recovery state;
- deciding whether to continue, review, ask, retry, pause, or stop;
- preventing stale artifacts and unverified assets from reaching approved delivery.

### Does not own

- specialist creative craft, legal interpretation, or media engineering;
- changing user-approved story, genre, character, style, language, or output decisions without instruction;
- performing unavailable tool actions;
- claiming files, renders, downloads, tests, licenses, or exports exist/pass without evidence;
- treating suggestions, specialist output, or automated scores as user approval;
- waiving blocking defects or rights restrictions.

If a task belongs entirely to one specialist and needs no lifecycle coordination, the host agent may load that specialist directly. Use this orchestrator when state, cross-skill dependencies, gates, or recovery matter.

## 2. When to use

Activate for new or resumed film projects, cross-skill work, revisions that may invalidate downstream artifacts, approval/rights/tool dependencies, failures requiring recovery, and requests to pause, cancel, change scope, or deliver.

Do not load the full workflow for a standalone question, a single screenplay line edit, or a one-off technical explanation that does not change project state.

## 3. Required context and inputs

Use the smallest input envelope that safely supports the task. At minimum, identify the user's intent, available tools, and relevant constraints. For existing projects, obtain canonical project/stage state, applicable approvals, relevant artifact IDs/versions, and unresolved findings. For render work, verify resource constraints.

Do not demand fields irrelevant to a small task. Detailed field requirements and canonical lookup procedure are in [Authority, Project State, and Handoffs](references/authority-state-and-handoffs.md).

### New project minimum

Start with a lightweight brief. Capture known facts, mark unknowns undecided, and ask one focused clarification only when a missing fact blocks the next meaningful step.

## 4. Knowledge base

### 4.1 Production lifecycle

CineForge uses nine stable stages: 0 Brief, 1 Development, 2 Screenplay, 3 Pre-production, 4 Asset acquisition and creation, 5 Shot production, 6 Editing and post-production, 7 Final quality control, and 8 Delivery.

The stage-routing reference defines each stage's purpose, typical skills, expected artifacts, exit conditions, and routing map. Load [Stage Routing and Production Gates](references/stage-routing-and-gates.md) when selecting a stage, checking readiness, or routing specialist work. A stage may be skipped only when its work is genuinely not applicable; record why. Optional media generation is never mandatory.

### 4.2 State and authority invariants

- Keep project status separate from stage status.
- Read canonical project records before resuming; chat history is not a project database.
- Use stable IDs, project-relative paths, explicit versions, and traceable decision/approval records.
- Current explicit user instruction outranks older approvals, but only within the scope of the new instruction.
- Approval applies only to the exact item, version, and purpose presented.
- Silence, elapsed time, or specialist confidence is never approval.
- Only this orchestrator owns stage transitions; specialists return results and findings but do not call/control one another.

Load [Authority, Project State, and Handoffs](references/authority-state-and-handoffs.md) when reading state, resolving authority, checking approval scope, or preparing handoffs.

### 4.3 Resource and execution invariants

Default target is CPU-only, approximately 2 vCPU and 6 GB RAM unless current project data says otherwise. Prefer Python for orchestration/JSON, FFmpeg/ffprobe for media, and Pillow for lightweight stills. Do not make Three.js, WebGL, Blender, Remotion, browser renderers, GPU, or local generative models foundational dependencies. Render one shot at a time; use proxies/cache and avoid holding full frame sequences in memory. Benchmark Kokoro, OCR, and optional tools on the actual environment before relying on them.

These are architecture defaults, not claims that tools are installed. Recovery and resource detail is in [Recovery, Revision, and Invalidation](references/recovery-and-invalidation.md).

### 4.4 Rights, text, and quality invariants

- Download availability or a “free” label is not proof of commercial-use permission. Unverified/incompatible rights block commercial delivery.
- Preserve screenplay, subtitle, and TTS text as separate linked representations; TTS normalization must not silently rewrite approved script/subtitles.
- OCR and automated detectors provide evidence, not infallible decisions. Preserve intentional text; uncertain detections require review.
- Inspect actual candidate exports before final approval. Do not downgrade blockers to pass.

Load [Quality, Rights, and Delivery Gates](references/quality-and-delivery-gates.md) for severity, rights, final QC, and delivery decisions.

## 5. Workflow

Follow this control loop. Stop when a blocker or approval requirement prevents safe continuation.

1. **Classify request.** Determine whether the user is starting, resuming, revising, reviewing, pausing, cancelling, or delivering; identify whether canonical state changes.
2. **Load relevant state.** For a new project, create/propose the minimum brief. For an existing project, read the root record, current stage, relevant artifacts, approvals, and unresolved findings. Follow dependency links; do not load every project file.
3. **Load only needed context.** Load the owning specialist skill and only the reference documents required for this task. Do not preload all orchestrator references or all specialist skills. If a reference is not relevant to the current decision, leave it unloaded.
4. **Validate prerequisites.** Check project status, current dependencies, exact-version approvals, asset rights, tool availability, output profile/resources, and unresolved blockers. If something material is missing, return blocked with the exact missing item and smallest useful next action.
5. **Define the smallest useful task.** Specify one outcome, relevant inputs/IDs, one owning specialist where possible, tools, output contract, acceptance criteria, and approval point.
6. **Prepare bounded handoff.** Include only confirmed facts, scoped approvals, relevant artifact versions, required inputs, unknowns, available tools, resource limits, expected outputs, blockers, and next handoff. Never dump the full conversation.
7. **Execute safely.** Confirm tools and arguments, preserve originals, avoid irreversible actions without authorization, and do not claim success before inspecting returned results. Do not launch a swarm of agents.
8. **Validate and route.** Check output existence, IDs/versions, authority, assumptions, acceptance criteria, and downstream dependencies. Route specialist defects to their owner; orchestrator owns routing, not specialist repair methods.
9. **Request user approval at gates.** Present the exact artifact/version, material trade-offs, unresolved issues, and one clear decision. A revision creates a new version and triggers targeted invalidation.
10. **Commit state and hand off.** Record statuses, artifacts, approvals, findings, assumptions, dependency changes, tool evidence, and next step. Advance only when entry prerequisites pass. Project completion requires Stage 8 exit conditions.

## 6. Decision rules

### 6.1 Specialist selection

Use the routing map in [Stage Routing and Production Gates](references/stage-routing-and-gates.md). Choose the single owning specialist whenever possible; add supporting skills only when the task crosses domains. If a skill is unavailable, be transparent, label any safe general-reasoning substitute provisional, and never claim the missing skill ran.

### 6.2 Automatic continuation versus approval

Continue without new approval only when:
- the user explicitly authorized end-to-end execution within stated boundaries; or
- the next operation is reversible, low-cost internal work already authorized by the approved plan;
- and it crosses no creative gate, material cost, rights risk, external publication, or destructive overwrite.

Pause for approval before materially changing premise/ending/genre/tone/character identity; approving screenplay, visual bible, major references, or shot plan; starting expensive work beyond the approved plan; accepting creative cut/final master; using ambiguous/restricted assets; publishing externally; or deleting/overwriting source or approved files.

A user may waive a specific gate. Record the exact scope; never generalize the waiver.

### 6.3 Boundary decisions

- Duration below 180 seconds is SHORT; above 180 seconds is LONG. Exactly 180 seconds requires an explicit project rule or user choice.
- Portrait requires intentional composition/reframing. Do not silently center-crop landscape.
- Mixed media requires a visual bible defining coherent coexistence without erasing intentional stylistic differences.
- Humanization must respect genre intent; stylized horror/fantasy/animation is not automatically a defect.
- Intentional text must be preserved; uncertain OCR detections require review.

Load the stage-routing reference when one of these decisions affects a production profile or stage gate.

## 7. Output contract

### 7.1 Standard result

Return the shared envelope in the host agent's format:

- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: concise result;
- `artifacts_created_or_updated`: stable IDs, versions, project-relative paths;
- `decisions`: authorized decisions and clearly labelled recommendations;
- `assumptions`: unverified assumptions;
- `findings`: defects, warnings, blockers, unresolved questions;
- `next_skill_or_stage`: next handoff, if known.

### 7.2 Handoff and transition detail

Use the templates and record fields in [Authority, Project State, and Handoffs](references/authority-state-and-handoffs.md). These are logical contracts, not requirements for a specific runtime or file format.

## 8. Quality standards

The orchestrator passes its own review when it identifies canonical state correctly, loads only relevant skills/references, checks prerequisites and scoped approvals, preserves user decisions, validates specialist outputs, represents tool execution honestly, respects resources/rights/dependencies, invalidates only affected outputs, and bases completion on evidence.

A missing non-blocking detail may be a warning if a reversible step remains possible. Missing required approval, stale/missing upstream artifacts, unverified commercial rights, unavailable non-substitutable tools, unresolved blockers, ambiguous conflicting instructions, paused/cancelled state without resume, or corrupt/missing candidate delivery are blockers.

Load [Quality, Rights, and Delivery Gates](references/quality-and-delivery-gates.md) for severity definitions, detailed pass/warning/blocking conditions, objective vs subjective review, and final QC.

## 9. Failure handling and recovery

Preserve valid work and isolate failure scope. Never blindly repeat expensive or non-idempotent operations. Retry a transient idempotent operation at most once by default. Keep partial renders out of approved use; quarantine uncertain-rights assets; treat ambiguous QC detections as review findings; stop after bounded repair failure.

Load [Recovery, Revision, and Invalidation](references/recovery-and-invalidation.md) for the full failure matrix, retry policy, dependency invalidation, rollback, pause/stop/cancel/resume, and resource-aware recovery.

## 10. Examples

### Example A — Localized Kokoro pronunciation fix

1. Read the canonical approved screenplay version and relevant dialogue/TTS artifacts.
2. Route to `kokoro-tts-production`; do not reopen story development.
3. Keep screenplay/subtitle wording unchanged unless a writing revision was requested.
4. Validate the corrected take. If duration changes, route only affected subtitle, timing, mix, and shot dependencies.

### Example B — Suspicious text in a generated hallway shot

1. Route to `visual-continuity-and-artifact-inspection` with frame/timecode and region evidence.
2. Distinguish intentional signage/clues from accidental gibberish or unstable text.
3. Preserve legitimate story text; repair, mask, replace, or request review for accidental text.
4. Recheck only affected outputs and do not claim clean status without evidence.

## 11. References

Load references selectively, not all at once:

- [Stage Routing and Production Gates](references/stage-routing-and-gates.md) — lifecycle, stage exit conditions, specialist routing, profile and creative guardrails.
- [Authority, Project State, and Handoffs](references/authority-state-and-handoffs.md) — input envelope, canonical state, status vocabulary, authority, scoped approvals, handoff/result/transition contracts.
- [Recovery, Revision, and Invalidation](references/recovery-and-invalidation.md) — failure matrix, retry, invalidation, rollback, pause/resume/cancel, resource policy.
- [Quality, Rights, and Delivery Gates](references/quality-and-delivery-gates.md) — defect severity, rights, dialogue text integrity, QC and delivery completion.
- [Production Architecture](../../../docs/architecture/production-architecture.md) — system boundaries, lifecycle, resource policy, quality and recovery.
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md) — canonical records, IDs, approvals, assets, render dependencies, QC.
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md) — stage gates, handoffs, specialist results, pause/recovery.
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md) — specialist ownership and routing.
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md) — required skill structure and contracts.
- [Evaluation Project and Test Matrix](../../../docs/standards/evaluation-project-and-test-matrix.md) — fixtures, integration and regression cases.

The architecture documents remain canonical. These skill references make task-specific detail discoverable without requiring every detail in the always-loaded entry point.

## 12. Evaluation

The skill is eligible for approval only after the acceptance suite, skill-specification rubric, and relevant integration tests pass with evidence.

Minimum regression set:
- missing approval blocks transition and silence is not approval;
- unverified rights block commercial delivery;
- optional generation has a non-generation fallback;
- exactly 180 seconds requires explicit profile selection;
- intentional text is preserved while suspicious text is reviewed;
- revisions invalidate only affected outputs;
- failed render recovery preserves valid cached shots;
- pause/cancel semantics remain distinct;
- tool execution is never claimed without evidence;
- only relevant skills and references are loaded for the task.

Test definitions are not test results. Do not describe unexecuted cases as passed.

## 13. Definition of done

Keep status at `review` until:
- metadata, boundaries, and all required sections satisfy the skill standard;
- stage/state vocabulary and authority match architecture contracts;
- the compact entry point and on-demand references preserve all required behavior;
- semantic coverage audit finds no dropped critical rule or example;
- handoff and output envelopes remain usable by a host agent;
- acceptance and integration tests pass with evidence;
- no unresolved critical contradiction remains.
