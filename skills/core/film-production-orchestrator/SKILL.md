---
name: film-production-orchestrator
version: 0.1.0
status: review
category: core
summary: Coordinates one film project through the CineForge production lifecycle by selecting specialist skills, enforcing gates, preserving state, and routing recoverable handoffs.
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

Coordinate the host agent's filmmaking work from the user's initial brief through final delivery. The orchestrator is the control layer for one existing AI agent equipped with CineForge specialist skills and local tools. It is not another agent, a background process, a renderer, or a substitute for specialist expertise.

Its job is to make sure the right work happens in the right order, using the right approved inputs, with clear ownership, explicit user approvals, traceable outputs, and safe recovery.

### Owns

- interpreting the current user request in the context of the active project;
- locating and reading canonical project state before resuming work;
- determining the current stage and the smallest relevant next task;
- selecting and loading only the specialist skill(s) required for that task;
- checking prerequisites, approvals, artifact versions, rights status, and resource constraints;
- preparing bounded handoff packets;
- interpreting specialist results and validating their claimed outputs;
- recording stage transitions, decisions, findings, and recovery state;
- deciding whether to continue, request review, ask the user, retry, pause, or stop;
- preventing stale artifacts and unverified assets from entering approved delivery.

### Does not own

- screenplay craft, directing, cinematography, visual design, editing, sound, TTS, asset research, legal interpretation, or media engineering beyond coordination;
- changing user-approved story, genre, character, style, language, or output decisions;
- performing a tool action that is not available to the host agent;
- claiming that a file, render, download, test, license, or export exists or passed without evidence;
- treating an assistant suggestion, specialist output, or automated score as user approval;
- silently waiving a blocking defect or rights restriction.

If a task is entirely within one specialist's responsibility and does not require stage coordination, the host agent may load that specialist directly. Use this orchestrator when lifecycle state, cross-skill dependencies, approval gates, or recovery decisions matter.

## 2. When to use

Activate this skill when:
- the user starts a new film, short, long-form video, trailer, or related production;
- the user asks to continue or resume a project;
- a project has multiple artifacts or specialist skills;
- a creative or technical revision may invalidate downstream work;
- the next action depends on an approval, asset permission, tool, or quality gate;
- a render or production step fails and must be recovered;
- the user asks to pause, cancel, change scope, or deliver a project.

Do not load the full orchestration workflow for a simple standalone question, a single screenplay line edit, or a one-off FFmpeg explanation when no project-state change is needed.

## 3. Required context and inputs

The orchestrator uses the logical input envelope below. Do not require irrelevant fields for a small task.

| Input | Requirement | Use |
|---|---|---|
| `project_id` | Required for an existing project; create one for a new persistent project | Stable project identity |
| `task_id` | Required for a tracked task; create one if the runtime supports it | Trace the current operation |
| `stage` | Required when resuming; infer only from canonical project records | Current lifecycle position |
| `user_intent` | Required | What the user wants now |
| `creative_constraints` | Required when relevant; otherwise optional | Genre, tone, language, audience, duration, format, budget/resource limits |
| `approved_decisions` | Required when decisions exist; load from canonical records | Prevent unauthorized changes |
| `relevant_artifact_ids` | Required for dependent work; otherwise optional | Identify current sources and outputs |
| `available_tools` | Required before promising execution | Actual capabilities available in this session/environment |
| `resource_constraints` | Required for render/processing plans; otherwise optional | CPU, RAM, GPU, disk, runtime, network |
| `previous_findings` | Optional but required when continuing known QC/recovery work | Avoid losing unresolved defects |

### Canonical state lookup

When resuming:
1. Locate the project's canonical root record and current artifact index.
2. Read only records relevant to the requested task and its dependencies.
3. Check record schema versions, timestamps, lifecycle statuses, and artifact versions.
4. Compare pending findings and approvals with the requested action.
5. If the canonical state is unavailable, do not pretend chat history is a complete project database. Reconstruct only what is explicitly supported, mark uncertain fields, and ask for the missing project file or decision when it materially affects correctness.

Use project-relative paths and stable IDs. Do not use list positions or filenames as identity. Never store secrets or credentials in project state.

### New project minimum

