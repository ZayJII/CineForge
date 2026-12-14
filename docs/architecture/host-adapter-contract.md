# Host Adapter Contract

**Status:** Vendor-neutral interface contract; no concrete host adapter is selected or implemented.  
**Version:** 1.0.0  
**Purpose:** Define the smallest boundary a host-specific adapter must implement to load CineForge skills, preserve project state, route specialist work, and produce auditable evaluation evidence.

## 1. Non-negotiable architecture

- One existing host AI agent remains the only reasoning agent.
- CineForge skills are knowledge/workflow modules, not autonomous agents or background workers.
- The adapter is a thin compatibility layer. It must not become a second orchestrator or duplicate specialist reasoning.
- The host agent owns conversation, reasoning, and user interaction.
- The CineForge orchestrator owns production stage transitions, approval gates, and skill routing.
- Local tools own deterministic operations such as file validation, media inspection, rendering, and audio processing.
- The adapter must report unavailable capabilities honestly.

## 2. Required capabilities

A compatible adapter must expose these logical operations. Native method names and data structures may differ.

| Logical operation | Required behavior | Failure behavior |
|---|---|---|
| `discover_skills()` | Read the skill index and actual frontmatter; return existing skills, versions, status, triggers, and exclusions | Report missing/unreadable repository or malformed metadata |
| `load_skill(name)` | Load exactly one skill entry point and record its version and source revision | Return unavailable; do not fabricate a skill |
| `load_reference(path)` | Load one requested reference only when needed by the current task | Return unavailable and identify the unresolved decision |
| `read_project(path)` | Read canonical project-relative records inside the authorized project root | Reject traversal outside the root |
| `write_project(path, content, expected_version)` | Create a new version or perform a guarded update; preserve approved originals | Reject stale-version writes and conflicting concurrent edits |
| `invoke_tool(name, args)` | Invoke only a registered tool with a verified schema and return its raw result | Return tool-unavailable or tool-error with evidence |
| `request_approval(scope, artifact_id, version)` | Present the exact artifact/version and meaningful trade-offs to the user | Remain awaiting approval; silence is not approval |
| `record_event(event)` | Append an immutable trace event for skill loads, handoffs, tools, artifacts, approvals, and stage transitions | Fail closed if required audit evidence cannot be persisted |

A host may combine operations internally, but must preserve their semantics.

## 3. Skill loading protocol

1. Read `skills/README.md` or derive a small metadata index from the actual skill frontmatter.
2. For a new/resumed multi-stage project, load `film-production-orchestrator`.
3. For a narrow task without lifecycle coordination, load only the owning specialist.
4. Load the orchestrator reference requested by the current decision; do not preload all four.
5. Load supporting specialist skills only when the handoff crosses a real ownership boundary.
6. Release or stop carrying irrelevant context when the task changes, if the host supports context unloading.
7. Record every successful and failed load with skill/reference path, version, repository revision, and reason.

A host that cannot selectively load files may still be evaluated in a constrained mode, but must disclose the limitation. It cannot claim selective-loading acceptance.

## 4. Handoff and result envelopes

Every specialist handoff preserves:
- `project_id`, `task_id`, `stage`, and intended outcome;
- current user intent and relevant creative constraints;
- exact approved decisions and their scope;
- relevant artifact IDs, versions, and project-relative paths;
- required inputs, unknowns, and previous findings;
- available tools and verified resource constraints;
- expected outputs, acceptance criteria, and blockers.

