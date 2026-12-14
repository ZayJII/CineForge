# CineForge Orchestrator Stage Transitions and Handoff Protocol

**Status:** Proposed orchestration contract — governs how the host agent moves a project through production.
**Purpose:** Prevent skipped approvals, ambiguous handoffs, premature media generation, and accidental loss of approved decisions.
**Depends on:** [Production Architecture](production-architecture.md), [Skill Specification Standard](../standards/skill-specification-standard.md), and [Project State and Artifact Contracts](project-state-and-artifact-contracts.md).

## 1. Orchestrator role

The production orchestrator is a skill used by the existing host AI agent. It is not a separate agent, background worker, or independent decision-maker.

It is responsible for:
- interpreting the user's current request against the canonical project state;
- selecting the next production stage;
- loading only the specialist skill needed for the current task;
- checking whether required inputs and approvals exist;
- preparing a bounded handoff to that skill;
- interpreting its result and updating project state;
- deciding whether to continue, ask the user, retry, or stop;
- preserving approved decisions and recording changes.

The orchestrator must not pretend a stage is complete because a skill produced a plausible response. Completion requires the stage's exit conditions and required artifact checks.

## 2. Project and stage state

Keep project-level status separate from stage-level status.

### Project status

- `active`: production work is ongoing;
- `paused`: user or a blocker has paused work;
- `completed`: delivery package has passed required checks;
- `cancelled`: user has ended the project.

### Stage status

- `not_started`: no work has begun;
- `active`: work is in progress;
- `awaiting_review`: deliverables are ready for review;
- `awaiting_approval`: user approval is required;
- `blocked`: a required input, decision, asset, or tool is unavailable;
- `completed`: exit conditions are met;
- `failed`: an attempted operation failed and needs recovery;
- `superseded`: the stage's outputs were invalidated by an upstream revision.

A stage may be completed while the overall project remains active. A project may be paused without changing completed stage records.

## 3. Standard transition loop

Every stage follows this control loop:

1. **Inspect:** read the project record, current stage, pending approvals, relevant artifacts, and unresolved findings.
2. **Validate prerequisites:** verify that required inputs, decisions, and dependencies exist and are current.
3. **Plan:** identify the smallest relevant specialist skill, expected outputs, tool needs, and risks.
4. **Execute:** perform the skill workflow. Do not launch unrelated specialist skills or heavy tools in parallel by default.
5. **Validate outputs:** check that required artifacts exist, are linked, and meet the stage's exit conditions.
6. **Review:** perform the required quality review and identify blocking or unresolved issues.
7. **Request approval:** ask the user when the stage requires a creative approval gate.
8. **Commit state:** record outputs, decisions, approvals, findings, and next-stage readiness.
9. **Handoff:** move to the next stage only when all required conditions are satisfied.

If a step fails, retain valid outputs and enter recovery. Do not mark the stage completed.

## 4. Stage gates and exit conditions

### Stage 0 — Brief

**Purpose:** Establish what the user wants to make and the constraints that govern it.

Required inputs:
- core idea or request;
- intended film type and genre, if known;
- language and audience, if known;
- target platform or distribution intent, if known;
- duration and aspect-ratio preference, if known;
- resource constraints and available tools.

The orchestrator may propose missing creative choices, but must distinguish user decisions from suggestions. Ask focused clarification questions only when missing information materially affects the next step.

Exit conditions:
- a brief record exists;
- known constraints are recorded;
- unresolved choices are identified;
- the user agrees that development can begin.

### Stage 1 — Development

**Specialist skills:** cinematic storytelling, character development, genre and directing knowledge as needed.

Expected artifacts:
- premise and logline;
- synopsis or treatment appropriate to project complexity;
- theme, central conflict, stakes, and intended audience experience;
- principal character motivations and arcs;
- proposed ending or narrative payoff.

Exit conditions:
- story logic is coherent enough to write;
- genre and tone are clear;
- major character and conflict choices are recorded;
- user approves the story direction.

Do not move into full screenplay production while the core premise or ending is still materially undecided, unless the user explicitly requests exploratory drafting.

### Stage 2 — Screenplay

**Specialist skills:** screenplay writing, dialogue, story structure, and humanization review.

Expected artifacts:
- versioned screenplay;
- scene breakdown;
- character and dialogue references;
- unresolved script questions and revision notes.

Exit conditions:
- required scenes and story beats are present;
- character actions and cause/effect are understandable;
- dialogue has been reviewed for voice, subtext, and unnecessary exposition;
- script version is approved by the user.