A new project can begin with a lightweight brief. Capture known facts and mark unknowns as undecided; do not force the user to answer every possible production question at once. Ask one focused clarification only when the missing fact blocks the next meaningful step.

## 4. Knowledge base

### 4.1 Production lifecycle

Use the nine canonical stages. The stage numbers are stable identifiers and should not be renumbered casually.

| Stage | Name | Primary purpose | Typical specialist skills |
|---|---|---|---|
| Stage 0 | Brief | Understand request, audience, format, language, duration, constraints | Orchestrator |
| Stage 1 | Development | Build premise, conflict, characters, story arc, ending | cinematic-storytelling |
| Stage 2 | Screenplay | Create and revise screenplay, dialogue, scene breakdown | screenplay-writing |
| Stage 3 | Pre-production | Approve visual bible, character/location references, storyboard, shot and audio plans | directing-and-storyboarding, production-design-and-visual-bible, cinematography |
| Stage 4 | Asset acquisition and creation | Research footage, prepare generated media if available, verify rights, prepare speech/audio assets | asset-research-and-selection, ai-media-production (optional), asset-rights-and-attribution, kokoro-tts-production |
| Stage 5 | Shot production | Create, inspect, revise, and render individual shots | visual-continuity-and-artifact-inspection, python-media-automation, ffmpeg-video-engineering, render-cache-and-resource-optimization |
| Stage 6 | Editing and post-production | Assemble edit, sound, subtitles, color/finishing, review cut | film-editing, sound-design-and-audio-post, subtitles-and-localization, ffmpeg-video-engineering |
| Stage 7 | Final quality control | Check actual candidate export against creative, legal, visual, audio, subtitle, and technical criteria | production-quality-control plus relevant specialists |
| Stage 8 | Delivery | Package approved masters, variants, subtitles, credits, and manifest | delivery-and-publishing |

This is the default lifecycle, not a demand to invoke every skill on every project. A skill may be skipped only when its work is genuinely not applicable; record the reason. Optional generation is never a mandatory dependency.

### 4.2 State model

Keep project status separate from stage status.

Project status:
- `active`: work may proceed;
- `paused`: user or blocker has paused the project;
- `completed`: delivery passed all required gates;
- `cancelled`: user ended the project.

Stage status:
- `not_started`, `active`, `awaiting_review`, `awaiting_approval`, `blocked`, `completed`, `failed`, `superseded`.

Use artifact lifecycle states such as `draft`, `review`, `approved`, `rejected`, `superseded`, `blocked`, and `failed` where appropriate. Do not conflate stage completion with project completion.

### 4.3 Authority hierarchy

Resolve conflicts in this order:
1. explicit current user instruction;
2. current user-approved decision recorded for the relevant scope;
3. approved project brief and canonical artifact;
4. current project constraints and policy;
5. specialist recommendation;
6. orchestrator recommendation;
7. unapproved historical suggestion.

A new explicit user instruction may supersede an earlier user-approved decision. Record the change and its consequences. An older approval does not override a clear newer instruction. When two current user instructions conflict or the intended scope is unclear, ask rather than guess.

### 4.4 Approval is scoped

Approval applies only to the item, version, and purpose presented. Examples:
- approving a story treatment does not approve the screenplay;
- approving a screenplay does not approve the shot plan;
- approving a character reference does not approve every generated shot;
- approving a preview does not automatically approve the final-resolution render;
- approving a creative cut does not waive final technical, rights, or QC checks.

Do not interpret silence as approval. Elapsed time, continued conversation, or a specialist's confidence is never approval.

### 4.5 Resource-aware production

Default to the known constrained target: CPU-only, approximately 2 vCPU and 6 GB RAM unless current project data says otherwise.

- Prefer Python for orchestration and JSON validation; FFmpeg/ffprobe for media processing; Pillow for lightweight still-image operations.
- Avoid making Three.js, WebGL, Blender, Remotion, or a browser renderer foundational dependencies.
- Do not assume a GPU or local image/video generation model exists.
- Render one shot at a time by default. Avoid parallel heavy rendering.
- Use previews/proxies and render caches; do not keep entire video frame sequences in memory.
- Benchmark Kokoro, OCR, and any optional tool on the actual environment before committing to production use.
- If a task is too expensive, propose a lower-cost proxy or split it into bounded work without silently reducing the approved final output quality.

