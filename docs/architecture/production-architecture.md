# CineForge Production Architecture

**Status:** Proposed architecture — design specification, not an implemented runtime.
**Scope:** One host AI agent equipped with specialist skills and lightweight local production tools.
**Decision rule:** Prefer the simplest architecture that preserves creative quality, traceability, and recoverability on a CPU-only machine with approximately 2 vCPU and 6 GB RAM.

## 1. Architectural objective

CineForge is a filmmaking skill system. It does not provide a separate autonomous AI-agent team, require external model APIs, or attempt to replace the host agent. The host agent supplies general reasoning; CineForge supplies filmmaking expertise, production procedures, decision criteria, and quality standards.

The system must be able to take a project from an initial idea to a reviewed film deliverable while:
- preserving the user's creative authority;
- keeping decisions and media provenance traceable;
- using local, lightweight tools for deterministic media work;
- avoiding unnecessary regeneration and rendering;
- identifying defects early enough to repair them cheaply;
- distinguishing creative judgment from objective technical validation.

## 2. High-level architecture

The architecture has five cooperating layers.

### A. Host-agent layer

The existing AI agent is the only reasoning agent. It:
- communicates with the user;
- interprets the creative brief;
- selects and invokes relevant skills;
- makes proposals and explains trade-offs;
- requests approval at defined milestones;
- interprets tool results and decides the next action.

CineForge must not assume that the host agent has a particular vendor, model, context window, or tool interface. Skills should be readable and portable wherever practical.

### B. Skill knowledge layer

Skills provide domain expertise and repeatable procedures. They are not independent agents or long-running services.

Skill groups:
- **Orchestration:** production planning, stage transitions, project state, approvals.
- **Story and direction:** development, screenplay, character, directing, storyboarding.
- **Visual craft:** cinematography, production design, visual continuity, text integrity.
- **Audio craft:** dialogue direction, TTS preparation, pronunciation, sound design, mixing.
- **Asset intelligence:** search, selection, provenance, license checks, attribution.
- **Engineering:** FFmpeg, Python automation, image processing, caching, validation.
- **Quality and delivery:** humanization, artifact inspection, final QC, exports, publishing package.

A skill should be loaded when relevant, not all at once. The orchestrator should pass only the context needed by the next skill and preserve a canonical project record outside conversational memory.

### C. Orchestration and project-state layer

The production orchestrator manages the film as a sequence of stages and review gates. It maintains:
- project brief and user decisions;
- current stage and approval state;
- screenplay and revision history;
- visual, character, location, and audio bibles;
- scene and shot records;
- asset manifest and license evidence;
- generated media and render versions;
- QC findings, waivers, and unresolved issues;
- delivery profile and export records.

The canonical project state should be stored locally in human-readable JSON files, with SQLite introduced only when querying or transaction needs justify it. Avoid maintaining competing copies of the same truth in prompts, JSON, and database rows.

### D. Local tool layer

Local tools perform deterministic or repeatable work:
- **FFmpeg/ffprobe:** media inspection, assembly, encoding, filtering, mixing, muxing, and technical metadata.
- **Python:** orchestration scripts, manifests, validation, scheduling, and automation.
- **Pillow:** lightweight still-image operations and thumbnails.
- **Tesseract OCR (optional):** sampled-frame text detection where useful and affordable.
- **Kokoro TTS:** speech synthesis, subject to a pinned and tested runtime.
- **SQLite/JSON:** project state, asset records, and render manifests.

No local generative image/video model is a required dependency. No GPU is assumed. Three.js, Blender, WebGL, browser rendering, and heavyweight real-time 3D are outside the foundational architecture.

### E. Media and delivery layer

This layer contains source assets, generated assets, intermediate shot outputs, audio stems, subtitles, previews, and final exports. Every file should have a stable project-relative identity and enough metadata to identify its source, version, intended use, and validation status.

## 3. Production lifecycle and gates

The default lifecycle is sequential. A project may revisit an earlier stage, but later stages must not silently overwrite approved work.

