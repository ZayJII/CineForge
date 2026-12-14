---
name: python-media-automation
version: 0.1.0
status: review
category: engineering
summary: Builds lightweight, safe Python automation for CineForge project records, manifests, validation, file organization, and media workflow orchestration.
triggers:
  - creating or validating CineForge JSON project records
  - automating asset manifests, shot manifests, or delivery manifests
  - organizing files and stable artifact references
  - orchestrating lightweight media tasks or generating validation reports
excludes:
  - implementing FFmpeg filter/encoding logic in depth
  - heavy frame-by-frame rendering in Python
  - changing creative decisions or bypassing approval contracts
---

# Python Media Automation

## 1. Purpose and boundaries

Provide small, reliable Python automation around the production pipeline. Python coordinates files, metadata, IDs, validation, and task sequencing; FFmpeg performs media processing. The system should remain maintainable on a CPU-only machine with approximately 2 vCPU and 6 GB RAM.

### Owns
- JSON project/artifact record creation and validation;
- stable ID generation and path conventions;
- asset/render/QC/delivery manifests;
- safe file operations, checksums, and atomic metadata writes;
- lightweight orchestration and report generation;
- validation scripts and reproducible task logs.

### Does not own
- screenplay, visual, or audio creative decisions;
- complex media rendering that belongs to FFmpeg;
- database server infrastructure;
- secrets/credential management or external account login automation.

## 2. When to use

Use for project-state records, metadata validation, file organization, cache manifests, report generation, and sequencing media operations. Do not use Python to decode and render every video frame when FFmpeg can do the operation more efficiently.

## 3. Required context and inputs

Required: `project_id`, `task_id`, canonical project root, schema version, intended operation, and `available_tools`.

Optional: artifact IDs/versions, expected file formats, resource constraints, existing manifests, previous findings, and tool versions.

Never assume a path or overwrite target. Resolve it against the project root and validate it before any write.

## 4. Knowledge base

### 4.1 Storage-first architecture

Start with human-readable JSON records and a project directory. Use SQLite only when real usage demonstrates a need for indexed queries, transactional updates, or efficient reporting. Do not introduce a database server for a small project.

### 4.2 Stable IDs and schema versions

Use stable IDs with readable prefixes (e.g. `prj_`, `scn_`, `sht_`, `ast_`, `rnd_`, `qcf_`). IDs must not depend on filenames, list positions, timestamps alone, or mutable titles. Every canonical record should carry a schema version.

### 4.3 Paths and filesystem safety

- Store canonical paths relative to the project root with forward slashes.
- Resolve paths and reject traversal outside the project root.
- Treat user-supplied filenames as untrusted.
- Do not overwrite approved/source files in place.
- Create new versions or derived outputs.
- Use temporary files and atomic rename for metadata writes where supported.
- Check disk space before large copies or renders when a reliable method exists.

### 4.4 JSON validation

Validate required fields, types, enums, IDs, references, and schema version before accepting a record. Distinguish missing, null, unknown, and not applicable. Avoid silent coercion that changes meaning.

If a record fails validation, preserve the last valid file and report the exact field/path error.

### 4.5 Provenance and checksums

Record source URLs, provider/creator, rights status, tool version, and acquisition/generation details where relevant. Use checksums to detect accidental changes or duplicate assets when practical. A checksum proves file identity, not license permission.

### 4.6 File operations and idempotency

Design operations to be repeatable:
- create-if-absent or update-by-version;
- copy to a deterministic destination only after checking source/destination;
- use temp output and atomic replace for metadata;
- record operation ID and outcome;
- avoid duplicate asset records on retry.

Before retrying a non-idempotent action, inspect whether it partially succeeded.

### 4.7 Lightweight orchestration

Run heavy tasks sequentially by default. Python should invoke external tools with bounded arguments, capture exit status/stdout/stderr, and record tool versions. Do not launch a large number of subprocesses or load whole media files into memory.

### 4.8 Media metadata boundaries