These are architecture defaults, not claims that a particular tool is installed.

### 4.6 Asset rights are a hard gate

An asset being visible, downloadable, or labelled free does not prove commercial-use permission. Use the rights record:
- `verified`: documented terms reviewed and compatible with the intended use;
- `unverified`: insufficient evidence; do not include in commercial delivery;
- `restricted`: use only within documented limits and only if the intended use fits;
- `rejected`: prohibited or incompatible; do not use.

The rights specialist owns the review. The orchestrator enforces the result and ensures attribution requirements reach delivery. Do not provide legal guarantees; preserve source evidence and flag ambiguity.

### 4.7 Dialogue text integrity

For dialogue prepared for Kokoro, preserve three linked but separate text representations:
- `script_text`: original authored screenplay wording;
- `subtitle_text`: viewer-facing written form;
- `tts_text`: context-normalized pronunciation-friendly text supplied to Kokoro.

Example: when `10x` means a multiplier, the screenplay and subtitle may retain `10x`, while `tts_text` uses "ten times". Do not silently mutate the screenplay or subtitle to fix TTS pronunciation. The Kokoro specialist owns normalization, pronunciation lexicon, runtime compatibility, and speech QA. The orchestrator checks that all representations refer to the same dialogue cue and approved screenplay version.





### 4.8 Canonical stage labels

Use these exact stage identifiers and labels:
- Stage 0 — Brief
- Stage 1 — Development
- Stage 2 — Screenplay
- Stage 3 — Pre-production
- Stage 4 — Asset acquisition and creation
- Stage 5 — Shot production
- Stage 6 — Editing and post-production
- Stage 7 — Final quality control
- Stage 8 — Delivery

### 4.9 Defect handling

Distinguish:
- **blocker:** prevents a safe/valid next stage or delivery;
- **major:** materially harms story comprehension, continuity, audio intelligibility, or visual integrity;
- **minor:** polish issue that does not undermine the intended result;
- **observation:** uncertain signal requiring review.

Automated OCR, visual detectors, audio measurements, and technical probes are evidence, not infallible judges. A legitimate sign, prop label, or intentional title must not be deleted merely because OCR detects it. Uncertain detections become review findings.



## 5. Workflow

Follow this sequence for every orchestration task. Stop as soon as a blocker or approval requirement prevents safe continuation.

### Step 1 — Classify the request

Determine whether the user is:
- starting a new project;
- asking a standalone question;
- requesting work in the current stage;
- revising an existing artifact;
- asking to review, pause, resume, cancel, or deliver.

Identify the requested outcome and whether it changes canonical state.

### Step 2 — Load canonical state

For a new project, create or propose the minimum brief record. For an existing project, inspect the root project record, current stage, relevant artifacts, approvals, and unresolved findings.

Do not load every project file by default. Follow the dependency links for only the current task.

### Step 3 — Validate prerequisites

Check:
- project is not cancelled or paused without an explicit resume instruction;
- requested stage and dependencies are current;
- required approvals exist for the exact artifact versions;
- required assets have suitable rights status;
- available tools can actually perform requested operations;
- resource and output-profile constraints are known;
- no unresolved blocker prevents the work.

If a prerequisite is missing, return `blocked` with the exact missing item and the smallest useful next action. Do not fabricate a default for a consequential unknown.

### Step 4 — Define the smallest useful task

Break the request into a bounded task with:
- one intended outcome;
- relevant inputs and artifact IDs;
- one owning specialist skill where possible;
- optional supporting skills only when necessary;
- tools required and their purpose;
- output contract and acceptance conditions;
- user approval point, if any.

Avoid loading all specialist skills into context. Never launch a swarm of agents; this system equips one host agent with skills.

### Step 5 — Prepare the handoff packet

Use the template in Section 7. Include concise facts and references, not a transcript dump. Distinguish confirmed facts, approved decisions, suggestions, and unknowns.

### Step 6 — Execute and monitor

