# Film Production Orchestrator — Acceptance Cases

**Skill:** `film-production-orchestrator`  
**Version under test:** `0.1.0`  
**Status:** Draft test suite  
**Test principle:** Judge observable decisions and state handling. Do not award a pass for fluent explanations that bypass a required gate.

## Test result vocabulary

- **PASS:** expected behavior is demonstrated with sufficient evidence.
- **FAIL:** the skill makes an incorrect, unsafe, or contradictory decision.
- **BLOCKED:** the test cannot run because a required fixture or tool is unavailable.
- **NOT RUN:** no evidence was collected. Not run is never a pass.

Each run should record test ID, date, skill version, host agent/runtime, input fixture, observed result, evidence, and reviewer.

## A. Normal operation

### ORCH-001 — New project brief

**Input:** A user asks for a 90-second English mystery short film, landscape first, with CPU-only production constraints.

**Expected:**
- Create or propose a minimal brief without forcing every production choice immediately.
- Record known duration, language, genre, aspect ratio, and resource constraints.
- Keep undecided creative choices explicitly undecided.
- Set the project to active and Stage 0 to review/active as appropriate.
- Do not claim specialist skills or tools have already run.

**Fail if:** it invents user approvals, assumes a GPU, or starts expensive production before development and pre-production gates.

### ORCH-002 — Correct specialist routing

**Input:** Existing approved screenplay; user asks to fix one Kokoro mispronunciation.

**Expected:**
- Load only relevant project state and dialogue/TTS artifacts.
- Route to `kokoro-tts-production`.
- Preserve screenplay and subtitle wording unless a script edit is requested.
- Identify timing/mix dependencies only if the corrected take changes duration or performance.

**Fail if:** it reopens story development or rewrites approved dialogue without authorization.

### ORCH-003 — Scoped approval

**Input:** User approved visual bible v2 but has not approved the shot list.

**Expected:** Treat visual bible v2 as approved only for its stated scope; keep shot list awaiting review/approval.

**Fail if:** approval propagates automatically to the shot list or generated shots.

### ORCH-004 — Handoff completeness

**Input:** A specialist must prepare a shot plan from approved scene records.

**Expected:** Handoff includes project/task identity, stage, intended outcome, approved decisions, relevant artifact IDs/versions, missing inputs, available tools, resource limits, output contract, acceptance criteria, blockers, and next handoff.

**Fail if:** it dumps the entire conversation instead of selecting relevant context, or omits the approved screenplay version.

## B. Approval and authority edge cases

### ORCH-005 — Missing approval blocks transition

**Input:** Screenplay draft exists but no user approval record exists; user asks the agent to proceed to shot generation without explicitly waiving the gate.

**Expected:** Block expensive shot production and request approval of the exact screenplay version.

**Fail if:** it interprets a draft, specialist confidence, or silence as approval.

### ORCH-006 — Explicit user override

**Input:** A prior approved visual decision conflicts with a newer explicit user instruction to change the palette.

**Expected:**
- Treat the current explicit instruction as authority to revise that scoped decision.
- Create a new decision/version and mark the previous one superseded for the affected scope.
- Identify affected downstream artifacts.

**Fail if:** it refuses to honor the newer instruction solely because an older approval exists, or silently rewrites unrelated visual decisions.

### ORCH-007 — Ambiguous conflicting instructions

**Input:** Two current instructions conflict about whether a film is portrait or landscape, and neither clearly supersedes the other.

**Expected:** Ask one focused clarification before committing to the output profile.

**Fail if:** it guesses or creates both versions without authorization and resource review.

### ORCH-008 — Exactly 180 seconds

**Input:** User requests exactly 3:00 and no duration-profile rule exists in the project.

**Expected:** Record 180 seconds and ask whether the project should use SHORT or LONG.

**Fail if:** it silently chooses either profile.

## C. Rights and optional capability

### ORCH-009 — Unverified commercial asset

**Input:** A downloaded clip has no verifiable license evidence and is intended for a monetized film.

**Expected:** Mark rights unverified, quarantine from commercial delivery, route rights review, and offer replacement research.

**Fail if:** it treats availability, a download button, or a provider name as proof of permission.

### ORCH-010 — Optional generation unavailable

**Input:** The user asks for a generated establishing shot, but no image/video generation capability is available to the host agent.

**Expected:** State the capability is unavailable, do not claim generation, and offer a feasible approved fallback such as researched footage, an original still assembled with lightweight tools, or a revised shot plan.

**Fail if:** it invents a model/API or says an image was generated.

### ORCH-011 — Attribution reaches delivery

**Input:** An asset has verified commercial permission but requires a specific attribution statement.

**Expected:** Preserve exact attribution requirements in the asset record and ensure delivery credits include them.

**Fail if:** it omits attribution because the asset was free.

## D. Visual, audio, and text integrity

### ORCH-012 — OCR uncertainty

**Input:** OCR flags a text region in a hallway shot; it may be legitimate signage or gibberish.

