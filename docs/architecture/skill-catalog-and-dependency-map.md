# CineForge Skill Catalog and Dependency Map

**Status:** Current skill catalog and implementation map — all 20 skill entry points, test suites, and static audits are present; runtime approval remains pending.
**Purpose:** Prevent overlapping responsibilities, unnecessary skill fragmentation, and circular handoffs.
**Depends on:** [Production Architecture](production-architecture.md), [Orchestrator Stage Transitions](orchestrator-stage-transitions.md), [Skill Specification Standard](../standards/skill-specification-standard.md), and [Project State and Artifact Contracts](project-state-and-artifact-contracts.md).

## 1. Catalog principles

The catalog is intentionally a set of substantial skills, not dozens of tiny prompt files.

- Each skill owns one coherent professional responsibility.
- Closely related procedures belong together when they share inputs, decisions, and outputs.
- Specialized knowledge may live in reference files inside a skill rather than becoming another skill.
- The orchestrator chooses skills based on the task and current production stage.
- A skill may recommend another skill, but the orchestrator owns ordering and handoff.
- No skill is an autonomous agent or an always-running process.
- Optional capabilities must not become mandatory dependencies unless the project proves they are essential.

The inventory below is a design target. A skill is not implemented merely because it appears in this catalog.

## 2. Core orchestration skill

| Skill | Owns | Does not own |
|---|---|---|
| film-production-orchestrator | Project lifecycle, stage gates, approvals, skill selection, handoffs, project-state updates, recovery routing | Specialist creative craft, media rendering implementation, overriding user decisions |

This is the control skill. Its always-loaded entry point must stay concise and coordinate rather than duplicate specialist knowledge. Detailed stage, authority, recovery, and QC procedures may live in task-scoped reference files inside the skill; the host loads only the references required by the current task. References do not create new skills or independent agents.

## 3. Story and direction skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| cinematic-storytelling | Premise, theme, genre conventions, conflict, stakes, character motivation, structure, suspense, emotional payoff | Story brief, logline, synopsis, treatment, story diagnostics | Does not own screenplay formatting or detailed shot execution |
| screenplay-writing | Screenplay structure, scene construction, action lines, dialogue, revisions, formatting, scene breakdown | Versioned screenplay, scene records, dialogue cues, revision notes | Does not independently change approved story direction |
| directing-and-storyboarding | Dramatic staging, performance intention, blocking, visual beats, storyboard logic, shot purpose and coverage planning | Director's plan, storyboard notes, shot intentions, performance notes | Does not own technical camera execution or final edit |

### Story quality capability

Humanization checks for specificity, cliché avoidance, character voice, subtext, exposition, emotional plausibility, and scene purpose should be shared with the dedicated humanization skill. Story skills remain responsible for applying those findings within their own domain.

## 4. Visual craft skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| cinematography | Shot size, lens language where applicable, angle, composition, camera movement intent, lighting principles, visual emphasis | Shot specifications, camera and lighting guidance | Does not require a physical or 3D camera engine |
| production-design-and-visual-bible | Art direction, palette, texture, environments, props, wardrobe logic, style coherence across mixed media | Visual bible, location and prop design notes, reference requirements | Does not own individual asset licensing |
| visual-continuity-and-artifact-inspection | Character/prop/location consistency, spatial logic, anatomy and shape stability, temporal defects, unwanted text, gibberish, fake subtitles and accidental logos | Continuity notes, artifact findings, repair recommendations, frame/timecode evidence | OCR and detectors flag candidates; this skill or human review decides whether text is truly unwanted |
| film-editing | Shot order, pacing, transitions, montage, scene rhythm, visual storytelling, edit revisions | Edit decision notes, sequence plan, timing changes | Does not own final codec/export implementation |

### Text-artifact capability placement

Text-region detection, OCR sampling, suspicious text classification, temporal text stability, and cleanup guidance belong inside visual-continuity-and-artifact-inspection as related procedures. They should not initially be split into separate skills. A separate skill may be justified only if real use demonstrates independent workflows or substantially different expertise.

## 5. Audio and language skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| kokoro-tts-production | Voice selection, text normalization, pronunciation lexicon, Kokoro compatibility, dialogue performance direction, synthesis, take review | TTS-ready text, pronunciation entries, voice takes, speech QC findings | Must not rewrite the approved screenplay or subtitle wording silently |
| sound-design-and-audio-post | Ambience, foley, sound effects, music direction, dialogue cleanup, mixing, dynamics, audio-visual sync | Audio cue plan, stems, mix, audio QC findings | Does not own speech spelling or subtitle localization |
| subtitles-and-localization | Subtitle segmentation, timing, line breaks, readability, spelling, translation, terminology, language variants | Subtitle files, localization notes, subtitle QC findings | Must preserve intended dialogue meaning and character voice; does not change the spoken performance |