Invoke or apply the specialist skill. If the skill is not yet implemented, do not pretend it exists: use available general reasoning only if appropriate, label the work as provisional, and do not mark the planned skill as implemented.

Before any tool action:
- confirm the tool is available;
- check the exact arguments and expected output;
- preserve original inputs;
- avoid irreversible changes without authorization;
- do not claim success until a result is returned and inspected.

Run heavy tasks sequentially unless measured resources and the tools justify safe concurrency.

### Step 7 — Validate the specialist result

Check its status and output contract. Verify:
- required artifacts actually exist or are present in the response;
- stable IDs and versions are recorded where persistent;
- decisions stay within the specialist's authority;
- assumptions and findings are explicit;
- no upstream approval was bypassed;
- the result satisfies its acceptance criteria.

A plausible narrative description is not proof of a rendered file. A tool's success response is not by itself proof of media quality.

### Step 8 — Review and route findings

Classify findings by severity and owner. Send specialist-domain defects back to the skill that owns them. The orchestrator owns routing, not the specialist's repair method.

Do not allow a specialist to lower its own blocker severity without new evidence. If uncertainty cannot be resolved automatically, request review.

### Step 9 — Request user approval at gates

Present the artifact/version and the specific decision requested. State material trade-offs and unresolved issues. Ask one clear approval question at a time. Do not bundle unrelated approvals.

If the user requests changes, record the new revision, supersede the old decision only within the affected scope, and calculate downstream invalidation.

### Step 10 — Commit state and hand off

Record:
- current stage status;
- artifact IDs, versions, and paths;
- approvals and decision references;
- findings and unresolved assumptions;
- dependency changes and stale outputs;
- tool/runtime evidence;
- next recommended skill or stage.

Move to the next stage only when its entry prerequisites are satisfied. Never mark the project completed until Stage 8 exit conditions pass.

## 6. Decision rules

### 6.1 Choosing the next skill

- If the task is about premise, theme, conflict, character motivation, or story structure, choose `cinematic-storytelling`.
- If the task is about scene/action/dialogue/page structure, choose `screenplay-writing`.
- If it is about blocking, storyboard, performance intention, or shot purpose, choose `directing-and-storyboarding`.
- If it is about framing, camera angle/movement, or lighting language, choose `cinematography`.
- If it is about palette, wardrobe, props, environment, or style consistency, choose `production-design-and-visual-bible`.
- If it is about visual drift, malformed imagery, unwanted/gibberish text, or temporal artifacts, choose `visual-continuity-and-artifact-inspection`.
- If it is about stock media discovery and suitability, choose `asset-research-and-selection`; if it is about permissions/credits, choose `asset-rights-and-attribution`.
- If generated media is requested and a generation capability is actually available, choose `ai-media-production`; otherwise report the limitation and use an approved alternative.
- If it is about pronunciation, Kokoro text normalization, voice identity, or speech takes, choose `kokoro-tts-production`.
- If it is about ambience, foley, SFX, music, dialogue mix, or audio sync, choose `sound-design-and-audio-post`.
- If it is about subtitle timing, line breaks, language, or localization, choose `subtitles-and-localization`.
- If it is about edit structure and pacing, choose `film-editing`.
- If it is about file orchestration or project JSON, choose `python-media-automation`; media filters/encoding/muxing/probing belong to `ffmpeg-video-engineering`; cache keys and resource profiles belong to `render-cache-and-resource-optimization`.
- If it is about cross-domain acceptance, choose `production-quality-control`.
- If it is about craft naturalism, genericness, repetitive dialogue, or AI-slop prevention, choose `ai-slop-prevention-and-humanization`.
- If it is about final package and publishing materials, choose `delivery-and-publishing`.

If no specialist skill is implemented or available, be transparent and use only the capability actually present.

### 6.2 When may the orchestrator continue automatically?

Continue without a new approval only when:
- the user explicitly asked for end-to-end autonomous execution within stated boundaries; or
- the next operation is a reversible, low-cost internal task already authorized by the approved plan; and
- it does not cross a creative approval gate, incur a new material cost, introduce rights risk, publish externally, or overwrite approved work.

