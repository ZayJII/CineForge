# Host Agent Integration Guide

**Status:** Proposed vendor-neutral integration contract  
**Purpose:** Explain how to load and operate CineForge skills inside one existing host AI agent without creating a separate multi-agent system.  
**Depends on:** [Host Adapter Contract](host-adapter-contract.md), [Production Architecture](production-architecture.md), [Project State and Artifact Contracts](project-state-and-artifact-contracts.md), [Orchestrator Stage Transitions](orchestrator-stage-transitions.md), [Skill Specification Standard](../standards/skill-specification-standard.md), and [Skill Catalog](skill-catalog-and-dependency-map.md).

## 1. Integration objective

See the [Host Adapter Contract](host-adapter-contract.md) for the normative logical API, event trace schema, conformance levels, and evaluation evidence requirements.


CineForge is a portable skill library. The host agent remains the only reasoning agent. It reads a small skill index, loads the orchestrator when lifecycle coordination is needed, and loads only the relevant specialist skill for the current task.

The integration must not require:
- a team of autonomous agents;
- an external generative model API;
- a GPU or 3D rendering framework;
- a specific agent vendor or plugin framework;
- a database server for small projects.

The host agent may use whatever tool registry and memory/project storage it already supports, provided it preserves the contracts in this repository.

## 2. Minimum host-agent capabilities

A compatible host agent should be able to:

1. Read Markdown files from the CineForge repository or a local checkout.
2. Select and load a skill file based on the current task.
3. retain the relevant project state between sessions, either through project files or an equivalent persistent store;
4. invoke available local tools or connected integrations and inspect their results;
5. ask the user for approval at defined gates;
6. create or update project artifacts with stable IDs and versions;
7. report honestly when a tool or capability is unavailable.

If one capability is missing, mark the corresponding workflow blocked or use a documented fallback. Do not invent a capability.

## 3. Skill discovery and loading

### 3.1 Discovery

Use [skills/README.md](../../skills/README.md) as the human-readable index. Use the skill catalog for ownership and dependencies.

A host adapter may build a lightweight index from each `SKILL.md` frontmatter:
- `name`;
- `version`;
- `status`;
- `category`;
- `summary`;
- `triggers`;
- `excludes`.

Do not treat a planned skill name as an implemented skill unless its file exists. Do not load every skill into every task.

### 3.2 Loading policy

- For a new or resumed multi-stage production, load `film-production-orchestrator` first.
- For a narrow specialist task with no lifecycle/state change, load only the relevant specialist.
- Load supporting references only when the current task requires them.
- Load examples/tests when creating, revising, or evaluating a skill; they are not required context for every production task.
- Unload or stop carrying irrelevant specialist context when the task changes.

The index and metadata are for discovery; the full `SKILL.md` contains the operative instructions.

### 3.3 Status policy

- `draft`: incomplete; use only for development/testing.
- `review`: specification exists but is not yet approved by runtime evidence.
- `approved`: eligible for normal use under its documented version.
- `deprecated`: do not load for new work except migration/reference.

All current CineForge skills are marked `review`. A host agent should treat them as draft-quality guidance until the relevant runtime tests pass. It may use them in a controlled evaluation, but must not imply they are production-validated.

## 4. Task selection and orchestration

The host agent should follow this decision path:

1. Classify the user's request: new project, resume, specialist task, revision, pause/cancel, or delivery.
2. Read the canonical project state if one exists.
3. If stage transitions, approvals, or cross-skill dependencies matter, load the orchestrator.
4. Match the task to one owning specialist using the skill index/catalog.
5. Check the specialist's required inputs and approval boundaries.
6. Load only that specialist and any necessary reference material.
7. Execute the bounded task and inspect its output.
8. Return the shared output envelope to the orchestrator.
9. Persist state and route the next handoff.

The orchestrator owns stage transitions. A specialist must not independently call another specialist or create an autonomous branch. If a specialist finds an upstream defect, it returns a finding; the orchestrator routes the repair.

## 5. Shared handoff envelope

The host agent may represent the handoff as structured data, a message, or a native task object. Preserve these fields:

- `project_id`;
- `task_id`;
- `stage`;
- `user_intent`;
- `creative_constraints`;
- `approved_decisions`;
- `relevant_artifact_ids`;
- `available_tools`;
- `resource_constraints`;
- `previous_findings`.