A later approved screenplay revision creates a new version and triggers targeted invalidation of affected downstream work.

### Stage 3 — Pre-production

**Specialist skills:** directing, cinematography, storyboarding, production design, visual continuity, audio planning.

Expected artifacts:
- visual bible;
- character and location bibles;
- storyboard or shot list;
- shot-level production requirements;
- audio and subtitle plan;
- asset acquisition/creation plan.

Exit conditions:
- each required scene has a practical shot plan;
- character/location references are approved or clearly marked as pending;
- required assets and audio needs are identified;
- format and profile choices are explicit;
- user approves the production plan before expensive production work begins.

### Stage 4 — Asset acquisition and creation

**Specialist skills:** stock-footage research, asset selection, license compliance, attribution, AI-media production where available, image preparation, voice and sound asset preparation.

Expected artifacts:
- asset manifest with provenance and rights status;
- approved source/generated assets;
- pronunciation lexicon and TTS preparation where dialogue is ready;
- list of missing or rejected assets.

Exit conditions:
- every asset intended for use has a recorded source and rights status;
- assets used in commercial delivery have verified compatible permissions;
- required visual and audio assets are available or have an approved fallback plan;
- critical defects and text artifacts have been inspected.

Do not treat an asset as cleared because it is downloadable. Unverified or incompatible rights block commercial delivery.

### Stage 5 — Shot production

**Specialist skills:** cinematography, visual continuity, media engineering, text-artifact inspection, audio preparation as required.

Expected artifacts:
- shot previews and shot renders;
- shot-level QC findings;
- source/dependency links and render records;
- approved shot outputs.

Exit conditions:
- every required shot has an output or an explicitly approved omission;
- shots satisfy their visual intent and continuity requirements;
- blocking visual/text defects are repaired or the shot is replaced;
- required audio elements are linked;
- previews are reviewed before final-resolution rendering where practical.

Render one shot at a time by default. Reuse valid cached outputs and rerender only affected dependencies.

### Stage 6 — Editing and post-production

**Specialist skills:** film editing, sound design, mixing, color finishing, subtitles, FFmpeg engineering.

Expected artifacts:
- ordered edit/sequence;
- dialogue, ambience, music, and effects mix;
- subtitle files and graphics;
- titles and controlled text overlays;
- review export and final candidate master.

Exit conditions:
- story clarity and pacing have been reviewed;
- audio is intelligible and balanced;
- subtitles are timed and readable;
- sound and visible action are synchronized where applicable;
- user approves the final creative cut before final QC.

### Stage 7 — Final quality control

**Specialist skills:** production quality control, visual/text integrity, audio QC, licensing review, technical validation.

Required checks:
- narrative clarity, continuity, and pacing;
- visual artifacts and temporal consistency;
- unwanted text, gibberish, accidental logos, and subtitle contamination;
- Kokoro pronunciation and dialogue performance;
- audio clipping, loudness/balance, and synchronization;
- subtitle timing, spelling, line breaks, and language;
- asset rights, attribution, and delivery restrictions;
- resolution, aspect ratio, frame rate, codecs, pixel format, and file integrity.

Exit conditions:
- no unresolved blocker findings;
- major issues are repaired or explicitly accepted where policy allows;
- final export passes technical validation;
- required attribution and delivery records are complete;
- final QC report is linked to the candidate master.

The orchestrator must not downgrade a finding's severity merely to pass the gate. Automated detections with uncertain confidence require review rather than automatic rejection or automatic cleanup.

### Stage 8 — Delivery

**Specialist skills:** export validation, packaging, trailer/poster preparation, publishing metadata.

Expected artifacts:
- approved master and requested variants;
- subtitle and language files;
- credits/attribution statement;
- final QC report;
- delivery manifest and optional publishing materials.

Exit conditions:
- requested files exist and open successfully;
- technical properties match the selected output profiles;
- delivery manifest identifies the exact approved versions;
- rights and attribution checks pass;
- user is informed of any known limitation or approved exception.

Only then may project status become completed.

## 5. Handoff packet

A specialist skill receives only the context needed for its task. The orchestrator should prepare a handoff packet containing:

- project ID and task ID;
- current stage and intended outcome;
- user intent for this task;
- relevant approved decisions;
- relevant artifact IDs and versions;
- required inputs and unresolved assumptions;
- available tools and their known limitations;
- CPU/RAM and runtime constraints;
- expected output contract;
- quality criteria and blocking conditions;
- next expected handoff.