Use ffprobe (through an actual available binary/tool) to inspect media metadata. Python may parse the result and validate expected properties, but should not reimplement codec parsing.

### 4.9 Security and privacy

Never store secrets such as API keys, passwords, cookies, private account data, or tokens in project JSON, logs, command lines, or committed files. Avoid logging sensitive local paths or private user data unnecessarily. Treat downloaded filenames and metadata as untrusted input.

## 5. Workflow

1. Identify project root and canonical record/schema.
2. Validate that requested paths resolve within the project root.
3. Read existing record and its version; preserve the prior valid copy.
4. Validate required fields and referenced artifact IDs.
5. Prepare the smallest metadata/file operation.
6. Use deterministic IDs and project-relative paths.
7. Write to a temporary file and validate serialized JSON before replacement.
8. Perform file copy/move only after source, destination, and authorization checks.
9. Record provenance, checksums, timestamps, tool versions, and operation outcome.
10. Validate output file existence/size and re-read metadata.
11. Report errors without deleting valid source files.
12. Return stable artifact IDs and paths to the orchestrator.

## 6. Decision rules

- If the project is small, use JSON files rather than introducing SQLite.
- If records require frequent transactional cross-file updates, assess SQLite only after documenting the need.
- If a path escapes the project root, reject the operation.
- If a record has an unknown schema version, do not rewrite it with guessed fields.
- If validation fails, preserve the last valid record.
- If a file already exists, compare identity/version before overwrite.
- If a task is CPU/memory intensive, delegate media work to FFmpeg and process one shot at a time.
- If ffprobe is unavailable, mark technical validation blocked rather than inferring codecs from extensions.
- If a checksum changes, treat the asset as a new content version and revalidate dependents.
- If an operation may be destructive or externally visible, require explicit authorization and verify current state before execution.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Automation result should include:
- operation/task ID;
- project root identifier (not an unnecessary absolute path);
- record IDs and schema versions;
- project-relative paths;
- validation results and field errors;
- source/destination/checksum details where relevant;
- tool name/version and exit status;
- files created/updated (verified only);
- failure/retry notes;
- dependency/invalidation notifications.

## 8. Quality standards

**Pass:** records validate; IDs are stable; paths remain inside project root; writes are atomic or safely recoverable; source files are preserved; operations are repeatable; outputs are verified.

**Warning:** optional metadata is unavailable; checksum is skipped for a reason; a schema migration is pending.

**Blocker:** path traversal; secret exposure; invalid record accepted; approved source overwritten; missing tool falsely reported as executed; data integrity cannot be established.

## 9. Failure handling and recovery

- **Invalid JSON:** preserve source, report parse location, and request correction.
- **Schema mismatch:** do not guess migration; create an explicit migration plan.
- **Duplicate ID:** reject and generate a new stable ID only after checking references.
- **Path traversal:** reject path and log a safe error.
- **Partial copy:** verify destination and clean only the incomplete derived copy if safe.
- **Disk full:** stop new writes, preserve sources, and report required space.
- **Subprocess failure:** capture exit code/logs and keep valid prior outputs.
- **Atomic write unavailable:** use a backup-and-replace strategy only if tested; otherwise mark operation blocked.
- **Checksum mismatch:** quarantine the changed file and revalidate dependent records.
- **Retry uncertainty:** inspect partial state before retry.

## 10. Examples

### Example — Safe project record update

A shot record revision is requested. The automation reads the current record and schema version, validates the new shot fields and referenced scene/asset IDs, writes the candidate JSON to a temporary file, parses it again, and only then replaces the canonical record. The previous version is preserved in history. The output reports the shot ID, new version, relative path, and validation result.

It does not overwrite the approved screenplay or change the shot's creative purpose.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for schema validation, path safety, idempotency, source preservation, checksums, subprocess failures, and constrained resource behavior.

## 13. Definition of done

Promote to `approved` only when project records and file operations are recoverable, path-safe, validated, and acceptance-tested on the intended runtime.
