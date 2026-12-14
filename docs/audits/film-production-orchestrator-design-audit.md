# Film Production Orchestrator — Design Audit

**Skill version:** 0.2.0  
**Repository branch:** main  
**Audit type:** Manual static specification and repository-consistency audit  
**Audit status:** Passed static audit; host-agent/runtime evaluation remains pending  
**Scope:** Compact skill entry point, four on-demand reference modules, 25 acceptance cases, canonical architecture, project-state contract, stage transitions, catalog, and skill specification standard.

## 1. Result

**24 / 24 static checks passed.**

The always-loaded orchestrator entry point was reduced from 35,530 to 17,538 characters (50.6% smaller). Detailed operational guidance was moved into four task-scoped references. This is a source-size reduction, not a measured host-agent token or latency benchmark.

The skill remains in `review`: no host runtime has yet demonstrated selective loading, and acceptance cases have not been executed.

## 2. Checks performed

| # | Check | Result |
|---:|---|---|
| 1 | Required YAML metadata and version/status | PASS |
| 2 | All 13 required skill-specification sections | PASS |
| 3 | Purpose, ownership, and exclusions remain explicit | PASS |
| 4 | Single host-agent architecture; no multi-agent control | PASS |
| 5 | Nine canonical stage identifiers retained | PASS |
| 6 | Canonical state lookup and resume behavior retained | PASS |
| 7 | User authority hierarchy and scoped approvals retained | PASS |
| 8 | Silence is not approval | PASS |
| 9 | Specialist routing and orchestrator-owned transitions retained | PASS |
| 10 | Handoff and specialist output contracts retained | PASS |
| 11 | Resource and tool-honesty safeguards retained | PASS |
| 12 | Rights remain a hard commercial-delivery gate | PASS |
| 13 | Script/subtitle/TTS text separation retained | PASS |
| 14 | OCR uncertainty and intentional text handling retained | PASS |
| 15 | Exactly 180-second profile boundary retained | PASS |
| 16 | Portrait and mixed-media composition safeguards retained | PASS |
| 17 | Failure, retry, pause, cancel, and resume safeguards retained | PASS |
| 18 | Targeted revision and cache invalidation retained | PASS |
| 19 | Final QC and Stage 8 delivery gate retained | PASS |
| 20 | Four reference files exist and their relative links resolve | PASS |
| 21 | Entry point explicitly instructs task-scoped reference loading | PASS |
| 22 | No critical rule is intentionally delegated to an unavailable runtime feature | PASS |
| 23 | 25 unique orchestrator acceptance cases are defined | PASS |
| 24 | Runtime test status is not misrepresented | PASS |

## 3. Context split and semantic coverage

| Previous content area | New location |
|---|---|
| Purpose, boundaries, activation triggers | `SKILL.md` |
| Required context, canonical state, status vocabulary, authority, scoped approval, handoff/result/transition contracts | `references/authority-state-and-handoffs.md` |
| Nine stages, exit conditions, specialist routing, profile and creative guardrails | `references/stage-routing-and-gates.md` |
| Failure matrix, retry, revision invalidation, rollback, pause/stop/cancel/resume, resource recovery | `references/recovery-and-invalidation.md` |
| Defect severity, asset rights, dialogue text integrity, quality gates, final QC and delivery | `references/quality-and-delivery-gates.md` |
| Workflow, automatic continuation, core invariants, output summary, evaluation and definition of done | `SKILL.md` |

Critical authority, approval, rights, tool-honesty, state-integrity, and recovery rules remain summarized in the entry point. Detailed templates and tables are available through the relevant reference.

## 4. Acceptance coverage

The suite now defines 25 cases across:
- new projects, normal routing, and bounded handoffs;
- approval scope, overrides, and conflicting instructions;
- rights and optional generation capability;
- OCR/text integrity and Kokoro normalization;
- targeted invalidation and render recovery;
- pause, resume, cancel, bounded retry, and tool honesty;
- full lifecycle and direct skill-call prevention;
- genre-aware humanization and intentional portrait composition;
- task-scoped reference loading (ORCH-025).

**Important:** These are test definitions, not passing test results. ORCH-025 needs a host runtime that can expose loaded-file/skill traces or an equivalent auditable retrieval plan.

## 5. Open items

No critical static specification issue remains. Runtime evidence is still required to:
- verify how the chosen host agent loads and invokes skills and on-demand references;
- measure actual context/token savings and any latency impact;
- test persistence and resume behavior with real project JSON files;
- execute all 25 acceptance cases and downstream integration tests;
- benchmark FFmpeg, Kokoro, OCR, CPU, RAM, disk, and render time on the target VM.

## 6. Promotion decision

**Keep status: `review`.**

Promote only after direct tests and relevant end-to-end integration tests pass with evidence. Do not infer runtime context savings from source-file size, and do not promote based solely on this static audit.
