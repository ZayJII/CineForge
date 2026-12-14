# CineForge Skill Depth and Acceptance Audit

**Audit date:** 2026-12-14  
**Branch:** `main`  
**Audit type:** Static skill-library depth, interface, and acceptance-suite review  
**Result:** Core specifications are structurally complete; acceptance definitions need normalization and execution infrastructure before behavioral approval.

## 1. Scope and method

Reviewed the current `main` tree, all 20 `SKILL.md` entry points, all 20 corresponding acceptance-case files, the shared skill specification standard, the skill catalog/index, and existing repository/integration audits.

The review checked:
- required specification sections and shared output-envelope fields;
- metadata consistency and skill-to-directory naming;
- presence and count of identifiable acceptance cases;
- test-case structure and whether expected and failure conditions are explicit;
- high-risk skill boundaries and key user requirements;
- consistency between the static maturity claims and the evidence actually available.

This was a repository/document review. It did not execute an AI host agent, run Python unit tests, install Kokoro/FFmpeg/OCR, or render media. No behavioral pass is claimed.

## 2. Inventory

| Area | Result |
|---|---:|
| Skill entry points reviewed | 20 |
| Acceptance suites reviewed | 20 |
| Required specification sections | 12/12 in all 20 |
| Required metadata fields | 7/7 in all 20 |
| Shared output-envelope fields | 7/7 in all 20 |
| Acceptance-case definitions | 230 |
| Skills currently marked `review` | 20 |

### Acceptance-case distribution

| Skill | Cases |
|---|---:|
| AI media production | 10 |
| Asset research and selection | 10 |
| Asset rights and attribution | 12 |
| Kokoro TTS production | 12 |
| Sound design and audio post | 10 |
| Subtitles and localization | 10 |
| Film production orchestrator | 24 |
| FFmpeg video engineering | 10 |
| Python media automation | 10 |
| Render cache and resource optimization | 10 |
| AI-slop prevention and humanization | 12 |
| Delivery and publishing | 12 |
| Production quality control | 12 |
| Cinematic storytelling | 12 |
| Directing and storyboarding | 10 |
| Screenplay writing | 12 |
| Cinematography | 10 |
| Film editing | 10 |
| Production design and visual bible | 10 |
| Visual continuity and artifact inspection | 12 |
| **Total** | **230** |

## 3. Findings

### F-01 — Required specification structure is consistently present

**Severity:** Low  
All 20 entry points contain the required purpose/boundaries, activation conditions, inputs, knowledge, workflow, decision rules, output contract, quality standards, recovery, examples, references, and evaluation sections. The seven shared output-envelope fields are present in every skill.

**Disposition:** Keep the current standard. Structural completeness is a useful baseline, but it is not proof that the content is behaviorally correct.

### F-02 — Acceptance suites are useful but not normalized to one case schema

