# CineForge

**An open-source skill system that equips AI agents with professional filmmaking knowledge and production capabilities.**

CineForge is designed to help an existing AI agent plan, create, produce, review, and deliver films through a coordinated collection of specialist skills and lightweight local media tools.

The goal is not to build another video editor or require a collection of external AI agents. CineForge gives one capable host agent the filmmaking knowledge, structured workflows, decision rules, and quality standards it needs to work like a disciplined film-production team.

> **Project status:** The architecture and 20 specialist skill specifications are drafted, indexed, and statically audited. Runtime integration, acceptance-test execution, and target-environment benchmarks are still pending.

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
- **Humanization over AI slop.** Reject generic, repetitive, emotionally mismatched, or mechanically assembled results. Creative choices must feel intentional and specific to the story.
- **Quality is continuous.** Inspect source assets, individual shots, edits, audio, and final exports; do not leave all defect detection until the end.
- **Text integrity.** Keep generated visual text under control, and normalize spoken text separately from screenplay and subtitle text.

## Intended production workflow

0. **Brief** — capture the user's intent, audience, language, duration, format, constraints, and available capabilities.
1. **Development** — premise, genre, theme, conflict, characters, and ending.
2. **Screenwriting** — synopsis, treatment, screenplay, dialogue, and revisions.
3. **Pre-production** — character, location, and visual bibles; storyboard; shot list; and audio plan.
4. **Asset acquisition and creation** — research licensed stock media, prepare original assets, and use media-generation capabilities only when available.
5. **Shot production** — composition, framing, timing, camera movement, and continuity.
6. **Post-production** — editing, compositing, color, dialogue, sound design, music, subtitles, and finishing.
7. **Final quality control** — narrative, visual artifacts, unwanted text, continuity, pronunciation, audio, synchronization, licensing, and technical checks.
8. **Delivery** — masters, platform-specific versions, trailers, posters, and publishing materials.

## Skill architecture

CineForge contains 20 specialist skill specifications grouped around one existing host AI agent. The skills are knowledge/workflow modules, not separate autonomous agents. The orchestrator owns stage transitions and routes work to specialists.

- **Core:** production orchestration.
- **Story and direction:** storytelling, screenplay writing, directing/storyboarding.
- **Visual craft:** cinematography, visual bible, continuity/artifact inspection, editing.
- **Audio and language:** Kokoro TTS, sound design/audio post, subtitles/localization.
- **Asset intelligence:** asset research, rights/attribution, optional AI media production.
- **Engineering:** Python automation, FFmpeg engineering, render cache/resource optimization.
- **Quality and delivery:** humanization, production QC, delivery/publishing.

See the [skill index](skills/README.md) for every module, ownership boundary, status, test suite, and audit record. The [skill catalog](docs/architecture/skill-catalog-and-dependency-map.md) defines dependencies and implementation order.

**Current maturity:** all 20 skill entry points, acceptance-test definitions, and static design audits are present. Skills remain in `review` until their runtime tests pass on the intended host agent and CPU-only environment. Optional AI media generation is not a required dependency.

## Evaluation and validation

CineForge includes an original host-neutral benchmark project, [The Unasked Question](tests/fixtures/the-unasked-question/README.md). It exercises project-state resume, scoped approvals, dialogue/TTS text separation, pronunciation normalization, intentional versus suspicious visual text, rights blocking, targeted invalidation, interrupted-render recovery, audio/visual synchronization, and delivery gates.

Generate tiny original test media and validate the fixture:

```bash
python tools/generate_evaluation_media.py --output-dir /tmp/cineforge-eval-media
python tools/validate_evaluation_fixtures.py
python -m unittest discover -s tools -p "test_*.py" -v
python tools/validate_skill_library.py
python tools/validate_acceptance_cases.py
```

Create and record a manual/host-agent evaluation run:

```bash
python tools/evaluation_run.py init --output evaluation-run.json --run-id run-001 --revision <commit-sha> --host-name <host> --host-version <version>
python tools/evaluation_run.py record --run evaluation-run.json --scenario EV-001 --status PASS --observed "Observed behavior" --evidence evidence/EV-001.txt --reviewer "Reviewer"
python tools/evaluation_run.py finalize --run evaluation-run.json
```