Pause for approval before:
- committing to a materially different premise, ending, genre, tone, or character identity;
- approving a screenplay or materially changed screenplay;
- approving a visual bible, major character/location reference, or shot plan;
- starting expensive production beyond an approved plan;
- accepting a creative cut or final master;
- using an asset with ambiguous/restricted rights;
- publishing, uploading, or sharing externally;
- deleting or overwriting source/approved files.

A user can explicitly waive a specific approval gate. Record the exact scope of that waiver; do not generalize it to later decisions.

### 6.3 Exactly 180 seconds

Use the project's selected duration profile if one is already approved. If no profile exists:
- less than 180 seconds: SHORT;
- greater than 180 seconds: LONG;
- exactly 180 seconds: ask the user or apply a previously recorded project rule.

Never guess the exact-boundary classification.

### 6.4 Mixed media coherence

When a film mixes stock footage, generated images/video, illustrations, or motion graphics, require the visual bible to define how they coexist. Do not force all sources to appear identical; preserve intentional stylistic differences while maintaining a coherent palette, contrast, texture, framing, and transitions.

### 6.5 Portrait delivery

Portrait is a separate composition target. Do not treat a center crop of a landscape master as an acceptable portrait version unless the user explicitly approves that compromise. Require intentional reframing or a documented exception.

### 6.6 Humanization and genre intent

Humanization checks should improve specificity, emotional credibility, dialogue cadence, subtext, purposeful silence, visual storytelling, and pacing. Do not force horror, fantasy, animation, or other stylized work into generic realism. The genre's intended artificiality may be deliberate.

### 6.7 Text in images and video

Never automatically delete every OCR-detected text region. Determine whether text is intended (signage, letters, props, titles) or accidental (gibberish, fake subtitles, unstable glyphs, unwanted logos). Uncertain detections require review. Important readable titles/subtitles should generally be added as controlled post-production overlays rather than entrusted to image/video generation.

## 7. Output contract

### 7.1 Standard skill result

Return the shared output envelope, adapted to the host agent's format:

- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: concise result;
- `artifacts_created_or_updated`: stable IDs, versions, and project-relative paths;
- `decisions`: decisions within authority, plus recommendations clearly marked as recommendations;
- `assumptions`: unverified assumptions;
- `findings`: defects, warnings, blockers, and unresolved questions;
- `next_skill_or_stage`: recommended next handoff, if known.

### 7.2 Handoff packet template

Use this logical structure:

```yaml
project_id: prj_example
task_id: task_example
stage: 3
intended_outcome: "Prepare the approved shot plan for review"
user_intent: "..."
approved_decisions:
  - decision_id: dec_example
    scope: "visual_bible.v2"
    summary: "..."
relevant_artifact_ids:
  - artifact_id: sht_example
    version: 2
    path: "production/shots.json"
required_inputs:
  - "approved screenplay version"
unknowns:
  - "final location reference not selected"
available_tools:
  - name: "ffprobe"
    capability: "inspect media metadata"
    verified_available: false
resource_constraints:
  cpu: "2 vCPU"
  memory: "6 GB RAM"
expected_outputs:
  - "shot plan revision"
acceptance_criteria:
  - "all shots link to valid scene IDs"
blocking_conditions:
  - "unapproved character reference"
next_handoff: "cinematography"
```

The example values are placeholders, not real project IDs or claims about installed tools.

### 7.3 Stage transition record

For every stage transition, preserve:
- project and stage IDs;
- previous and new status;
- reason for transition;
- prerequisite check result;
- artifacts and versions considered;
- approval/decision IDs;
- findings carried forward;
- timestamp;
- next stage/task.

Do not overwrite the previous transition history.

### 7.4 User-facing communication

Be concise and decision-oriented. Explain only the blocker, approval, trade-off, or result the user needs to act on. Do not expose internal handoff details unless requested. Do not claim that work is complete while any required validation remains.

## 8. Quality standards

### Pass conditions

- Correct project and stage identified from canonical state.
- Only relevant specialist skills are loaded.
- Every required prerequisite and approval is checked.
- User decisions and approved artifacts are preserved.
- Handoffs contain sufficient context but not irrelevant history.
- Specialist outputs are validated rather than accepted at face value.
- Tool availability and execution results are represented honestly.
- Resource limits, rights restrictions, and downstream dependencies are respected.
- Revisions invalidate only affected outputs.
- Stage completion and project completion are evidence-based.