**Severity:** Medium  
The 230 cases describe meaningful normal, edge, failure, approval, rights, continuity, text-integrity, and tool-unavailable situations. However, the files use more than one presentation convention (for example, `Input / Expected / Fail if`, `Scenario / Pass / Fail`, and the orchestrator's explicit `PASS / FAIL / BLOCKED / NOT RUN` vocabulary).

This is readable to a human but makes a future automated evaluator harder to build consistently. Some tests are qualitative and require a reviewer; those should remain human-evaluated rather than being forced into brittle keyword assertions.

**Required improvement:**
- Define one canonical case template with stable ID, skill/version, setup/fixture, input, expected observable behavior, prohibited behavior, evidence to capture, evaluator type (`automated`, `human`, or `hybrid`), and result vocabulary.
- Preserve all existing intent and IDs while migrating cases in batches.
- Make `NOT RUN` and `BLOCKED` distinct from `PASS`.
- Add explicit evidence requirements for subjective craft tests.

### F-03 — No acceptance execution harness exists yet

**Severity:** High  
The repository contains test definitions, but no host-agent evaluation runner that loads a skill, supplies a fixture, captures the response/tool trace, and records a result against a case. The report template helps document manual runs but does not execute them.

**Required improvement:**
- First build a host-neutral test-run record format and a small case-index/validation utility.
- Add an adapter boundary for the selected host agent; do not invent a vendor-specific runner before the host is selected.
- Support manual review for story, performance, image, and audio judgments.
- Record model/runtime/version, skill versions, fixture IDs, evidence, reviewer, and regression links.

### F-04 — The orchestrator entry point is disproportionately large

**Severity:** Medium  
The orchestrator entry point is approximately 35.5k characters, substantially larger than the other skills (roughly 9k–25k characters in the reviewed set). It contains important authority, approval, recovery, routing, and lifecycle rules, but loading the full file for every orchestration task may consume unnecessary context.

**Required improvement:**
- Keep the entry point focused on activation, authority hierarchy, state lookup, stage gates, routing, and recovery decisions.
- Move detailed stage-transition tables, extensive handoff examples, and long checklists into linked references where they are not needed on every invocation.
- Preserve the canonical behavior and test coverage during any split; do not shorten by deleting safeguards.

### F-05 — Runtime-sensitive technical claims correctly defer to installed-version checks, but external evidence is not yet collected

**Severity:** Medium  
Kokoro, FFmpeg, and OCR-related skills generally warn that capabilities vary by installed runtime/build and require local verification. Their references rely mainly on CineForge's internal architecture documents and explicitly require authoritative runtime documentation or local probing before feature-specific claims.

**Required improvement:**
- Before implementation, add a dated compatibility note for the exact Kokoro package/runtime and wrapper selected.
- Record the FFmpeg/ffprobe version and available encoders/filters on the target environment.
- Benchmark the chosen OCR engine and language data on representative frames.
- Keep version-specific facts out of generic skill instructions unless supported by current evidence.

### F-06 — High-priority user requirements are represented in the relevant skills and tests

**Severity:** Informational  
The reviewed specifications explicitly cover:
- separate screenplay, subtitle, and TTS text representations;
- context-aware normalization for multipliers, numbers, currency, units, abbreviations, names, and ambiguous pronunciations;
- stable voice identity and listening-based TTS QA;
- intended versus accidental visual text, long gibberish strips, fake subtitles, watermarks, OCR uncertainty, and temporal text mutation;
- preservation of deliberate genre stylization during humanization and visual inspection;
- rights provenance, attribution, scoped approval, targeted invalidation, and tool-unavailable fallbacks;
- CPU/RAM-aware sequential rendering and evidence-based final QC.

These are present as specifications and test scenarios, not as verified runtime capabilities.

### F-07 — Static validation and behavioral evaluation must remain separate

**Severity:** High  
The current static validator checks repository shape, metadata, required headings, output-field mentions, and test-file presence. It does not establish domain correctness, test quality, host-agent compliance, media quality, or license validity. The GitHub Actions runner issue documented in the readiness audit also means CI execution is not verified.

**Required improvement:**
- Keep all skills at `review`.
- Do not promote a skill based on static validator output or case count.
- Restore a working CI runner and record actual Python test output.
- Promote skills individually only after direct and relevant integration cases have evidence-backed results.

## 4. Cross-skill ownership review

The current architecture has a sound ownership pattern that should be preserved:
- the orchestrator owns lifecycle transitions, approvals, and routing;
- story development owns premise and dramatic causality; screenplay owns filmable scenes and dialogue;
- directing/storyboarding owns staging and performance beats; cinematography owns visual coverage and camera language;
- production design owns the visual bible; visual continuity owns inspection and defect evidence;
- Kokoro owns pronunciation normalization and speech takes; subtitles own viewer-facing text and localization; sound design owns audio post;
- asset research discovers media; rights review determines whether intended use is supported;
- Python automation owns project/file orchestration; FFmpeg owns media operations; cache optimization owns reuse/resource scheduling;
- QC owns cross-domain release findings; delivery packages approved outputs and does not authorize publication by itself.

This is a design-level ownership review. Actual handoff behavior still requires host-agent tests.

## 5. Remediation status and next work

The first two recommendations have been implemented in the repository:
1. All 230 existing cases were migrated to the six-field [Acceptance Case Standard](../standards/acceptance-case-standard.md), preserving IDs and scenario intent.
2. A generated [case index](../../tests/acceptance-case-index.json), standard-library validator, unit-test definitions, and GitHub Actions steps were added.

The Python validators and unit tests have not yet been executed in this environment. The workflow must run on an assigned runner before their automated results can be reported.

The orchestrator context split is now implemented and statically audited:
1. The always-loaded entry point was reduced from 35,530 to 17,538 characters (50.6% source-size reduction).
2. Four task-scoped references now hold stage routing/gates, authority/state/handoffs, recovery/invalidation, and quality/rights/delivery detail.
3. The core entry point retains the critical invariants and explicitly instructs the host to load only relevant references.
4. Acceptance coverage increased from 24 to 25 cases with ORCH-025 for selective reference loading.

Remaining work, in order:
1. Create host-neutral evaluation fixtures and repeatable run records for the reference short film and cross-skill handoffs.
2. Select the host agent and implement its adapter only after its loading/tool contract is known.
3. Execute direct and integration evaluations, then benchmark actual context use, Kokoro, FFmpeg, OCR, CPU, RAM, disk, and render time on the target environment.

## 6. Audit decision

**Specification structure:** consistent across the 20-skill library.  
**Acceptance-case design:** standardized and indexed across 230 definitions; runtime execution is pending.  
**Runtime readiness:** not established.  
**Skill approval:** none; all 20 remain `review`.

The next implementation task should be reducing the orchestrator's always-loaded context without weakening its safeguards, then creating the host-neutral evaluation fixtures and run-record workflow.
