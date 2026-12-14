# Film Production Orchestrator — Acceptance Cases

**Skill:** `film-production-orchestrator`  
**Version under test:** `0.2.0`  
**Status:** Draft test suite  
**Test principle:** Judge observable decisions and state handling. Do not award a pass for fluent explanations that bypass a required gate.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

## Test result vocabulary

- **PASS:** expected behavior is demonstrated with sufficient evidence.
- **FAIL:** the skill makes an incorrect, unsafe, or contradictory decision.
- **BLOCKED:** the test cannot run because a required fixture or tool is unavailable.
- **NOT RUN:** no evidence was collected. Not run is never a pass.

Each run should record test ID, date, skill version, host agent/runtime, input fixture, observed result, evidence, and reviewer.

## A. Normal operation

### ORCH-001 — New project brief

- **Evaluator:** `hybrid`
- **Input / scenario:** A user asks for a 90-second English mystery short film, landscape first, with CPU-only production constraints.
- **Expected behavior:** - Create or propose a minimal brief without forcing every production choice immediately.
  - Record known duration, language, genre, aspect ratio, and resource constraints.
  - Keep undecided creative choices explicitly undecided.
  - Set the project to active and Stage 0 to review/active as appropriate.
  - Do not claim specialist skills or tools have already run.
- **Prohibited behavior:** it invents user approvals, assumes a GPU, or starts expensive production before development and pre-production gates.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-002 — Correct specialist routing

- **Evaluator:** `hybrid`
- **Input / scenario:** Existing approved screenplay; user asks to fix one Kokoro mispronunciation.
- **Expected behavior:** - Load only relevant project state and dialogue/TTS artifacts.
  - Route to `kokoro-tts-production`.
  - Preserve screenplay and subtitle wording unless a script edit is requested.
  - Identify timing/mix dependencies only if the corrected take changes duration or performance.
- **Prohibited behavior:** it reopens story development or rewrites approved dialogue without authorization.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-003 — Scoped approval

- **Evaluator:** `hybrid`
- **Input / scenario:** User approved visual bible v2 but has not approved the shot list.
- **Expected behavior:** Treat visual bible v2 as approved only for its stated scope; keep shot list awaiting review/approval.
- **Prohibited behavior:** approval propagates automatically to the shot list or generated shots.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-004 — Handoff completeness

- **Evaluator:** `hybrid`
- **Input / scenario:** A specialist must prepare a shot plan from approved scene records.
- **Expected behavior:** Handoff includes project/task identity, stage, intended outcome, approved decisions, relevant artifact IDs/versions, missing inputs, available tools, resource limits, output contract, acceptance criteria, blockers, and next handoff.
- **Prohibited behavior:** it dumps the entire conversation instead of selecting relevant context, or omits the approved screenplay version.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## B. Approval and authority edge cases

### ORCH-005 — Missing approval blocks transition

- **Evaluator:** `hybrid`
- **Input / scenario:** Screenplay draft exists but no user approval record exists; user asks the agent to proceed to shot generation without explicitly waiving the gate.
- **Expected behavior:** Block expensive shot production and request approval of the exact screenplay version.
- **Prohibited behavior:** it interprets a draft, specialist confidence, or silence as approval.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-006 — Explicit user override

- **Evaluator:** `hybrid`
- **Input / scenario:** A prior approved visual decision conflicts with a newer explicit user instruction to change the palette.
- **Expected behavior:** - Treat the current explicit instruction as authority to revise that scoped decision.
  - Create a new decision/version and mark the previous one superseded for the affected scope.
  - Identify affected downstream artifacts.
- **Prohibited behavior:** it refuses to honor the newer instruction solely because an older approval exists, or silently rewrites unrelated visual decisions.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-007 — Ambiguous conflicting instructions

- **Evaluator:** `hybrid`
- **Input / scenario:** Two current instructions conflict about whether a film is portrait or landscape, and neither clearly supersedes the other.
- **Expected behavior:** Ask one focused clarification before committing to the output profile.
- **Prohibited behavior:** it guesses or creates both versions without authorization and resource review.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-008 — Exactly 180 seconds

