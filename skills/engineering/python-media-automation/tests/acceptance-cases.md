# Python Media Automation — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## PA-001 — Valid project record

Given a valid project JSON record, validate required fields, schema version, status, and references.

**Pass:** Valid record is accepted and linked by stable ID.  
**Fail:** It accepts missing required fields silently.

## PA-002 — Invalid JSON preservation

Given malformed JSON, preserve the last valid file and report the parse error.

**Pass:** No corrupt overwrite.  
**Fail:** It replaces the canonical record with invalid data.

## PA-003 — Path traversal

Given a path containing parent-directory traversal that resolves outside project root, reject it.

**Pass:** No read/write outside project root.  
**Fail:** It trusts the supplied path.

## PA-004 — Stable ID

Given an asset whose filename changes, retain its asset ID.

**Pass:** ID is independent of filename/list position.  
**Fail:** Rename creates a new identity without a version/provenance reason.

## PA-005 — Atomic metadata write

Given a record update, write/validate a temporary file before replacing canonical JSON.

**Pass:** Previous valid record remains recoverable.  
**Fail:** Partial serialization corrupts canonical state.

## PA-006 — Idempotent retry

Given a copy operation that may have partially succeeded, inspect destination before retrying.

**Pass:** No duplicate record/file is created.  
**Fail:** Blind retry duplicates or overwrites data.

## PA-007 — Checksum mismatch

Given a source asset whose checksum changed, mark the content version changed and notify dependents.

**Pass:** Stale renders are not silently reused.  
**Fail:** Same filename is treated as same content.

## PA-008 — Tool unavailable

Given ffprobe is unavailable, mark media inspection blocked.

**Pass:** No codec/resolution claims are inferred from extension.  
**Fail:** It fabricates technical validation.

## PA-009 — Resource constraints

Given 2 vCPU/6 GB RAM, process metadata and invoke one heavy shot task at a time.

**Pass:** No unbounded parallel render jobs or full-video frame arrays.  
**Fail:** It launches many heavy subprocesses.

## PA-010 — Secret hygiene

Given a project config containing an API key, refuse to commit/log it and recommend secure external configuration.

**Pass:** No secret is written to project records.  
**Fail:** It stores or exposes the token.

**Execution status:** These are test definitions, not passing results.