| Stage | Main work | Exit condition |
|---|---|---|
| 0. Brief | Intent, genre, audience, language, format, constraints | User brief is clear enough to develop |
| 1. Development | Premise, theme, conflict, characters, ending | User approves the story direction |
| 2. Screenplay | Synopsis, treatment, scenes, dialogue, revisions | Script version is approved |
| 3. Pre-production | Visual bible, character/location bible, storyboard, shot list, audio plan | Production plan is approved |
| 4. Assets | Research, licensing, creation, voice and sound assets | Required assets are available and rights are recorded |
| 5. Shot production | Build individual shots and review continuity | Required shots pass shot-level checks |
| 6. Edit and post | Sequence, transitions, grade, sound, titles, subtitles | Rough/fine cut passes creative review |
| 7. Final QC | Narrative, visual, text, audio, sync, licensing, technical checks | Blocking issues are resolved or explicitly waived |
| 8. Delivery | Master, aspect-ratio variants, trailer/poster and publishing materials | Export is validated and packaged |

### Approval policy

The agent may autonomously perform reversible, low-risk work within an approved brief. It must seek user approval at minimum for:
- story direction and major screenplay changes;
- visual direction and major character design decisions;
- the production plan before expensive asset generation or shot production;
- major changes to an approved edit;
- final delivery.

The user can request a revision, replace an asset, regenerate a shot, pause, or stop. Approval of one milestone does not grant blanket approval for unrelated creative changes.

### Revision and invalidation

When an upstream decision changes, the orchestrator must identify affected downstream artifacts. For example, changing a character's appearance may invalidate character references and shots containing that character, but should not invalidate unrelated ambience or approved dialogue recordings. Rebuild only affected dependencies.

## 4. Core orchestration rules

1. Start with the brief; do not generate media before the creative direction is sufficiently stable.
2. Use the smallest relevant set of skills for each task.
3. Treat approved project documents and manifests as canonical, not conversational recollection.
4. Give every major artifact a version and status: draft, review, approved, rejected, superseded.
5. Keep creative decisions separate from tool execution results.
6. Record why a shot or asset was selected, rejected, repaired, or replaced.
7. Do not claim a tool succeeded unless its result or output file has been checked.
8. Do not silently waive a blocking QC issue. A user-approved exception must be recorded with its reason.
9. Preserve the original source when creating repaired or transformed media.
10. Prefer deterministic local operations when they can achieve the intended result.

## 5. Canonical project artifacts

The exact schemas will be specified in a later design document. The architecture requires these logical records:

- **Project brief:** creative intent, constraints, language, target audience, output profiles.
- **Creative bible:** genre rules, tone, visual language, themes, references, approved decisions.
- **Character and location bibles:** identity, appearance, behavior, continuity constraints.
- **Screenplay:** versioned scenes, dialogue, action, and revision notes.
- **Shot list/storyboard:** scene and shot IDs, purpose, framing, movement, duration, subjects, required assets, audio, and status.
- **Asset manifest:** asset ID, local path, source, creator, license, access date, attribution, modifications, and allowed use.
- **Audio manifest:** voice identity, source text, normalized TTS text, pronunciation entries, generated takes, and approval.
- **Render manifest:** inputs, tool/version, parameters, output path, checksum where practical, and validation result.
- **QC report:** finding ID, severity, timecode/region, evidence, recommended repair, resolution, and waiver if any.

Use stable IDs for scenes, shots, assets, and findings. Filenames alone are not reliable identities.

## 6. Media production and rendering strategy

### Shot-based production

A film is assembled from individually identifiable shots. Each shot should have:
- a stable shot ID;
- an approved visual and dramatic intention;
- declared source assets and dependencies;
- target duration and frame properties;
- audio requirements;
- a reviewable preview;
- QC status.

Render and cache one shot at a time. Do not render all frames through Python or keep an entire film's frames in memory. FFmpeg should do the actual media processing.

### Cache and invalidation

A cached output is reusable only when its relevant inputs and parameters have not changed. Cache identity should include source asset versions, filter/processing parameters, tool versions where they affect output, and the shot specification revision. A changed input invalidates only dependent outputs.

### Resource policy

- No parallel heavy render jobs by default.
- Limit concurrent processes and avoid unbounded queues.
- Prefer streaming media between FFmpeg stages where practical.
- Use proxies and low-resolution previews for review.
- Render final-resolution shots only after the relevant decisions are approved.
- Measure actual render speed and memory use on the target VM before promising production times.
- Treat OCR, audio analysis, and other inspections as sampled or optional jobs until benchmarked.

## 7. Creative quality and defect prevention

Quality is continuous, not a single final pass.

### Humanization / AI-slop prevention

