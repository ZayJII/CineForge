# CineForge

**An open-source skill system that equips AI agents with professional filmmaking knowledge and production capabilities.**

CineForge is designed to help an existing AI agent plan, create, produce, review, and deliver films through a coordinated collection of specialist skills and lightweight local media tools.

The goal is not to build another video editor or require a collection of external AI agents. CineForge gives one capable host agent the filmmaking knowledge, structured workflows, decision rules, and quality standards it needs to work like a disciplined film-production team.

> **Project status:** Early design and foundation. The architecture and skills described here are goals and planned components, not claims that they are already implemented.

## Vision

Make professional film-production practice more accessible by turning deep filmmaking knowledge into reusable, modular skills that an AI agent can apply across projects and genres.

CineForge is intended for narrative filmmaking: horror, mystery, thriller, drama, fantasy, and other cinematic forms. It should support both short and long productions, while keeping the workflow adaptable to the story rather than forcing every project into one visual style.

## Design principles

- **One host agent, many specialist skills.** Skills provide expertise and workflows; they are not separate AI agents or mandatory external model providers.
- **Story first.** Creative decisions should serve character, emotion, suspense, clarity, and dramatic intent.
- **Human-directed milestones.** The agent can handle production work while asking for approval at important creative checkpoints. Users can revise, replace, or regenerate individual shots.
- **Visual coherence.** A visual bible and continuity controls help unify footage, generated media, illustrations, and motion graphics.
- **Lightweight production.** Prefer CPU-friendly tools and shot-based rendering over heavyweight real-time 3D or browser rendering.
- **Open and license-aware.** Track the source and license of third-party media; never assume that an asset is free to use.
- **Modular and testable.** Build skills incrementally, with clear inputs, outputs, quality checks, and failure handling.

## Intended production workflow

1. **Development** — premise, genre, theme, conflict, characters, and ending.
2. **Screenwriting** — synopsis, treatment, screenplay, dialogue, and revisions.
3. **Pre-production** — character, location, and visual bibles; storyboard; shot list; and audio plan.
4. **Asset acquisition and creation** — research licensed stock media, prepare original assets, and use media-generation capabilities only when available.
5. **Shot production** — composition, framing, timing, camera movement, and continuity.
6. **Post-production** — editing, compositing, color, dialogue, sound design, music, subtitles, and finishing.
7. **Quality control** — narrative, visual, continuity, audio, synchronization, and technical checks.
8. **Delivery** — masters, platform-specific versions, trailers, posters, and publishing materials.

## Planned skill architecture

### Core skills

| Skill | Responsibility |
|---|---|
| `film-production-orchestrator` | Coordinates the production pipeline and invokes specialist skills in the right order. |
| `cinematic-storytelling` | Narrative structure, conflict, character, emotion, pacing, suspense, and payoff. |
| `screenplay-writing` | Screenplay format, scenes, dialogue, action, and revisions. |
| `cinematography` | Shot selection, framing, angles, movement, composition, and lighting. |
| `visual-continuity` | Consistency of characters, wardrobe, locations, props, time, and atmosphere. |
| `film-editing` | Timeline design, rhythm, montage, transitions, and visual storytelling. |
| `audio-production` | Voice, dialogue direction, ambience, sound effects, music, mixing, and synchronization. |
| `production-quality-control` | Creative and technical review, defect detection, and delivery checks. |

### Supporting skill areas

- **Story and direction:** character development, storyboarding, shot planning, directing, and production design.
- **Visual craft:** camera language, color grading, composition, and continuity.
- **Audio craft:** dialogue direction, voice production, sound design, and subtitle production.
- **Asset intelligence:** stock-footage research, asset selection, license compliance, attribution, and asset-library management.
- **Production engineering:** FFmpeg workflows, Python media automation, image processing, Kokoro TTS integration, render optimization, caching, and media validation.
- **Delivery:** quality assurance, export profiles, trailers, posters, and YouTube packaging.

The orchestrator should coordinate these skills sequentially and pass structured production context between them. It should not assume that every task needs every skill.

## Technical direction

The initial engineering direction prioritizes a modest CPU-only environment:

- **FFmpeg** as the primary media rendering and processing engine.
- **Python** for orchestration, asset management, validation, and automation.
- **Pillow** for lightweight image processing.
- **SQLite and/or JSON** for project metadata, manifests, and asset records.
- **Kokoro TTS** as the planned voice-generation path, subject to compatibility and performance testing in the target environment.
- **Shot-based rendering and caching** so unchanged shots do not need to be rendered again.

The system should avoid making heavyweight 3D engines, WebGL, browser-based renderers, or GPU-only workflows foundational requirements. Optional integrations may be added when they are genuinely available, useful, and do not compromise the lightweight core.

## Media licensing and attribution

CineForge should maintain provenance for every third-party asset used in a production:

- Record the creator, source URL, asset identifier, license, access date, and required attribution.
- Verify the license at the source before use; do not infer permission from a search result or download availability.
- Prefer assets with clear commercial-use permissions and no attribution requirement when quality is comparable.
- Support attribution when it is required and permitted.
- Reject assets whose restrictions conflict with the intended distribution, including non-commercial-only assets for commercial projects.
- Treat each asset's license independently. The repository's license does not relicense third-party footage, images, music, fonts, or other media.

## Output targets

The intended delivery targets include:

- Landscape: 16:9, 1920×1080.
- Portrait: 9:16, 1080×1920, with intentional recomposition rather than an automatic center crop.
- Frame rate: 24 fps.
- Separate short-form and long-form production profiles, with explicit duration boundaries to be defined in the relevant configuration.

These are target standards; actual export support will be implemented and validated as the project develops.

## Development roadmap

1. **Foundation** — project documentation, conventions, license, and skill specification format.
2. **Production intelligence** — orchestrator, storytelling, screenplay, and directing knowledge.
3. **Visual intelligence** — cinematography, art direction, storyboards, and continuity.
4. **Audio intelligence** — voice direction, TTS workflow, sound design, and mixing.
5. **Production engineering** — FFmpeg, Python automation, asset handling, caching, and optimization.
6. **Quality and delivery** — review workflows, export validation, and publishing packages.
7. **Evaluation** — realistic test projects, skill-level checks, and end-to-end production trials.

Each skill should be developed with substantial domain knowledge, a practical workflow, decision rules, technical guidance, quality standards, failure handling, examples, and references. Skills should be tested with real tasks before being treated as production-ready.

## Repository structure (planned)

```text
CineForge/
├── README.md
├── LICENSE
├── NOTICE
├── docs/
│   ├── architecture/
│   ├── standards/
│   └── decisions/
├── skills/
│   ├── core/
│   ├── story/
│   ├── visual/
│   ├── audio/
│   ├── assets/
│   ├── engineering/
│   └── delivery/
├── tools/
└── examples/
```

This is an intended structure and may evolve as the skill format and implementation become clearer.

## Contributing

Contributions should improve the accuracy, usefulness, clarity, and testability of the filmmaking knowledge. Prefer evidence-based guidance, cite authoritative references where practical, distinguish established practice from subjective creative advice, and include examples or evaluation cases for significant workflow changes.

Before contributing third-party material, confirm that it can legally be redistributed under the repository's license. Do not commit API keys, credentials, private data, or unlicensed media.

## License

The original project materials are intended to be distributed under the [Apache License 2.0](LICENSE), unless a file or directory states otherwise. Third-party assets and references remain subject to their own terms.
