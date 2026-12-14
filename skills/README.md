# CineForge Skills

This directory contains specialist filmmaking skills for one existing host AI agent. Skills are reusable knowledge and workflows, not independent agents.

## Core

| Skill | Status | Responsibility |
|---|---|---|
| [film-production-orchestrator](core/film-production-orchestrator/SKILL.md) | review | Coordinates project stages, approvals, specialist routing, state, handoffs, and recovery; loads detailed references only when needed |

## Story and direction

| Skill | Status | Responsibility |
|---|---|---|
| [cinematic-storytelling](story/cinematic-storytelling/SKILL.md) | review | Develops premise, theme, character motivation, dramatic structure, suspense, and payoff |
| [screenplay-writing](story/screenplay-writing/SKILL.md) | review | Converts approved story direction into a filmable, versioned screenplay and scene breakdown |
| [directing-and-storyboarding](story/directing-and-storyboarding/SKILL.md) | review | Plans scene intent, blocking, performance beats, storyboards, and coverage |

## Audio and language

| Skill | Status | Responsibility |
|---|---|---|
| [kokoro-tts-production](audio/kokoro-tts-production/SKILL.md) | review | Normalizes speech text, manages pronunciation and voice identity, and checks Kokoro takes |
| [sound-design-and-audio-post](audio/sound-design-and-audio-post/SKILL.md) | review | Plans ambience, foley, effects, music, synchronization, and mixing |
| [subtitles-and-localization](audio/subtitles-and-localization/SKILL.md) | review | Produces readable, synchronized subtitles and localized text |

## Quality and delivery

| Skill | Status | Responsibility |
|---|---|---|
| [ai-slop-prevention-and-humanization](quality/ai-slop-prevention-and-humanization/SKILL.md) | review | Reviews specificity, natural dialogue, emotion, pacing, and deliberate style |
| [production-quality-control](quality/production-quality-control/SKILL.md) | review | Runs evidence-based cross-domain checks and final release gates |
| [delivery-and-publishing](quality/delivery-and-publishing/SKILL.md) | review | Packages approved masters, variants, subtitles, credits, and publishing materials |

## Engineering

| Skill | Status | Responsibility |
|---|---|---|
| [python-media-automation](engineering/python-media-automation/SKILL.md) | review | Manages project JSON, manifests, safe file operations, and lightweight orchestration |
| [ffmpeg-video-engineering](engineering/ffmpeg-video-engineering/SKILL.md) | review | Plans and validates FFmpeg shot rendering, audio/video assembly, and encoding |
| [render-cache-and-resource-optimization](engineering/render-cache-and-resource-optimization/SKILL.md) | review | Manages cache identity, targeted invalidation, proxies, and resource use |

## Asset intelligence

| Skill | Status | Responsibility |
|---|---|---|
| [asset-research-and-selection](assets/asset-research-and-selection/SKILL.md) | review | Finds and compares footage, images, music, and sound assets |
| [asset-rights-and-attribution](assets/asset-rights-and-attribution/SKILL.md) | review | Verifies intended-use permissions, provenance, and attribution requirements |
| [ai-media-production](assets/ai-media-production/SKILL.md) | review · optional | Plans and inspects generated media when the host agent has a real generation capability |

## Visual craft

| Skill | Status | Responsibility |
|---|---|---|
| [cinematography](visual/cinematography/SKILL.md) | review | Defines framing, camera movement, lighting intent, and shot visual treatment |
| [visual-continuity-and-artifact-inspection](visual/visual-continuity-and-artifact-inspection/SKILL.md) | review | Checks continuity, visual defects, gibberish text, and temporal text artifacts |
| [production-design-and-visual-bible](visual/production-design-and-visual-bible/SKILL.md) | review | Defines visual identity, character/location references, and mixed-media rules |
| [film-editing](visual/film-editing/SKILL.md) | review | Assembles shots into a coherent film through sequence, rhythm, and pacing |

The `film-production-orchestrator` entry point is now split into a compact activation skill and four task-scoped reference modules. The references are not separate skills or agents; a host should load only the modules relevant to the current task. This selective-loading behavior still needs runtime verification.

## Current implementation maturity

All 20 skills in the catalog now have:
- a `SKILL.md` entry point following the shared skill specification standard;
- a dedicated acceptance-test file;
- a static design audit report.

The repository currently contains **231 acceptance-test definitions** across the 20 skills. A host-neutral reference film fixture, fixture validator, original-media generator, and evidence-backed run recorder are also included. All cases now use the canonical six-field schema and are listed in [`tests/acceptance-case-index.json`](../tests/acceptance-case-index.json). These are test definitions, not 231 passing runtime tests. All 20 skills remain in `review` until their host-agent behavior and downstream handoffs are tested.