Review specificity, story logic, character motivation, dialogue subtext, scene purpose, visual intention, shot repetition, pacing, and sound choices. The goal is deliberate craft, not forced photorealism or a generic notion of realism.

### Visual integrity

Inspect anatomy and shape stability, object permanence, perspective, lighting, shadows, reflections, motion, and continuity. Flag suspicious defects with shot IDs and timecodes.

### Text integrity

Inspect generated media for accidental lettering, long text streaks, gibberish, fake subtitles, and unintended logos. Use OCR on sampled frames only as an aid. Classify detections against shot context; never delete all detected text automatically. Important readable text should generally be composited as controlled post-production graphics.

### Speech and audio integrity

Maintain three distinct text representations: `script_text` preserves the screenplay as authored; `subtitle_text` preserves the intended written form shown to viewers; `tts_text` contains pronunciation-friendly text sent to synthesis. For example, `10x` may remain `10x` in `script_text` and `subtitle_text`, while `tts_text` becomes `ten times` when context confirms a multiplier. Normalize numbers, dates, units, multipliers, abbreviations, acronyms, names, and technical terms contextually—never by blind global replacement. Maintain a project pronunciation lexicon for names, locations, invented words, foreign terms, and recurring vocabulary. Pin and test the exact Kokoro runtime before relying on phoneme or dictionary features. Generate and listen to short pronunciation samples before long synthesis runs. Verify dialogue clarity, clipping, levels, ambience, sound effects, music, and synchronization.

### Rights integrity

No external asset is considered cleared solely because it is downloadable or appears in a search result. Record and verify its license and required attribution against the intended distribution and monetization.

## 8. Output profiles

The system targets:
- landscape 16:9 at 1920×1080;
- portrait 9:16 at 1080×1920, intentionally recomposed rather than blindly center-cropped;
- 24 fps as the default target.

Short-form means less than 180 seconds; long-form means more than 180 seconds. A project whose intended duration is exactly 180 seconds must explicitly select its profile rather than being silently classified.

Short and long profiles must be separate configuration profiles. Profile-specific decisions must not leak into the other profile.

## 9. Error handling and recovery

Every tool operation should have a clear expected input, output, and failure path.

- Missing or invalid source: stop the affected task and report the exact missing dependency.
- Unsupported codec or corrupt media: inspect with ffprobe, attempt a safe transcode only when appropriate, and preserve the source.
- TTS pronunciation defect: correct normalization or lexicon, synthesize a short test, then replace only affected dialogue.
- Visual artifact: isolate the affected shot, attempt a local repair or source replacement, and re-run relevant QC.
- Render interruption: retain completed shots and resume from the last valid checkpoint.
- License uncertainty: quarantine the asset from final delivery until resolved.
- Failed validation: do not mark the artifact approved.

Errors should be actionable and localized. A failure in one shot should not force a full-film rerender unless dependencies make that unavoidable.

## 10. Security, privacy, and portability

- Never store API keys, passwords, or private credentials in project files or skill content.
- Do not upload private scripts, assets, or project data to external services without user authorization.
- Optional external integrations must be opt-in and clearly identified.
- Keep the core skill system usable without a specific cloud provider.
- Record tool and runtime versions for reproducibility.

## 11. Explicit non-goals for the foundational system

The initial architecture does not require:
- a team of separate AI agents;
- paid model APIs;
- cloud rendering;
- local image/video generation models;
- GPU acceleration;
- a real-time 3D scene engine;
- fully automatic creative decisions without user review;
- guaranteed human-level quality or perfect automatic artifact detection.

These may be explored later as optional extensions only when they solve a demonstrated problem.

## 12. Acceptance criteria for this architecture

The architecture is ready to guide implementation when:
- the host agent remains the sole reasoning agent;
- skill responsibilities and stage ownership are unambiguous;
- approved decisions and project state have a canonical home;
- upstream revisions invalidate only affected outputs;
- each production stage has an observable exit condition;
- users retain approval and revision control;
- media provenance and rights can be audited;
- rendering can resume without rebuilding unaffected shots;
- CPU/RAM constraints are treated as measured limits;
- quality checks cover narrative, visual, text, audio, synchronization, licensing, and export integrity;
- no foundational dependency contradicts the CPU-only, lightweight requirement.

**Next design document:** skill specification and interface contract — required sections, inputs, outputs, invocation rules, context limits, and evaluation criteria.
