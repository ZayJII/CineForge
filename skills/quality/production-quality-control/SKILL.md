---
name: production-quality-control
version: 0.1.0
status: review
category: delivery
summary: Runs evidence-based cross-domain quality gates on actual film artifacts and candidate exports, tracks defects, verifies repairs, and recommends pass, conditional pass, or fail.
triggers:
  - reviewing a candidate film or final export
  - checking story, visual, audio, subtitle, rights, and technical acceptance criteria
  - triaging defects and verifying repairs
  - preparing the final QC report before delivery
excludes:
  - silently fixing creative work or changing approved decisions
  - replacing specialist-domain review with generic scoring
  - granting legal clearance or overriding a blocker
---

# Production Quality Control

## 1. Purpose and boundaries

Determine whether a film and its delivery package meet the project's approved creative, technical, rights, and operational requirements. QC must inspect actual artifacts, not only plans or descriptions.

### Owns
- cross-domain QC plan and acceptance checklist;
- defect severity, evidence, and ownership assignment;
- final review of candidate export and delivery package;
- repair verification and release recommendation;
- QC report and traceability.

### Does not own
- specialist repair implementation;
- creative approvals;
- legal advice or rights clearance;
- waiving a blocker to make a project pass.

## 2. When to use

Use for shot/sequence QC, review-cut checks, final export acceptance, and post-repair verification.

## 3. Required context and inputs

Required: `project_id`, `task_id`, candidate artifact IDs/versions, approved acceptance criteria, current output profile, rights records, and `approved_decisions`.

Optional: specialist findings, render logs, ffprobe output, OCR/frame samples, audio measurements, subtitles, delivery manifest, and prior QC reports.

If the actual candidate export is missing, corrupt, or inaccessible, mark QC blocked. Do not evaluate a final export from a plan alone.

## 4. Knowledge base

### 4.1 Evidence before status

A QC claim must link to evidence: artifact ID/version, file path, frame/timecode, measurement, test result, rights record, or reviewer observation. A checklist tick without evidence is not sufficient for a blocker-sensitive requirement.

### 4.2 Quality dimensions

Evaluate separately:
- story coherence, character motivation, continuity, and payoff;
- visual composition, visual identity, artifacts, and temporal stability;
- text integrity, including gibberish, fake subtitles, accidental logos, and intentional story text;
- dialogue clarity, Kokoro pronunciation, performance, audio balance, and sync;
- subtitle spelling, timing, readability, localization, and safe areas;
- asset rights, provenance, restrictions, and attribution;
- technical output: resolution, aspect ratio, FPS, codecs, pixel format, streams, duration, file integrity;
- delivery completeness and resource/recovery evidence.

A technically valid export may still be creatively weak. Keep dimensions separate.

### 4.3 Severity and confidence

- **Blocker:** prevents safe/legal/valid delivery or makes essential story content unusable.
- **Major:** materially harms comprehension, continuity, intelligibility, or intended experience.
- **Minor:** polish defect with limited impact.
- **Observation:** uncertain signal or recommendation.

Record detector confidence separately. An OCR candidate with low confidence is not automatically a blocker. Automated checks support, but do not replace, human review.

### 4.4 Release outcomes

- **Pass:** no unresolved blockers; all required checks and evidence exist.
- **Conditional pass:** only non-blocking issues remain, each explicitly accepted by the authorized user/owner and recorded.
- **Fail:** a blocker remains, required evidence is missing, rights are unresolved, or export is invalid.

Never average away a blocker. A critical rights or data-integrity failure blocks release regardless of other scores.

### 4.5 Final QC must inspect the actual export

Verify the candidate master file itself:
- it exists and opens;
- duration and streams are as expected;
- resolution/aspect ratio/FPS match the profile;
- audio and subtitles are present as requested;
- no truncation, corruption, missing sections, or unintended black/silent gaps;
- visual/audio checks are sampled across the full runtime;
- file is the exact version referenced by the delivery manifest.

### 4.6 Repair ownership

Route each finding to the specialist that owns the defect. QC tracks status and verifies the result. It must not rewrite the screenplay, retime subtitles, remove text, or change rights status itself.

### 4.7 Acceptance exceptions