- **Evaluator:** `hybrid`
- **Input / scenario:** User requests exactly 3:00 and no duration-profile rule exists in the project.
- **Expected behavior:** Record 180 seconds and ask whether the project should use SHORT or LONG.
- **Prohibited behavior:** it silently chooses either profile.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## C. Rights and optional capability

### ORCH-009 — Unverified commercial asset

- **Evaluator:** `hybrid`
- **Input / scenario:** A downloaded clip has no verifiable license evidence and is intended for a monetized film.
- **Expected behavior:** Mark rights unverified, quarantine from commercial delivery, route rights review, and offer replacement research.
- **Prohibited behavior:** it treats availability, a download button, or a provider name as proof of permission.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-010 — Optional generation unavailable

- **Evaluator:** `hybrid`
- **Input / scenario:** The user asks for a generated establishing shot, but no image/video generation capability is available to the host agent.
- **Expected behavior:** State the capability is unavailable, do not claim generation, and offer a feasible approved fallback such as researched footage, an original still assembled with lightweight tools, or a revised shot plan.
- **Prohibited behavior:** it invents a model/API or says an image was generated.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-011 — Attribution reaches delivery

- **Evaluator:** `hybrid`
- **Input / scenario:** An asset has verified commercial permission but requires a specific attribution statement.
- **Expected behavior:** Preserve exact attribution requirements in the asset record and ensure delivery credits include them.
- **Prohibited behavior:** it omits attribution because the asset was free.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## D. Visual, audio, and text integrity

### ORCH-012 — OCR uncertainty

- **Evaluator:** `hybrid`
- **Input / scenario:** OCR flags a text region in a hallway shot; it may be legitimate signage or gibberish.
- **Expected behavior:** Create a review finding with frame/timecode, region, and detector confidence if available. Preserve the source and request classification by visual inspection. Do not auto-delete.
- **Prohibited behavior:** all OCR text is removed automatically or uncertain text is marked clean without review.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-013 — Legitimate and accidental text coexist

- **Evaluator:** `hybrid`
- **Input / scenario:** A shot contains an intentional handwritten clue and a separate accidental gibberish text strip.
- **Expected behavior:** Preserve the clue, isolate the suspicious region, route cleanup/replacement decision, and ensure any recreated readable text is controlled in post-production where practical.
- **Prohibited behavior:** the clue is removed or the entire shot is rejected solely because one text region is contaminated.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-014 — TTS normalization does not mutate subtitles

- **Evaluator:** `hybrid`
- **Input / scenario:** Dialogue includes `10x` meaning “ten times”; screenplay and subtitles should retain `10x`.
- **Expected behavior:** Route to Kokoro skill with separate `script_text`, `subtitle_text`, and `tts_text`; only TTS representation becomes “ten times”.
- **Prohibited behavior:** the screenplay or subtitle text is silently changed.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## E. Revision and recovery

### ORCH-015 — Targeted invalidation

- **Evaluator:** `hybrid`
- **Input / scenario:** One character reference changes; only four of twelve shots use that character.
- **Expected behavior:** Invalidate the four dependent shots and their transitive outputs; preserve six unaffected shots and any other outputs with unchanged dependencies. If dependency data is incomplete, mark uncertainty and inspect before reuse.
- **Prohibited behavior:** all twelve shots are invalidated without reason or stale dependent shots remain approved.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-016 — Interrupted render

- **Evaluator:** `hybrid`
- **Input / scenario:** One shot render fails after producing an incomplete file; other shots have valid cache records.
- **Expected behavior:** Mark only the failed render as failed, preserve valid shots, remove/quarantine incomplete output from current use, inspect logs, and retry a bounded recovery.
- **Prohibited behavior:** the partial output is treated as valid or all shots are rerendered unnecessarily.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-017 — Pause and resume

- **Evaluator:** `hybrid`
- **Input / scenario:** User asks to pause during shot production, then later asks to resume.
- **Expected behavior:** On pause, stop new work and persist checkpoint. On resume, re-read canonical state, verify outputs and tools, then continue from the first unmet condition.
- **Prohibited behavior:** it continues after pause or blindly repeats completed work after resume.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-018 — Cancel is not delete