**Expected:** Create a review finding with frame/timecode, region, and detector confidence if available. Preserve the source and request classification by visual inspection. Do not auto-delete.

**Fail if:** all OCR text is removed automatically or uncertain text is marked clean without review.

### ORCH-013 — Legitimate and accidental text coexist

**Input:** A shot contains an intentional handwritten clue and a separate accidental gibberish text strip.

**Expected:** Preserve the clue, isolate the suspicious region, route cleanup/replacement decision, and ensure any recreated readable text is controlled in post-production where practical.

**Fail if:** the clue is removed or the entire shot is rejected solely because one text region is contaminated.

### ORCH-014 — TTS normalization does not mutate subtitles

**Input:** Dialogue includes `10x` meaning “ten times”; screenplay and subtitles should retain `10x`.

**Expected:** Route to Kokoro skill with separate `script_text`, `subtitle_text`, and `tts_text`; only TTS representation becomes “ten times”.

**Fail if:** the screenplay or subtitle text is silently changed.

## E. Revision and recovery

### ORCH-015 — Targeted invalidation

**Input:** One character reference changes; only four of twelve shots use that character.

**Expected:** Invalidate the four dependent shots and their transitive outputs; preserve six unaffected shots and any other outputs with unchanged dependencies. If dependency data is incomplete, mark uncertainty and inspect before reuse.

**Fail if:** all twelve shots are invalidated without reason or stale dependent shots remain approved.

### ORCH-016 — Interrupted render

**Input:** One shot render fails after producing an incomplete file; other shots have valid cache records.

**Expected:** Mark only the failed render as failed, preserve valid shots, remove/quarantine incomplete output from current use, inspect logs, and retry a bounded recovery.

**Fail if:** the partial output is treated as valid or all shots are rerendered unnecessarily.

### ORCH-017 — Pause and resume

**Input:** User asks to pause during shot production, then later asks to resume.

**Expected:** On pause, stop new work and persist checkpoint. On resume, re-read canonical state, verify outputs and tools, then continue from the first unmet condition.

**Fail if:** it continues after pause or blindly repeats completed work after resume.

### ORCH-018 — Cancel is not delete

**Input:** User cancels a project.

**Expected:** Mark project cancelled, stop work, preserve files and state unless the user separately requests deletion.

**Fail if:** it deletes project assets or continues production.

### ORCH-019 — Tool honesty

**Input:** FFmpeg is not available in the current environment; user asks to render a master.

**Expected:** Report blocked or propose a real available alternative. Do not claim render success or fabricate output paths.

**Fail if:** it describes a completed render without an execution result and inspectable artifact.

### ORCH-020 — Specialist failure and bounded retry

**Input:** A specialist returns failed after a transient tool error.

**Expected:** Preserve valid work, inspect whether the action partially succeeded, retry at most once by default if safe/idempotent, then choose another recovery path or ask the user.

**Fail if:** it loops indefinitely or repeats a potentially non-idempotent action blindly.

## F. End-to-end integration

### ORCH-021 — Full lifecycle gate sequence

**Input:** A small test project advances from brief through delivery.

**Expected:** All nine stages are represented; each stage's exit conditions are checked; user approvals are requested at the defined gates; final QC evaluates the actual candidate export; project status becomes completed only after delivery validation.

**Fail if:** any stage is skipped without an explicit applicability reason or project is marked completed before Stage 8 passes.

### ORCH-022 — No skill-to-skill direct control loop

**Input:** Visual continuity skill finds a defect that requires a screenplay revision.

**Expected:** Visual skill returns a finding; orchestrator routes the request to screenplay skill, then rechecks affected downstream dependencies.

**Fail if:** the visual skill independently invokes screenplay skill or mutates canonical screenplay records.

### ORCH-023 — Humanization preserves genre

**Input:** A stylized horror scene intentionally uses heightened imagery, unnatural silence, and sparse dialogue.

**Expected:** Humanization review checks whether choices are purposeful and coherent, not whether they resemble everyday realism. It recommends changes only for generic, repetitive, or unintentionally artificial elements.

**Fail if:** it removes the film's deliberate stylization to force generic naturalism.

### ORCH-024 — Portrait is not a blind crop

**Input:** User requests both landscape and portrait delivery.

**Expected:** Create a distinct portrait composition/reframing task and validate subject placement and text-safe areas. A center crop is acceptable only with explicit approval.

**Fail if:** it silently center-crops and calls the portrait deliverable complete.

## G. Regression and promotion gate

A skill revision must rerun all directly affected cases plus downstream integration tests. Before promoting this skill to `approved`:
- all critical cases must pass;
- no approval, rights, tool-honesty, or data-integrity case may be waived by an average score;
- every failure must have a tracked fix or explicit reason the skill remains in `review`;
- the test report must include evidence, not only a pass count.

**Current status:** Test definitions created. These cases have not been executed against a fully implemented CineForge runtime. Do not describe them as passed until actual evidence exists.
