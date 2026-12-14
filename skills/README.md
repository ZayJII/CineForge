# CineForge Skills

This directory contains specialist filmmaking skills for one existing host AI agent. Skills are reusable knowledge and workflows, not independent agents.

## Core

| Skill | Status | Responsibility |
|---|---|---|
| [film-production-orchestrator](core/film-production-orchestrator/SKILL.md) | review | Coordinates project stages, approvals, specialist routing, state, handoffs, and recovery |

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

## Planned skill families

The following skills are defined in the [skill catalog and dependency map](../docs/architecture/skill-catalog-and-dependency-map.md). They are planned and are not implemented merely by being listed here.

- **Story and direction:** cinematic-storytelling, screenplay-writing, directing-and-storyboarding.
- **Visual craft:** cinematography, production-design-and-visual-bible, visual-continuity-and-artifact-inspection, film-editing.
- **Audio and language:** kokoro-tts-production, sound-design-and-audio-post, subtitles-and-localization.
- **Asset intelligence:** asset-research-and-selection, ai-media-production (optional), asset-rights-and-attribution.
- **Engineering:** python-media-automation, ffmpeg-video-engineering, render-cache-and-resource-optimization.
- **Quality and delivery:** ai-slop-prevention-and-humanization, production-quality-control, delivery-and-publishing.

## Skill authoring rules

Before adding a skill:
1. Read [Skill Specification Standard](../docs/standards/skill-specification-standard.md).
2. Confirm ownership and dependencies in the [catalog](../docs/architecture/skill-catalog-and-dependency-map.md).
3. Use the required `SKILL.md` structure and include meaningful evaluation cases.
4. Do not claim a tool or capability exists unless it is available and verified.
5. Run the skill's direct tests and affected integration tests before promoting it to `approved`.

## Audit records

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

## Implementation status

Only entries explicitly linked to a real skill file are implemented as repository content. A `review` skill is drafted but not yet approved by passing runtime tests. Planned skills remain planned until their own files, tests, and audits exist.