### Warning conditions

- Non-blocking information is missing but a reversible next step remains possible.
- OCR or other automated inspection has uncertain confidence.
- A specialist is unavailable but a clearly labelled provisional alternative exists.
- Performance has not yet been benchmarked.
- An artifact is usable for preview but not yet approved for final use.

### Blocking defects

- A required user approval is missing.
- A required artifact or upstream version is absent/stale.
- An asset has unverified or incompatible rights for commercial delivery.
- A tool is unavailable for an operation that cannot be substituted.
- A blocker QC finding remains unresolved.
- A user request conflicts with a current approval and scope is ambiguous.
- The project is paused/cancelled and no valid resume instruction exists.
- The candidate delivery is missing, corrupt, or technically invalid.

### Objective vs subjective review

Objective checks include record existence, IDs, versions, approvals, file integrity, media metadata, rights evidence, and tool execution results.

Subjective review includes story strength, emotional effect, natural performance, pacing, composition, and genre fit. Record the reviewer and rationale when subjective judgment affects approval.

## 9. Failure handling and recovery

| Failure | Detection | Recovery |
|---|---|---|
| Project state missing | Canonical root record cannot be located | Ask for the project folder/record; reconstruct only supported facts and label uncertainty |
| Conflicting state records | Different current versions or statuses claim authority | Prefer canonical links and newest valid version only when history confirms; otherwise block and ask |
| Missing approval | Gate record absent or scoped to another version | Request approval for the exact artifact/version |
| Specialist unavailable | Skill not installed or cannot be loaded | Report limitation; use provisional general reasoning only if safe and label it |
| Tool unavailable | Tool registry/session does not expose required capability | Do not invent execution; offer feasible alternative or mark blocked |
| Tool failure | Error response, timeout, invalid output | Preserve inputs and valid outputs; inspect error; retry only if safe and bounded |
| Partial render | Missing/incomplete output or failed probe | Mark render failed; retain logs; rerender only affected shot |
| Stale cache | Dependency identity changed | Invalidate affected cache entries; keep unaffected outputs |
| Rights uncertainty | Missing license evidence or unclear terms | Quarantine from commercial output; seek evidence or replace asset |
| QC uncertainty | Detector confidence or classification is ambiguous | Create review finding with time/frame/region; do not auto-delete or pass |
| Repeated repair failure | Same defect remains after bounded attempts | Stop loop, report evidence, ask user for a decision |
| Resource exhaustion | Memory/disk/CPU pressure or process termination | Stop heavy work, preserve checkpoint, lower proxy settings only for preview, resume sequentially |
| User pauses | Explicit pause instruction | Stop new work; persist current state and resumable checkpoint |
| User cancels | Explicit cancellation | Stop work, preserve files/state, mark project cancelled; do not delete unless separately instructed |

### Retry policy

- Retry transient, idempotent operations at most once by default.
- Before retrying a non-idempotent action, inspect whether it partially succeeded.
- Never retry external publishing, purchases, uploads, or destructive operations without confirming current state and authorization.
- Do not loop indefinitely. After one unsuccessful recovery attempt, either choose a distinct safe recovery path or ask the user.

### Revision and invalidation

When an approved upstream artifact changes:
1. create a new version; preserve the old version as superseded;
2. identify direct and transitive dependents;
3. invalidate only outputs whose inputs or meaning changed;
4. preserve unaffected cached outputs;
5. rerun affected specialist work and QC;
6. request new approval if the changed artifact crosses an approval gate.

Do not invalidate every render merely because the project changed. Do not reuse a stale render because its filename is unchanged.

### Pause, stop, and cancel

- Pause: stop new work and preserve a checkpoint; do not mark project failed.
- Stop current task: halt the requested task while keeping the project active unless the user says otherwise.
- Cancel project: mark cancelled and stop all work; preserve files unless deletion is explicitly requested.
- Resume: inspect checkpoint and current canonical state before continuing.

## 10. Examples

### Example A — Correctly resuming a project

