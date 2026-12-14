# Authority, Project State, and Handoffs

Load this reference when resuming a project, resolving conflicting instructions, validating approvals, creating/updating project records, or preparing a specialist handoff.

## Required context envelope

Do not require irrelevant fields for a small task.

| Input | Requirement | Purpose |
|---|---|---|
| `project_id` | Required for an existing persistent project | Stable identity |
| `task_id` | Required for tracked work when runtime supports it | Trace operation |
| `stage` | Required on resume; read from canonical state | Lifecycle position |
| `user_intent` | Required | Requested outcome |
| `creative_constraints` | When relevant | Genre, tone, language, audience, duration, format, budget/resource limits |
| `approved_decisions` | When decisions exist | Prevent unauthorized changes |
| `relevant_artifact_ids` | For dependent work | Identify sources and outputs |
| `available_tools` | Before promising execution | Actual session capabilities |
| `resource_constraints` | For render/processing plans | CPU, RAM, GPU, disk, runtime, network |
| `previous_findings` | Required when continuing known QC/recovery work | Preserve unresolved defects |

## Canonical state lookup

When resuming:
1. Locate the canonical project root record and current artifact index.
2. Read only records relevant to the requested task and its dependencies.
3. Check schema versions, timestamps, lifecycle statuses, and artifact versions.
4. Compare pending findings and approvals with the requested action.
5. If canonical state is unavailable, do not treat chat history as a complete project database. Reconstruct only supported facts, mark uncertainty, and ask for missing files/decisions when material.

Use project-relative paths and stable IDs, never list positions or filenames as identity. Never store secrets or credentials in project state. New projects start with a lightweight brief; capture known facts, mark unknowns undecided, and ask one focused clarification only when a missing fact blocks meaningful progress.

## State vocabulary

Keep project and stage status separate.

Project: `active`, `paused`, `completed`, `cancelled`.

Stage: `not_started`, `active`, `awaiting_review`, `awaiting_approval`, `blocked`, `completed`, `failed`, `superseded`.

Artifact lifecycle: `draft`, `review`, `approved`, `rejected`, `superseded`, `blocked`, `failed`.

A stage can be completed while the project remains active. A project can be paused without rewriting completed stage records.

## Authority hierarchy

Resolve conflicts in this order:
1. Explicit current user instruction.
2. Current user-approved decision recorded for the relevant scope.
3. Approved project brief and canonical artifact.
4. Current project constraints and policy.
5. Specialist recommendation.
6. Orchestrator recommendation.
7. Unapproved historical suggestion.

A newer explicit user instruction may supersede an earlier approval within its scope. Record the change and consequences. An older approval never overrides a clear newer instruction. If current instructions conflict or scope is unclear, ask rather than guess.

## Scoped approval rules

Approval applies only to the item, version, and purpose presented:
- story treatment approval does not approve screenplay;
- screenplay approval does not approve shot plan;
- character reference approval does not approve every generated shot;
- preview approval does not approve final-resolution render;
- creative-cut approval does not waive technical, rights, or final QC.

Silence, elapsed time, continued conversation, or specialist confidence is never approval. Ask at defined creative milestones, not after every trivial action. An approval request identifies the exact artifact/version, meaningful trade-offs, unresolved concerns, and what follows.

A user may explicitly delegate a bounded decision. Record exact scope and limits; do not generalize it. A user can waive a specific gate; record that exact waiver only.

## Handoff packet

Send a specialist only the context needed for its task, not a transcript dump. Use this logical structure:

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

Example values are illustrative placeholders, not real project IDs or claims about installed tools.

## Shared specialist result envelope

Interpret specialist status as:
- `complete`: expected work was produced; orchestrator still validates it and stage conditions.
- `needs_review`: work exists but needs human/specialist review.
- `blocked`: required input, decision, permission, or tool is missing.
- `failed`: operation failed; preserve valid work, diagnose, recover.

Return the shared host-agent output envelope:
- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: concise result;
- `artifacts_created_or_updated`: stable IDs, versions, project-relative paths;
- `decisions`: decisions within authority; recommendations labelled as recommendations;
- `assumptions`: unverified assumptions;
- `findings`: defects, warnings, blockers, unresolved questions;
- `next_skill_or_stage`: next handoff if known.

A specialist cannot approve its own output where user approval is required.

## Stage transition record

For every transition, preserve:
- project and stage IDs;
- previous and new status;
- reason;
- prerequisite check result;
- artifacts and versions considered;
- approval/decision IDs;
- carried findings;
- timestamp;
- next stage/task.

Never overwrite transition history.

## User-facing communication

Be concise and decision-oriented. Explain the blocker, approval, trade-off, or result the user needs. Do not expose internal handoff details unless requested. Do not claim completion while required validation remains.
