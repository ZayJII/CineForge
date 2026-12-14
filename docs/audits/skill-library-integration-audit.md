# CineForge Skill Library — Repository Integration Audit

**Audit type:** Cross-skill repository consistency audit  
**Branch:** `main`  
**Result:** Static inventory and interface checks passed  
**Scope:** All 20 skill entry points, their acceptance-test files, their static audit reports, the skill index, and the canonical catalog/standards.

## 1. Inventory result

| Item | Expected | Verified |
|---|---:|---:|
| Skill entry points | 20 | 20 |
| Required frontmatter records | 20 | 20 |
| Complete 13-section specifications | 20 | 20 |
| Shared output envelopes | 20 | 20 |
| Acceptance-test files | 20 | 20 |
| Static design audit reports | 20 | 20 |
| Acceptance-test definitions | 231 | 231 |
| Skill index entries | 20 | 20 |
| Audit links in skill index | 20 | 20 |

Nineteen specialist frontmatter records use version `0.1.0`; `film-production-orchestrator` is version `0.2.0`. All 20 remain status `review`. Every entry point contains all 13 required skill-specification sections and the shared output envelope fields.

## 2. Cross-skill interface checks

- One host AI agent is the execution brain; skills are specialist knowledge/workflow modules.
- The orchestrator is the sole owner of lifecycle stage transitions and handoff routing.
- Specialist outputs use the shared result envelope.
- Approved screenplay, visual bible, shot, asset, render, and QC artifacts are versioned and traceable.
- `script_text`, `subtitle_text`, and `tts_text` remain distinct representations.
- Asset research and rights verification are separate responsibilities.
- AI media generation is optional and must not become a mandatory external API dependency.
- OCR/text inspection preserves intentional text and treats uncertain detections as review findings.
- Humanization evaluates observable craft quality and does not claim reliable AI-authorship detection.
- Python owns lightweight orchestration/metadata; FFmpeg owns media processing; cache/resource optimization owns reuse and scheduling.
- QC inspects actual candidate exports and cannot waive blockers.
- Delivery requires current QC/rights records and explicit authorization before external publication.

## 3. Catalog and dependency checks

- Every skill listed in the catalog has a corresponding `SKILL.md`.
- Specialist routing names in the orchestrator match the catalog.
- Cross-skill handoffs are routed through the orchestrator; specialists do not independently invoke one another as autonomous agents.
- Optional capabilities have a non-generation or lower-cost fallback where applicable.
- The implementation order in the catalog follows upstream dependencies.
- The skill index distinguishes drafted specifications from runtime-approved skills.

## 4. Known limits

This audit is static. It does not prove:
- that a chosen host agent loads every skill correctly;
- that the host agent follows the instructions reliably;
- that project JSON persistence/resume works;
- that any FFmpeg, Kokoro, OCR, download, or generation tool is installed;
- that the 231 acceptance cases pass;
- that the target VM meets any render-time target.

All 20 skills remain in `review` until runtime and integration evidence is recorded. The 231 cases are test definitions, not passing test results.

## 5. Evaluation fixture and next validation gate

A host-neutral [reference film fixture](../../tests/fixtures/the-unasked-question/README.md), original media generator, static fixture validator, and evidence-backed run recorder now exist. These improve reproducibility but do not execute an AI agent or prove film quality. All ten benchmark scenarios remain NOT RUN.

Next:

Use the evaluation project and test matrix to:
1. load the orchestrator and only the required specialist skills in the selected host agent;
2. execute skill-level acceptance cases;
3. test cross-skill artifact handoffs and revision invalidation;
4. run the reference short film through the lifecycle;
5. benchmark FFmpeg, Kokoro, OCR, cache behavior, CPU, RAM, and disk on the actual target VM;
6. promote only the skills whose runtime evidence meets the specification standard.