The recorder is host-neutral and evidence-based; it does not invoke an AI agent or render a film. Every new run starts with all scenarios `NOT RUN`. A passing evaluation suite does not imply that the film is releasable: critical rights or approval findings can keep the release recommendation blocked. See the [evaluation matrix](docs/standards/evaluation-project-and-test-matrix.md) and [run report template](docs/standards/evaluation-run-report-template.md).

## Technical direction

The initial engineering direction prioritizes a modest CPU-only environment:

- **FFmpeg** as the primary media rendering and processing engine.
- **Python** for orchestration, asset management, validation, and automation.
- **Pillow** for lightweight image processing.
- **JSON and local files first** for project metadata, manifests, and asset records; adopt SQLite only when project scale or transactional needs justify it.
- **Kokoro TTS** as the planned voice-generation path, subject to compatibility and performance testing in the target environment.
- **Rules-first speech preprocessing** for numbers, dates, units, multipliers, acronyms, abbreviations, names, and context-sensitive terms; optional lightweight G2P or phoneme overrides only where the selected Kokoro runtime supports them.
- **Separate text representations:** preserve `script_text` as authored, `subtitle_text` as displayed, and `tts_text` as the normalized text sent to speech synthesis. For example, `10x` may remain `10x` in a subtitle while becoming `ten times` in TTS when that is the intended meaning.
- **Pronunciation lexicon and listening QA** for character names, locations, foreign words, technical vocabulary, and recurring terms. Pin and test the exact Kokoro runtime because normalization, dictionaries, and phoneme features vary between implementations.
- **OCR-assisted visual text inspection** as an optional, sampled-frame quality check. Tesseract or another lightweight OCR engine may flag suspicious text for review; OCR must not automatically erase legitimate story text.
- **Shot-based rendering and caching** so unchanged shots do not need to be rendered again.

The system should avoid making heavyweight 3D engines, WebGL, browser-based renderers, or GPU-only workflows foundational requirements. Optional integrations may be added when they are genuinely available, useful, and do not compromise the lightweight core.


## Humanization and AI-slop prevention

CineForge should not accept a result merely because it is technically complete or visually polished. The production workflow must actively prevent generic, repetitive, and obviously machine-assembled work.

The checks apply across the whole film:

- **Story:** specific premises, motivated character choices, meaningful cause and effect, earned reveals, and avoidance of interchangeable plots or empty twists.
- **Writing and dialogue:** distinct character voices, subtext, natural phrasing, purposeful silence, and avoidance of exposition that should be shown visually.
- **Direction and visuals:** motivated framing, varied but coherent shot choices, believable spatial relationships, intentional composition, and style consistency.
- **Editing and pacing:** scene rhythm that follows dramatic intent; avoid repetitive shot patterns, arbitrary transitions, and constant music or motion.
- **Performance and sound:** emotion appropriate to the scene, controlled delivery, meaningful ambience, and sound effects that match visible action.

Humanization does not mean making every film photorealistic. Animation, stylized horror, fantasy, and other visual languages are valid when their choices are deliberate and internally consistent. AI-origin detection is not a substitute for judging actual craft and defects.

## Visual text integrity and artifact inspection

Generated images and video can contain malformed lettering, long accidental text strips, gibberish, fake subtitles, unintended logos, or other text contamination. CineForge should treat these as inspectable visual defects.

A proposed inspection workflow:

1. Sample representative frames from each generated or acquired shot.
2. Run OCR or text-region detection where practical and record the detected text and its screen location.
3. Classify each detection using shot context: intended story text, approved signage, subtitles, UI/graphics, watermark, or suspicious artifact.
4. Flag uncertain detections for review rather than deleting them automatically.
5. Repair in the least destructive way: regenerate the shot, replace the source, crop/reframe, mask, or create a controlled overlay.
6. Inspect neighboring frames to catch flickering, changing, or intermittently appearing text.

Important text—letters, signs, labels, title cards, and subtitles—should preferably be authored as controlled overlays after image generation, not entrusted to an image generator. OCR is a helper, not a perfect judge: it can miss distorted text and mistake legitimate visual detail for an artifact.