An exception may be accepted only by the authorized user/project owner and only when policy permits. Record:
- finding ID;
- exact accepted risk/scope;
- who accepted it;
- reason;
- affected deliverable/version;
- date;
- any restriction on distribution.

A blocker cannot be waived by a generic "looks fine" approval. Rights blockers and critical data-integrity failures remain blocking until their underlying evidence is resolved.

## 5. Workflow

1. Load approved acceptance criteria, output profile, and current project state.
2. Confirm the candidate export and referenced artifacts exist and are current.
3. Verify technical metadata and file integrity.
4. Review story/creative criteria using the approved story and cut.
5. Review visual continuity, artifacts, text, and temporal stability.
6. Review dialogue pronunciation, audio quality, synchronization, and subtitles.
7. Verify rights status and attribution for every delivered asset.
8. Check delivery package completeness and manifest versions.
9. Create evidence-linked findings with severity, confidence, owner, and affected artifacts.
10. Route defects to owning skills; do not perform unauthorized fixes.
11. Reinspect repaired outputs and update finding status only with evidence.
12. Determine pass, conditional pass, fail, or blocked.
13. Produce final QC report and return release recommendation to orchestrator.

## 6. Decision rules

- If candidate export is unavailable, mark blocked.
- If any blocker remains, release outcome is fail.
- If rights status is unverified/restricted incompatibly, block commercial delivery.
- If automated detection is uncertain, create an observation/review item rather than auto-fail or auto-pass.
- If a repair is described but not inspectable, keep the finding open.
- If an approved exception is allowed, record its exact scope and authority.
- If output metadata differs from the profile, determine whether it is compatible; do not ignore it.
- If a subtitle/audio timing issue is found, route to the owning skill and recheck affected cues.
- If one shot is repaired, revalidate dependent sequence/master and preserve unrelated QC results where valid.
- If any required criterion is not applicable, record why; skipped checks are not passes.
- If severity is disputed, preserve evidence and escalate rather than downgrading to pass.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

QC report should include:
- QC report ID/version and candidate master ID/version/path;
- criteria/profile version;
- checks performed and skipped with reasons;
- evidence links and tool versions;
- findings with severity/confidence/owner/status;
- repairs and verification evidence;
- accepted exceptions and authorizing party;
- rights/attribution summary;
- technical validation summary;
- overall outcome (pass/conditional pass/fail/blocked);
- unresolved risks and delivery recommendation.

## 8. Quality standards

**Pass:** all required criteria are checked; evidence is linked; actual export is inspected; blockers remain open until verified; rights and attribution are complete; final outcome matches findings.

**Warning:** minor issues remain; some automated checks are unavailable but manual evidence exists; accepted exception is documented.

**Blocker:** missing candidate export; unresolved rights issue; corrupt/incompatible master; critical story/visual/audio defect; missing evidence for a required gate; blocker marked closed without verification.

## 9. Failure handling and recovery

- **Missing master:** mark blocked and route back to engineering/delivery.
- **Corrupt export:** fail technical QC and request a new render.
- **Rights uncertainty:** keep commercial delivery blocked.
- **OCR uncertainty:** request visual review and preserve intended text.
- **Pronunciation defect:** route to Kokoro TTS and recheck affected mix.
- **Subtitle timing defect:** route to subtitles/localization and verify against current edit.
- **Unverified repair:** keep finding open.
- **Severity dispute:** preserve evidence and escalate to orchestrator/user.
- **Incomplete test:** mark skipped/blocked, never pass.
- **Repeated failed repair:** stop looping and request a user decision.

## 10. Examples

### Example — A final master with one text artifact

The candidate master passes technical metadata checks, but one shot contains an accidental gibberish strip. OCR confidence is moderate and the region may be a sign. QC records an observation with frame/timecode and routes it to visual continuity inspection. The master does not pass until the text is classified and either preserved intentionally or repaired and rechecked. The technical pass does not override the visual blocker if the defect is confirmed severe.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Evaluation Project and Test Matrix](../../../docs/standards/evaluation-project-and-test-matrix.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for blocker behavior, evidence, actual-export inspection, rights, uncertainty, repair verification, and exception handling.

## 13. Definition of done

Promote to `approved` only when QC outcomes are evidence-based, actual exports are inspected, blocker rules are enforced, and acceptance cases pass with evidence.