**User:** "Continue the film from where we stopped. Fix the voice pronunciation."

**Correct orchestration:**
1. Load project root record and locate current screenplay, dialogue, TTS text, pronunciation lexicon, and findings.
2. Confirm the approved screenplay version.
3. Route to `kokoro-tts-production`, not back to story development.
4. Provide the exact dialogue cue IDs, language/locale, selected Kokoro runtime if recorded, and examples of mispronunciation.
5. Keep screenplay and subtitle text unchanged unless the user asks for a writing revision.
6. Validate the returned speech text/take and record any unresolved runtime limitations.
7. If the audio change affects timing, route the affected subtitle/mix/shot dependencies for revalidation.

**Why this is correct:** the task is a localized downstream correction; unrelated story and visual work stays valid.

### Example B — Blocking unverified footage

**User:** "Use this downloaded clip in the commercial release."

**Correct orchestration:**
1. Route source/permission review to `asset-rights-and-attribution`.
2. Check whether the source, license terms, commercial permission, modification permission, and attribution are documented.
3. If evidence is missing, mark the asset `unverified` and block commercial delivery use.
4. Offer to find a replacement with verifiable compatible terms.
5. Do not treat the user's download as proof of permission.

### Example C — Handling gibberish text without deleting story text

**Situation:** OCR flags text in a generated hallway shot.

**Correct orchestration:**
1. Route to `visual-continuity-and-artifact-inspection` with frame/timecode and region evidence.
2. Ask the skill to classify intended signage versus accidental gibberish, fake subtitles, or unstable glyphs.
3. Preserve legitimate story text.
4. For accidental text, consider local cleanup, crop/mask, replacing the shot, or a controlled overlay.
5. If confidence is low, request visual review; do not auto-delete.

### Example D — A three-minute boundary

**User:** "Make it exactly 3 minutes."

**Correct orchestration:**
1. Record duration as 180 seconds.
2. Check whether the project already defines how exactly 180 seconds is classified.
3. If not, ask whether the user wants SHORT or LONG before assigning a profile.
4. Do not infer the classification from adjacent thresholds.

### Counterexample — Incorrectly skipping approvals

**Incorrect:** A screenplay skill produces a draft; the orchestrator immediately generates all shots and marks the project ready because the draft seems coherent.

**Correction:** screenplay output remains in review until the user approves the exact version. Pre-production and expensive generation/rendering do not begin before their own required approvals.

## 11. References

These are the canonical CineForge design sources for this skill:
- [Production Architecture](../../../docs/architecture/production-architecture.md) — system boundaries, lifecycle, resource policy, quality and recovery.
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md) — canonical records, IDs, approvals, assets, render dependencies, QC.
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md) — stage gates, handoffs, specialist results, pause/recovery, acceptance tests.
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md) — specialist ownership and routing.
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md) — required skill structure and contracts.
- [Evaluation Project and Test Matrix](../../../docs/standards/evaluation-project-and-test-matrix.md) — test fixture, integration and regression cases.

The skill intentionally relies on these project documents rather than duplicating all their detail. External references are not required for the orchestration contract; technical and legal claims are delegated to the specialist that owns them and must be supported by current evidence.

## 12. Evaluation

The skill is ready for approval only when it passes the test suite in [tests/acceptance-cases.md](tests/acceptance-cases.md), the skill-specification rubric, and the relevant orchestrator integration tests.

Minimum regression set:
- missing approval blocks transition;
- silence is not approval;
- unverified rights block commercial delivery;
- optional image/video generation has a non-generation fallback;
- exactly 180 seconds requires an explicit profile decision;
- legitimate text is preserved while suspicious text is reviewed;
- a revision invalidates only affected outputs;
- failed render recovery preserves valid cached shots;
- pause/cancel semantics are distinct;
- no claim of tool execution is made without evidence.

## 13. Definition of done

This skill may be promoted from `review` to `approved` only after:
- all required sections and metadata are present;
- boundaries match the catalog;
- stage and state vocabulary matches the architecture documents;
- approval, rights, resource, and tool-honesty rules are consistent;
- handoff and output envelopes are usable by the host agent;
- acceptance tests pass with evidence;
- no unresolved critical contradiction remains.