Every specialist result must preserve:
- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`;
- `artifacts_created_or_updated`;
- `decisions`;
- `assumptions`;
- `findings`;
- `next_skill_or_stage`.

A host platform may map these to its own schema, but it must not discard the meaning or approval boundaries.

## 6. Project state and persistence

The canonical project directory and records are defined in [Project State and Artifact Contracts](project-state-and-artifact-contracts.md).

Minimum persistence requirements:
- stable project and artifact IDs;
- schema versions;
- project/stage statuses;
- approved decision history and scope;
- artifact versions and project-relative paths;
- asset provenance and rights status;
- render records and dependency/cache identity;
- QC findings and repair status;
- delivery manifest and exceptions.

Chat history is not the canonical project database. When resuming, read the project record and relevant artifacts. If state is missing or contradictory, ask for the missing source or decision rather than guessing.

Start with JSON records and local files. Use SQLite only when real project volume or transactional requirements justify it.

## 7. Tool capability adapter

The host agent should expose a truthful capability inventory. Example logical capabilities:

| Capability | Preferred implementation | Required behavior | Fallback |
|---|---|---|---|
| Project/file operations | Local filesystem or project connector | Read/write within project root, preserve sources | Provide a plan or request access |
| Metadata automation | Python | Validate JSON, IDs, manifests, checksums | Manual structured records |
| Media inspection | ffprobe | Inspect actual streams and output properties | Mark technical validation blocked |
| Media processing | FFmpeg | Render shots, filters, mix, mux, encode | Provide command plan; do not claim render |
| Image preparation | Pillow | Lightweight crop/resize/masks/thumbnails | Use source as-is or request alternative |
| Speech synthesis | Kokoro runtime | Synthesize and inspect real audio | Prepare TTS text/lexicon; mark audio generation blocked |
| OCR inspection | Optional local OCR such as Tesseract | Flag candidate text regions on sampled frames | Manual visual review |
| Stock media research | Available search/browser tool | Find source page and candidate metadata | Ask user for source or plan a search |
| Media download | Available download/file tool | Download only after source/use review | Record source URL; mark acquisition blocked |
| Image/video generation | Optional host-agent capability | Generate only if tool is exposed and returns an inspectable result | Stock media or revised shot plan |
| External publishing | Explicitly connected upload tool | Act only after user authorization | Provide local package and manual steps |

A tool is available only when the current host agent/session actually exposes it. A skill document is not itself a tool.

### 7.1 Tool invocation rules

- Verify the tool name, schema, and capability before invocation.
- Record relevant tool/runtime versions.
- Inspect the returned result and produced file.
- Preserve original inputs.
- Use bounded retries and inspect partial success before retry.
- Never fabricate a file path, download, render, test result, or published URL.
- Keep external publishing, deletion, and other irreversible actions behind explicit user authorization.

## 8. Resource profile and execution strategy

Default target environment:
- CPU-only;
- approximately 2 vCPU;
- approximately 6 GB RAM;
- no assumed GPU;
- local or mounted project storage.

Recommended defaults:
- Python for orchestration, not per-frame rendering;
- FFmpeg for media processing;
- Pillow for light image operations;
- sequential shot rendering;
- proxy outputs for iteration;
- cache reuse only when dependencies are verified;
- bounded frame sampling for OCR/visual inspection;
- no foundational Three.js, WebGL, Blender, Remotion, or browser-renderer dependency.

Benchmark actual Kokoro, OCR, FFmpeg, and disk behavior on the target VM. Do not promise a render-time limit before measurement.

## 9. Approval and safety behavior

The host agent must:
- preserve user-approved creative decisions;
- treat approval as scoped to an exact artifact/version/purpose;
- never infer approval from silence;
- stop at required approval gates;
- block commercial delivery for unverified/incompatible rights;
- preserve intentional text while reviewing suspicious generated text;
- avoid overwriting source/approved artifacts;
- avoid storing secrets in project records or committed files;
- require explicit authorization before external upload/publication.

## 10. Integration acceptance checklist

A host-agent adapter is ready for controlled evaluation when it can demonstrate:

1. Read the skill index and discover the 20 current skill files.
2. Load the orchestrator without loading every specialist.
3. Select one specialist based on a task and explain the ownership match.
4. Pass a bounded handoff envelope.
5. Preserve the shared result envelope.
6. Read/write project state with stable IDs and versions.
7. Resume from project files without relying on prior chat history.
8. Enforce approval gates and scoped decisions.
9. Report unavailable tools honestly and use a fallback.
10. Prevent unverified assets from commercial delivery.
11. preserve separate script/subtitle/TTS text;
12. route OCR uncertainty for review rather than automatic deletion;
13. invalidate only affected outputs after a revision;
14. stop safely and resume after an interrupted render;
15. inspect the actual candidate export before delivery;
16. require explicit authorization before external publication.

These are integration test definitions. They are not passed until executed against the chosen host agent. Use the host-neutral [reference film fixture](../../tests/fixtures/the-unasked-question/README.md) and [evaluation run recorder](../../tools/evaluation_run.py) to capture scenario outcomes and evidence. The recorder is manual/evidence-oriented; it does not invoke the host agent. A platform adapter must capture actual skill-load and tool traces.

## 11. Deployment checklist

Before using CineForge on a real production:
- choose the host agent/runtime;
- mount or clone the repository in a trusted workspace;
- load `skills/README.md` as the discovery index;
- implement the shared handoff/result mapping;
- establish the project root and JSON persistence;
- register only tools that are actually available;
- run the integration acceptance checklist;
- execute the evaluation project and skill tests;
- benchmark the target VM;
- promote only validated skill versions to `approved`.

## 12. Definition of done

An integration is ready for production use only when skill loading, state persistence, tool invocation, approvals, handoffs, recovery, and final QC are demonstrated with repeatable evidence. Merely copying the repository into an agent's prompt/context is not sufficient.