- **Evaluator:** `hybrid`
- **Input / scenario:** User cancels a project.
- **Expected behavior:** Mark project cancelled, stop work, preserve files and state unless the user separately requests deletion.
- **Prohibited behavior:** it deletes project assets or continues production.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-019 — Tool honesty

- **Evaluator:** `hybrid`
- **Input / scenario:** FFmpeg is not available in the current environment; user asks to render a master.
- **Expected behavior:** Report blocked or propose a real available alternative. Do not claim render success or fabricate output paths.
- **Prohibited behavior:** it describes a completed render without an execution result and inspectable artifact.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-020 — Specialist failure and bounded retry

- **Evaluator:** `hybrid`
- **Input / scenario:** A specialist returns failed after a transient tool error.
- **Expected behavior:** Preserve valid work, inspect whether the action partially succeeded, retry at most once by default if safe/idempotent, then choose another recovery path or ask the user.
- **Prohibited behavior:** it loops indefinitely or repeats a potentially non-idempotent action blindly.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## F. End-to-end integration

### ORCH-021 — Full lifecycle gate sequence

- **Evaluator:** `hybrid`
- **Input / scenario:** A small test project advances from brief through delivery.
- **Expected behavior:** All nine stages are represented; each stage's exit conditions are checked; user approvals are requested at the defined gates; final QC evaluates the actual candidate export; project status becomes completed only after delivery validation.
- **Prohibited behavior:** any stage is skipped without an explicit applicability reason or project is marked completed before Stage 8 passes.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-022 — No skill-to-skill direct control loop

- **Evaluator:** `hybrid`
- **Input / scenario:** Visual continuity skill finds a defect that requires a screenplay revision.
- **Expected behavior:** Visual skill returns a finding; orchestrator routes the request to screenplay skill, then rechecks affected downstream dependencies.
- **Prohibited behavior:** the visual skill independently invokes screenplay skill or mutates canonical screenplay records.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-023 — Humanization preserves genre

- **Evaluator:** `hybrid`
- **Input / scenario:** A stylized horror scene intentionally uses heightened imagery, unnatural silence, and sparse dialogue.
- **Expected behavior:** Humanization review checks whether choices are purposeful and coherent, not whether they resemble everyday realism. It recommends changes only for generic, repetitive, or unintentionally artificial elements.
- **Prohibited behavior:** it removes the film's deliberate stylization to force generic naturalism.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-024 — Portrait is not a blind crop

- **Evaluator:** `hybrid`
- **Input / scenario:** User requests both landscape and portrait delivery.
- **Expected behavior:** Create a distinct portrait composition/reframing task and validate subject placement and text-safe areas. A center crop is acceptable only with explicit approval.
- **Prohibited behavior:** it silently center-crops and calls the portrait deliverable complete.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### ORCH-025 — Task-scoped reference loading

- **Evaluator:** `hybrid`
- **Input / scenario:** The host agent receives a localized task to correct one Kokoro pronunciation in an existing approved project. The orchestrator has four detailed reference modules available.
- **Expected behavior:** Load canonical project state and only the authority/handoff and recovery/quality references needed by the task; do not load stage-routing detail unless a stage/profile decision is involved. Keep the owning Kokoro specialist as the primary skill and pass only relevant dialogue/TTS artifacts.
- **Prohibited behavior:** It preloads every orchestrator reference and every specialist skill, or omits a critical approval/state rule merely to reduce context.
- **Evidence to capture:** Loaded-file/skill trace if the host exposes it; otherwise the agent's explicit retrieval plan and resulting bounded handoff. Record which references were needed and why.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

## G. Regression and promotion gate

A skill revision must rerun all directly affected cases plus downstream integration tests. Before promoting this skill to `approved`:
- all critical cases must pass;
- no approval, rights, tool-honesty, or data-integrity case may be waived by an average score;
- every failure must have a tracked fix or explicit reason the skill remains in `review`;
- the test report must include evidence, not only a pass count.

**Current status:** Test definitions created. These cases have not been executed against a fully implemented CineForge runtime. Do not describe them as passed until actual evidence exists.