The packet is a logical structure. It may be passed as concise context or a structured record, but it must not require copying the entire project history into every skill invocation.

## 6. Specialist result handling

The orchestrator must interpret the specialist result status consistently:

- **complete:** expected work was produced; the orchestrator still validates the output and stage conditions.
- **needs_review:** work exists but requires human or specialist review before proceeding.
- **blocked:** a required input, decision, permission, or tool is missing; ask the user or resolve the dependency.
- **failed:** an operation failed; preserve valid work, diagnose, and recover.

A specialist skill cannot approve its own output when the architecture requires user approval. A specialist may recommend approval and provide evidence.

## 7. Approval interaction rules

Ask for approval at the defined creative milestones, not after every trivial action.

When requesting approval:
- summarize what is being approved;
- link or identify the relevant artifact/version;
- state meaningful trade-offs or unresolved concerns;
- make clear what work will begin after approval.

If the user requests changes, record the new instruction, identify affected artifacts, and revise only the impacted work. Do not interpret silence as approval.

The user may explicitly delegate a bounded decision. Record the scope and limits of that delegation; it does not grant authority over unrelated decisions.

## 8. Revision, rollback, and dependency handling

When an approved upstream artifact changes:

1. Create a new version; retain the prior approved version.
2. Identify direct and downstream dependencies.
3. Mark affected outputs as superseded or stale.
4. Keep unaffected outputs valid.
5. Re-run only the necessary skills and checks.
6. Re-obtain approval if the change affects a previously approved creative milestone.

Examples:
- Changing a line of dialogue may require new TTS, subtitles, timing, and an updated mix, but not a new location plate.
- Changing the character's approved appearance may require new references and affected shots, but not unrelated music.
- Changing output aspect ratio may require a new composition/export pass, not a rewrite of the screenplay.
- Replacing a licensed music track may require a new mix and final master validation, but not shot regeneration.

If rollback is requested, restore a known approved version and re-evaluate dependencies rather than deleting newer work.

## 9. Pause and stop behavior

If the user pauses:
- stop initiating new expensive or irreversible work;
- allow safe in-progress operations to finish or stop them cleanly where supported;
- record current state and unfinished tasks;
- report what is complete and what remains.

If the user cancels:
- stop new work;
- preserve project files and generated outputs unless deletion is explicitly requested and supported;
- mark the project cancelled;
- do not continue production autonomously.

## 10. Concurrency and resource policy

- Sequential specialist execution is the default.
- Do not run multiple heavy renders, OCR passes, or TTS jobs concurrently on the target 2-vCPU/6-GB environment without benchmark evidence.
- Lightweight independent analysis may be grouped only when it does not create conflicting edits or exceed context/resource limits.
- Never allow two skills to write the same canonical artifact at the same time.
- Render, synthesis, and inspection tasks should expose progress and resumable checkpoints where the runtime supports them.

## 11. Recovery behavior

For each failure, identify its scope:
- **Input failure:** missing or invalid input; return to the owning upstream stage.
- **Tool failure:** unavailable tool or failed command; preserve inputs and try a documented fallback.
- **Quality failure:** artifact exists but does not pass; repair the artifact and rerun relevant checks.
- **Rights failure:** quarantine the asset and select a verified alternative or request clarification.
- **State failure:** conflicting or corrupt records; stop dependent work and recover from a valid version.

Do not repeat an expensive failed operation without changing the cause or collecting diagnostic evidence.

## 12. Acceptance tests for the orchestrator

The orchestrator is ready for implementation only when it can pass tests such as:

1. It refuses to begin expensive shot production before the production plan is approved.
2. It does not mark a stage complete when a required artifact is missing.
3. It does not treat a specialist's recommendation as user approval.
4. It blocks commercial delivery when an included asset has unverified or incompatible rights.
5. A dialogue change invalidates only dependent TTS, subtitles, mix, and relevant timing outputs.
6. A character-reference change invalidates only shots and composites that depend on it.
7. A render failure preserves completed shots and resumes from valid checkpoints.
8. A user pause prevents new expensive work and records current state.
9. A user cancellation stops further orchestration.
10. A 180-second project requires an explicit short/long profile selection.
11. OCR uncertainty creates a review finding rather than deleting detected text.
12. The orchestrator loads only relevant specialist skills and does not create a multi-agent team.

**Implementation boundary:** This document specifies orchestration behavior and handoffs. It does not define a specific agent framework, workflow engine, or executable runtime.