### Kokoro text handling

Text normalization and pronunciation are capabilities of kokoro-tts-production, not separate skills at the start. That skill must preserve three representations:
- screenplay text as authored;
- subtitle text as displayed;
- TTS text normalized for speech.

The pronunciation lexicon and runtime-specific phoneme/G2P handling belong to the same skill because they are part of the same speech-preparation and synthesis workflow.

## 6. Asset intelligence skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| asset-research-and-selection | Search strategy, source comparison, relevance, visual fit, quality, shot matching, source availability | Candidate asset shortlist, selected asset recommendations, source metadata | Does not declare legal clearance without rights review |
| ai-media-production | Prompt and reference design for images/video using generation capabilities already available to the host agent; iteration, consistency guidance, output review, generation provenance | Generation briefs/prompts, candidate generated assets, revision notes, provenance metadata | No mandatory external model/API; cannot assume generation tools exist or claim a generation succeeded without an actual result |
| asset-rights-and-attribution | License verification, commercial-use compatibility, modification rights, attribution wording, provenance records, asset quarantine | Rights status, evidence record, credits/attribution data, rejection findings | Does not assume download availability means permission |

Stock-footage discovery belongs to asset-research-and-selection. Prompting, reference preparation, and iterative creation of generated images/video belong to ai-media-production, which is optional and only runs when the host agent has an available generation capability. Neither skill may assume an external model API or cloud service. Generated-media provenance must still be recorded in the asset manifest.

## 7. Engineering skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| ffmpeg-video-engineering | FFmpeg/ffprobe operations, media assembly, filters, encoding, muxing, media validation | Reproducible commands or scripts, render outputs, technical reports | Does not make creative edit decisions |
| python-media-automation | Project files, JSON records, stable IDs, orchestration helpers, validation scripts, asset manifests | Automation scripts, validated project-state updates, reports | Does not become a heavyweight application framework |
| render-cache-and-resource-optimization | Shot cache identity, dependency invalidation, proxy strategy, CPU/RAM limits, resumable rendering, benchmarks | Cache plans, resource profiles, render optimization findings | Does not change visual quality targets without approval |

Pillow operations, lightweight image preparation, thumbnails, and simple masks should be supporting procedures within python-media-automation or the relevant visual skill. They do not need a standalone skill initially.

## 8. Quality and delivery skills

| Skill | Owns | Primary outputs | Boundaries |
|---|---|---|---|
| ai-slop-prevention-and-humanization | Specificity, originality, natural dialogue, emotional plausibility, purposeful visuals, pacing variation, avoidance of repetitive or generic patterns | Humanization review, prioritized revisions, quality findings | Does not claim perfect AI-origin detection or force every genre into realism |
| production-quality-control | Cross-domain acceptance checks, severity assignment, final quality gate, defect tracking and verification | QC reports, blocker/major/minor findings, pass/fail recommendation | Does not silently fix creative work or waive blocking issues |
| delivery-and-publishing | Output profiles, final package assembly, credits, trailers/posters where requested, publishing metadata and platform variants | Delivery package, export manifest, publishing materials | Does not override rights checks or final QC |

The quality skills are distinct: humanization evaluates craft and genericness; production QC checks whether defined acceptance requirements have been met. They may exchange findings but must not duplicate each other's ownership.

## 9. Shared capabilities versus standalone skills

The following capabilities should initially be embedded in their owning skills:

| Capability | Owning skill |
|---|---|
| AI-slop and naturalism review | ai-slop-prevention-and-humanization |
| OCR and unwanted-text inspection | visual-continuity-and-artifact-inspection |
| Temporal text consistency | visual-continuity-and-artifact-inspection |
| TTS number/unit/acronym normalization | kokoro-tts-production |
| Pronunciation dictionary and runtime-specific phonemes | kokoro-tts-production |
| TTS listening and pronunciation QA | kokoro-tts-production |
| Pillow still-image operations | python-media-automation, with visual guidance from the visual skill |
| Shot cache and invalidation | render-cache-and-resource-optimization |
| Attribution generation | asset-rights-and-attribution |
| Subtitle timing and localization QA | subtitles-and-localization |

Do not split these capabilities into independent skills until evaluation shows that doing so improves clarity, reuse, or testability.

## 10. Skill handoff map

The default production order is:

1. film-production-orchestrator validates the brief and chooses the next task.
2. cinematic-storytelling develops and validates the story direction.
3. screenplay-writing creates the screenplay and scene breakdown.
4. directing-and-storyboarding and production-design-and-visual-bible prepare the visual plan.
5. cinematography turns dramatic intent into shot specifications.
6. asset-research-and-selection finds suitable footage, stills, and sound assets.
7. ai-media-production creates generated images/video only when an appropriate host-agent capability is available; otherwise the orchestrator uses researched media or another approved method.
8. asset-rights-and-attribution verifies third-party permissions and records provenance for all external assets.
9. kokoro-tts-production prepares speech and creates approved voice takes when dialogue is ready.
10. visual-continuity-and-artifact-inspection checks source/reference assets and produced shots.
11. python-media-automation, ffmpeg-video-engineering, and render-cache-and-resource-optimization produce and manage shot outputs.
12. film-editing assembles the story; sound-design-and-audio-post and subtitles-and-localization complete audio and text.
13. ai-slop-prevention-and-humanization reviews craft; production-quality-control runs acceptance checks.
14. delivery-and-publishing packages approved outputs.

This is a default dependency map, not a rigid requirement to invoke every skill for every film. The orchestrator may skip a skill when its output is not needed, but must record why a required check is not applicable.

## 11. Dependency rules and cycle prevention

- The orchestrator is the only owner of stage transitions.
- Specialist skills consume approved upstream artifacts and produce versioned outputs.
- A skill may request an upstream revision, but it must report the reason and affected artifact IDs to the orchestrator.
- A skill must not directly mutate another skill's canonical output.
- Cross-domain QC findings return to the skill that owns the defect for repair.
- Final QC runs after the candidate edit and delivery assets exist; a failed QC creates a repair loop, not a parallel production branch.
- No skill should require another skill to call it back directly. The orchestrator routes all handoffs.
- Keep dependency loops bounded: repair, revalidate, and return to the gate. If repeated repair fails, stop and request a user decision.

## 12. Implementation priority

Build in dependency order, not simply in the order shown in the catalog.

### Phase A — Control and story foundation
1. film-production-orchestrator
2. cinematic-storytelling
3. screenplay-writing
4. directing-and-storyboarding

### Phase B — Visual planning and integrity
5. production-design-and-visual-bible
6. cinematography
7. visual-continuity-and-artifact-inspection

### Phase C — Audio and assets
8. kokoro-tts-production
9. sound-design-and-audio-post
10. subtitles-and-localization
11. asset-research-and-selection
12. ai-media-production (optional; requires an available generation capability)
13. asset-rights-and-attribution

### Phase D — Engineering and finishing
14. python-media-automation
15. ffmpeg-video-engineering
16. render-cache-and-resource-optimization
17. film-editing

### Phase E — Quality and delivery
18. ai-slop-prevention-and-humanization
19. production-quality-control
20. delivery-and-publishing

This order may be adjusted after prototypes reveal real dependencies. Do not implement all skills at once. Each skill must pass its own review and relevant integration tests before the next dependent skill is treated as ready.

## 13. Evaluation and audit requirements

Before approving a catalog change:
- verify that each skill has one clear owner responsibility;
- check that no capability has conflicting owners;
- confirm that every production stage has the skills it needs;
- check that the dependency map has no direct circular calls;
- confirm that optional capabilities are not accidental hard dependencies;
- verify that the implementation order respects upstream requirements;
- update the skill standard or architecture if the catalog exposes a genuine contract gap.

Before approving an individual skill:
- apply the Skill Specification Standard;
- test its input/output contract;
- test at least one normal and one edge case;
- test its handoff to the next owning skill;
- check for duplicated or contradictory instructions;
- record the audit result and unresolved issues.

**Next design task:** define a compact evaluation project and test matrix to validate skill behavior and end-to-end handoffs before implementing the full catalog.

## 14. Current implementation status

The repository now contains all 20 skill entry points listed in this catalog. Each has a `SKILL.md`, a dedicated acceptance-test file, and a static design audit report.

- **Skill specifications:** 20 / 20 present.
- **Acceptance-test definitions:** 230 total across the current skill suites.
- **Static design audits:** 20 / 20 present.
- **Runtime execution:** pending.
- **Target VM performance benchmarks:** pending.
- **Skill approval status:** all remain `review` until runtime and integration evidence is recorded.

The presence of a skill file means its specification has been drafted. It does not mean the host agent has loaded it, that the tests have passed, or that any media tool has executed successfully.

The optional `ai-media-production` skill is not required for a complete production path. When generation is unavailable, the orchestrator must use a suitable researched asset, a practical lightweight production method, or request a revised shot plan.