The only optional specialist is `ai-media-production`. It requires an actual image/video generation capability from the host agent and is not a dependency of the core system.

## Skill authoring rules

Before adding a skill:
1. Read [Skill Specification Standard](../docs/standards/skill-specification-standard.md) and [Acceptance Case Standard](../docs/standards/acceptance-case-standard.md).
2. Confirm ownership and dependencies in the [catalog](../docs/architecture/skill-catalog-and-dependency-map.md).
3. Use the required `SKILL.md` structure and include meaningful evaluation cases.
4. Do not claim a tool or capability exists unless it is available and verified.
5. Run the skill's direct tests and affected integration tests before promoting it to `approved`.

## Audit records

- [Repository Readiness Audit](../docs/audits/repository-readiness-audit.md) — static review of all 20 skill specifications, 231 acceptance-case definitions, and release blockers.
- [Evaluation Fixture and Recorder Audit](../docs/audits/evaluation-fixture-and-runner-audit.md) — static review of the reference-film fixture and evidence recorder.

- [Skill Library Integration Audit](../docs/audits/skill-library-integration-audit.md) — cross-skill inventory, interface, and dependency checks; runtime tests remain pending.
- [Host Agent Integration Guide Audit](../docs/audits/host-agent-integration-guide-audit.md) — static integration contract checks; adapter tests remain pending.
- [Film Production Orchestrator design audit](../docs/audits/film-production-orchestrator-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Cinematic Storytelling design audit](../docs/audits/cinematic-storytelling-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Screenplay Writing design audit](../docs/audits/screenplay-writing-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Directing and Storyboarding design audit](../docs/audits/directing-and-storyboarding-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Cinematography design audit](../docs/audits/cinematography-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Visual Continuity and Artifact Inspection design audit](../docs/audits/visual-continuity-and-artifact-inspection-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Production Design and Visual Bible design audit](../docs/audits/production-design-and-visual-bible-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Film Editing design audit](../docs/audits/film-editing-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Kokoro TTS Production design audit](../docs/audits/kokoro-tts-production-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Sound Design and Audio Post design audit](../docs/audits/sound-design-and-audio-post-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Subtitles and Localization design audit](../docs/audits/subtitles-and-localization-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Asset Research and Selection design audit](../docs/audits/asset-research-and-selection-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Asset Rights and Attribution design audit](../docs/audits/asset-rights-and-attribution-design-audit.md) — static specification consistency checks; runtime/legal tests remain pending.
- [AI Media Production design audit](../docs/audits/ai-media-production-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Python Media Automation design audit](../docs/audits/python-media-automation-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [FFmpeg Video Engineering design audit](../docs/audits/ffmpeg-video-engineering-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Render Cache and Resource Optimization design audit](../docs/audits/render-cache-and-resource-optimization-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [AI Slop Prevention and Humanization design audit](../docs/audits/ai-slop-prevention-and-humanization-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Production Quality Control design audit](../docs/audits/production-quality-control-design-audit.md) — static specification consistency checks; runtime tests remain pending.
- [Delivery and Publishing design audit](../docs/audits/delivery-and-publishing-design-audit.md) — static specification consistency checks; runtime tests remain pending.

## Static validation and evaluation records

Run `python -m unittest discover -s tools -p "test_*.py" -v`, `python tools/validate_skill_library.py`, `python tools/validate_acceptance_cases.py`, and `python tools/validate_evaluation_fixtures.py`. The acceptance validator checks required case fields, evaluator/result vocabulary, global ID uniqueness, and index consistency. The evaluation fixture validator checks project-record links, rights states, dialogue representations, and the ten NOT RUN scenarios. Regenerate the index after case edits with `python tools/validate_acceptance_cases.py --write-index`. GitHub Actions is configured to run these checks, but the latest observed workflow run (#93) ended before any job steps ran because no runner was assigned (`runner_id=0`, no runner name, empty steps). CI execution remains unverified until a job actually runs. These are static checks, not execution of the 231 skill acceptance cases.

Use the [Evaluation Run Report Template](../docs/standards/evaluation-run-report-template.md) to record actual skill, integration, and end-to-end test evidence. A test definition or static check must never be reported as a runtime pass.

## Latest depth and acceptance audit

See the [Skill Depth and Acceptance Audit](../docs/audits/skill-depth-and-acceptance-audit.md). The audit confirms structural completeness across the 20 specifications and reviews all 231 test definitions. The acceptance schema and index are standardized, and the orchestrator's detailed material has been moved into four task-scoped references. Runtime evaluation, host-agent selection, and measured context savings remain outstanding.

## Implementation status

All 20 catalog entries have repository skill files, acceptance tests, and static audit reports. They are implemented as skill specifications, not yet runtime-approved. Runtime execution, target-VM benchmarking, and approval remain pending.
