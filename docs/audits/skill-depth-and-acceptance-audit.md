# CineForge Skill Depth and Acceptance Audit

**Audit date:** 2026-12-14  
**Branch:** `main`  
**Audit type:** Static skill-library depth, interface, and acceptance-suite review  
**Result:** Core specifications and acceptance schemas are standardized; runtime execution and host-agent evaluation infrastructure remain pending.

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
| Acceptance-case definitions | 231 |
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
| Film production orchestrator | 25 |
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
| **Total** | **231** |

## 3. Findings

### F-01 — Required specification structure is consistently present

**Severity:** Low  
All 20 entry points contain the required purpose/boundaries, activation conditions, inputs, knowledge, workflow, decision rules, output contract, quality standards, recovery, examples, references, and evaluation sections. The seven shared output-envelope fields are present in every skill.

**Disposition:** Keep the current standard. Structural completeness is a useful baseline, but it is not proof that the content is behaviorally correct.

### F-02 — Acceptance suites are useful and now use one canonical case schema

**Severity:** Medium  
**Disposition: Implemented.** All 231 cases across 20 suites use the six-field [Acceptance Case Standard](../standards/acceptance-case-standard.md), including evaluator type, input/scenario, expected behavior, prohibited behavior, evidence, and result vocabulary. The case index records 231 IDs. The additional ORCH-025 case follows the same schema.

Some tests are qualitative and correctly remain human- or hybrid-evaluated rather than being forced into brittle keyword assertions. The schema migration and static index validation do not constitute behavioral test execution.

### F-03 — Host-neutral evaluation fixture and evidence recorder implemented; host invocation adapter remains open

**Severity:** High  
**Disposition: Partially implemented.** The repository now contains the original [The Unasked Question fixture](../../tests/fixtures/the-unasked-question/README.md), a ten-scenario manifest, original-media generator, fixture-integrity validator, and a standard-library evidence recorder that initializes runs, records reviewer/evidence-backed scenario outcomes, and aggregates suite/release status. Eight fixture-validator tests, eight run-recorder tests, and four media-generator tests are defined. These tools do not invoke an AI host, capture native tool traces, or judge creative media.

**Remaining work:**
- Select the actual host agent/runtime and implement a thin adapter that records skill loads, prompts/handoffs, tool invocations, artifact IDs, and raw evidence references.
- Run the ten benchmark scenarios and the 231 skill acceptance cases; retain manual review for story, performance, image, and audio judgments.
- Record model/runtime/version, skill versions, fixture IDs, evidence, reviewer, and regression links.
- Execute the recorder/validator unit tests in a working Python environment or successful CI runner.

### F-04 — The orchestrator entry point is disproportionately large

**Severity:** Medium  
The orchestrator entry point was approximately 35.5k characters before optimization. It contained important authority, approval, recovery, routing, and lifecycle rules, but loading every detail for every task could consume unnecessary context.

**Disposition (2026-12-15): Implemented and statically audited.** The always-loaded entry point is now 17,538 characters, down from 35,530 (50.6% source-size reduction). Four task-scoped references hold stage routing/gates, authority/state/handoffs, recovery/invalidation, and quality/rights/delivery. Critical safeguards remain summarized in the entry point. ORCH-025 covers selective loading. Actual token savings and host behavior remain unverified until a runtime exposes loading traces.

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

The acceptance-schema and validation recommendations have been implemented in the repository:
1. All 230 original cases were migrated to the six-field [Acceptance Case Standard](../standards/acceptance-case-standard.md), preserving IDs and scenario intent.
2. A generated [case index](../../tests/acceptance-case-index.json), standard-library validator, unit-test definitions, and GitHub Actions steps were added.

The Python validators and unit tests have not yet been executed in this environment. The workflow must run on an assigned runner before their automated results can be reported.

The orchestrator context split is now implemented and statically audited:
1. The always-loaded entry point was reduced from 35,530 to 17,538 characters (50.6% source-size reduction).
2. Four task-scoped references now hold stage routing/gates, authority/state/handoffs, recovery/invalidation, and quality/rights/delivery detail.
3. The core entry point retains the critical invariants and explicitly instructs the host to load only relevant references.
4. Acceptance coverage increased from 24 to 25 cases with ORCH-025 for selective reference loading.

Remaining work, in order:
1. Select the host agent and implement its adapter only after its loading/tool contract is known.
2. Execute the 231 skill acceptance cases and ten reference-film scenarios; record evidence and repair defects.
3. Benchmark actual context use, Kokoro, FFmpeg, OCR, CPU, RAM, disk, and render time on the target environment.
4. Complete a real short-film delivery and final-QC review before any skill promotion.

## 6. Audit decision

**Specification structure:** consistent across the 20-skill library.  
**Acceptance-case design:** standardized and indexed across 231 definitions; runtime execution is pending.  
**Runtime readiness:** not established.  
**Skill approval:** none; all 20 remain `review`.

The host-neutral fixture and run-record workflow are now present. The next critical dependency is choosing the host agent so a real adapter and behavioral evaluation can be implemented; this decision cannot be safely guessed from a vendor-neutral repository.