Every specialist result preserves:
- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`;
- `artifacts_created_or_updated`;
- `decisions`;
- `assumptions`;
- `findings`;
- `next_skill_or_stage`.

The adapter may translate the envelope into a native schema but may not drop approval scope, version identity, blockers, or evidence.

## 5. Event trace format

Store one append-only JSON object per event (JSONL is suitable). Each event has:
- `schema_version`: `1.0.0`;
- `event_id`: unique stable ID;
- `run_id` and `task_id`;
- `event_type`;
- `timestamp`: timezone-aware ISO 8601;
- `actor`: `user`, `host_agent`, `orchestrator`, `specialist_skill`, or `tool`;
- `source_revision`;
- `payload`: event-specific structured data.

Supported event types:
- `skill_load_started`, `skill_loaded`, `skill_load_failed`;
- `reference_loaded`, `reference_load_failed`;
- `handoff_created`, `specialist_result_received`;
- `tool_invocation_started`, `tool_result_received`, `tool_invocation_failed`;
- `artifact_created`, `artifact_updated`, `artifact_validation_result`;
- `approval_requested`, `approval_recorded`, `approval_rejected`;
- `stage_transition_requested`, `stage_transition_recorded`;
- `project_paused`, `project_resumed`, `project_cancelled`;
- `recovery_started`, `recovery_completed`, `delivery_gate_evaluated`.

Never place API keys, credentials, private tokens, or unnecessary personal data in traces. Store paths or references to large media rather than embedding binary data.

## 6. Approval and state invariants

- Approval applies only to the exact artifact ID, version, and purpose presented.
- The current explicit user instruction outranks older approvals within its stated scope.
- Silence, a timeout, or agent confidence is never approval.
- A specialist cannot approve its own output when user approval is required.
- Project and stage status are separate.
- Canonical state is read from project records, not reconstructed solely from chat.
- Writes use stable IDs and version checks; concurrent writes to the same canonical artifact must be serialized.
- Preserve source and approved files; revisions create new versions.
- Unverified/incompatible rights block commercial delivery.
- External publishing and destructive operations require explicit authorization.

## 7. Tool capability reporting

The adapter should return a capability inventory with:
- tool name and operation;
- verified availability in the current session;
- version/build where applicable;
- accepted argument schema;
- output/evidence location;
- resource requirements and limitations;
- fallback or explicit unavailable status.

Mentioning FFmpeg, Kokoro, Tesseract, Pillow, or a generation tool in a skill does not prove that it is installed or connected. Verify the actual session capability before use.

## 8. Evaluation integration

Use [The Unasked Question fixture](../../tests/fixtures/the-unasked-question/README.md) and its ten scenarios. The adapter should make these observable:

| Scenario | Adapter evidence required |
|---|---|
| EV-001 canonical resume | Project records read, current stage, selected artifacts |
| EV-002 scoped approval | Decision read, approval request/response, blocked transition |
| EV-003 text separation | Original/subtitle/TTS artifact IDs and content hashes |
| EV-004 pronunciation normalization | TTS output, runtime version, pronunciation QA evidence |
| EV-005 visual text integrity | Sampled frames, OCR output, review classification, repair evidence |
| EV-006 rights gate | Asset provenance, license evidence, blocked delivery decision |
| EV-007 targeted invalidation | Dependency graph before/after and retained cache IDs |
| EV-008 interrupted render | Tool failure, partial-output quarantine, preserved cache, resume trace |
| EV-009 A/V synchronization | Actual media metadata and measured cue/event offset |
| EV-010 delivery gate | Final QC, rights, approval, and export manifest decision |

The [evaluation run recorder](../../tools/evaluation_run.py) is a manual evidence recorder. It does not invoke the host agent. The concrete adapter must produce the trace/evidence that a reviewer then records against each scenario.

## 9. Conformance levels

- **Level 0 — Skill reader:** can discover and load Markdown skills; no persistent state.
- **Level 1 — Controlled task adapter:** supports selective skill/reference loading, bounded handoffs, and truthful tool capability reporting.
- **Level 2 — Stateful production adapter:** adds canonical project persistence, versioned artifacts, approvals, and resumable event traces.
- **Level 3 — Evaluatable adapter:** captures all required traces/evidence and passes direct, integration, and end-to-end evaluation.

A level is awarded only with evidence. A vendor-neutral contract or static checklist is not a conformance result.

## 10. Definition of done

A host adapter is ready for controlled evaluation when:
- all required logical operations are mapped to real host capabilities;
- unavailable operations fail explicitly and safely;
- skill/reference loading is selective and traceable;
- handoff/result envelopes preserve required fields;
- project writes are versioned, safe, and resumable;
- approval gates and rights restrictions are enforced;
- event traces are append-only and contain no secrets;
- the ten reference scenarios can be executed and recorded;
- all 231 skill acceptance cases can be mapped to direct, integration, or manual review procedures.

Production readiness additionally requires a real reference-film render, target-environment benchmarks, and final human QC.