## Kokoro speech text and pronunciation

Speech synthesis requires a dedicated preparation stage. The screenplay, subtitles, and TTS input must remain separate so spoken normalization never silently changes the written film.

- Normalize numbers, dates, times, ordinals, units, currencies, ratios, and multipliers according to context.
- Expand acronyms and abbreviations when the intended spoken form is known.
- Maintain project pronunciation entries for character names, locations, invented words, foreign terms, and recurring technical vocabulary.
- Resolve ambiguous forms contextually. Do not blindly convert every occurrence of a string such as `10x`: it may mean “ten times,” magnification, or a model name.
- Use phoneme/G2P overrides only after confirming support in the exact Kokoro runtime and voice pipeline being used.
- Generate short pronunciation samples and listen before rendering long dialogue. Recheck names, numbers, sentence boundaries, pacing, and voice consistency in the assembled film.

The first implementation should favor deterministic rules and a compact project lexicon. Heavy NLP models are not foundational requirements for the target CPU-only environment.

## Quality systems and acceptance gates

The quality architecture should include the following connected checks, implemented as a small number of coherent skills:

- **Visual artifact inspection:** anatomy and shape stability, object permanence, perspective, lighting, shadows, reflections, biological motion, and physical plausibility.
- **Text artifact inspection:** unwanted lettering, accidental text strips, fake subtitles, logos, and inconsistent text across frames.
- **Cinematic pacing:** shot duration, rhythm, pauses, silence, transitions, and repetition.
- **Performance direction:** character voice identity, emotion, pace, volume, pauses, and emphasis.
- **Sound design and A/V synchronization:** ambience, foley, music dynamics, dialogue clarity, lip-sync where applicable, and synchronization of impacts or movement sounds.
- **Subtitle and localization review:** timing, readability, line breaks, punctuation, terminology, and preservation of meaning and character voice.
- **Copyright and provenance review:** source, creator, license, access date, attribution, and permission compatibility for every external asset.
- **Final film quality gate:** story clarity, continuity, visual defects, pronunciation, audio balance and clipping, subtitle correctness, synchronization, frame rate, resolution, encoding, and required credits.

Quality checks should distinguish blocking defects from optional polish. A shot with severe text contamination, broken continuity, unintelligible dialogue, or unclear usage rights should not pass simply because the export completed.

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
- Separate short-form and long-form production profiles: short-form is under 180 seconds, long-form is over 180 seconds, and an exactly 180-second project must explicitly select its profile.

These are target standards; actual export support will be implemented and validated as the project develops.

## Skills

- [Skill index](skills/README.md) — all 20 skill modules, status, tests, and audit records.
- [Evaluation project and test matrix](docs/standards/evaluation-project-and-test-matrix.md) — reference film, integration cases, and resource measurements.
- [Skill library integration audit](docs/audits/skill-library-integration-audit.md) — inventory and cross-skill contract audit; runtime validation remains pending.
- [Repository readiness audit](docs/audits/repository-readiness-audit.md) — static review of the 20 skill specifications, 231 acceptance-case definitions, and current release blockers.
- [Evaluation fixture and recorder audit](docs/audits/evaluation-fixture-and-runner-audit.md) — static review of the benchmark project and evidence-recording tools.
- [Evaluation fixture and recorder audit](docs/audits/evaluation-fixture-and-runner-audit.md) — static review of the benchmark project and host-neutral evaluation tools.

## Design documents

The current design specifications are maintained separately so each can be reviewed and revised without turning the README into the full technical manual:

- [Production architecture](docs/architecture/production-architecture.md) — system layers, production lifecycle, approvals, rendering strategy, and quality gates.
- [Project state and artifact contracts](docs/architecture/project-state-and-artifact-contracts.md) — project records, stable IDs, asset provenance, render cache identity, dependencies, and QC records.
- [Orchestrator stage transitions](docs/architecture/orchestrator-stage-transitions.md) — stage gates, specialist handoffs, approval behavior, pause/recovery, and acceptance tests.
- [Skill catalog and dependency map](docs/architecture/skill-catalog-and-dependency-map.md) — skill responsibilities, boundaries, optional capabilities, dependencies, and implementation order.
- [Host agent integration guide](docs/architecture/host-agent-integration-guide.md) — vendor-neutral skill loading, handoffs, tool adapters, persistence, and runtime gates.
- [Host adapter contract](docs/architecture/host-adapter-contract.md) — logical adapter API, event trace schema, conformance levels, and evaluation evidence.
- [Skill specification standard](docs/standards/skill-specification-standard.md) — required skill structure, inputs/outputs, boundaries, versioning, and evaluation rubric.
- [Evaluation project and test matrix](docs/standards/evaluation-project-and-test-matrix.md) — reference short film, skill/integration tests, regression cases, and CPU/RAM measurements.

These documents define the intended architecture and skill interfaces. The skill specifications are present in the repository, but the host-agent adapter and production runtime have not yet been implemented or validated.

## Development roadmap

1. **Foundation and architecture** — documentation, state contracts, stage gates, skill catalog, and authoring standard.
2. **Skill specifications** — 20 specialist skill entry points, acceptance cases, examples, and static audits.
3. **Runtime integration** — load the skills in the chosen host agent and validate handoffs/state persistence.
4. **Target-environment validation** — execute the evaluation film, benchmark Kokoro/OCR/FFmpeg, and test CPU/RAM/cache recovery.
5. **Approval and release** — promote only skills whose runtime tests pass and whose integration dependencies are verified.

The skill specifications and static audits are complete as repository content. Runtime integration, execution of acceptance tests, and target-VM benchmarks remain future work. Do not treat documentation completion as proof that the runtime is operational.

## Repository structure

```text
CineForge/
├── README.md
├── LICENSE
├── NOTICE
├── docs/
│   ├── architecture/
│   ├── standards/
│   └── audits/
├── tools/
│   ├── evaluation_run.py
│   ├── generate_evaluation_media.py
│   ├── test_evaluation_run.py
│   ├── test_generate_evaluation_media.py
│   ├── test_validate_acceptance_cases.py
│   ├── test_validate_evaluation_fixtures.py
│   ├── test_validate_skill_library.py
│   ├── validate_acceptance_cases.py
│   ├── validate_evaluation_fixtures.py
│   └── validate_skill_library.py
├── tests/
│   ├── acceptance-case-index.json
│   └── fixtures/
│       └── the-unasked-question/
└── skills/
    ├── core/
    ├── story/
    ├── visual/
    ├── audio/
    ├── assets/
    ├── engineering/
    └── quality/
```

Each skill directory contains a `SKILL.md` entry point and an acceptance-test suite using the [Acceptance Case Standard](docs/standards/acceptance-case-standard.md). Run `python -m unittest discover -s tools -p "test_*.py" -v`, `python tools/validate_skill_library.py`, `python tools/validate_acceptance_cases.py`, and `python tools/validate_evaluation_fixtures.py` from the repository root. The validators check skill structure, canonical case fields, unique IDs, and the generated case index; they do not execute the 231 behavioral cases or approve runtime behavior. Regenerate the index after case edits with `python tools/validate_acceptance_cases.py --write-index`.

## Latest skill-library audit

The [Skill Depth and Acceptance Audit](docs/audits/skill-depth-and-acceptance-audit.md) reviewed all 20 skill entry points and 231 acceptance-case definitions. The cases use the canonical schema and generated index. The orchestrator entry point has since been reduced by 50.6% and split into four task-scoped references; host-agent selective loading still requires runtime verification. All skills remain in `review`; no behavioral test results are implied.

## Contributing

Contributions should improve the accuracy, usefulness, clarity, and testability of the filmmaking knowledge. Prefer evidence-based guidance, cite authoritative references where practical, distinguish established practice from subjective creative advice, and include examples or evaluation cases for significant workflow changes.

Before contributing third-party material, confirm that it can legally be redistributed under the repository's license. Do not commit API keys, credentials, private data, or unlicensed media.

## License

The original project materials are intended to be distributed under the [Apache License 2.0](LICENSE), unless a file or directory states otherwise. Third-party assets and references remain subject to their own terms.
