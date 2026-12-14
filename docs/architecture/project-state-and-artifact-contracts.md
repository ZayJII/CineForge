# CineForge Project State and Artifact Contracts

**Status:** Proposed data contract — logical model for project records and media artifacts.
**Purpose:** Keep production state, approvals, asset provenance, dependencies, and QC findings consistent across skills and resumable between sessions.
**Depends on:** [Production Architecture](../architecture/production-architecture.md) and [Skill Specification Standard](../standards/skill-specification-standard.md).

## 1. Design goals

The project-state model must:
- give every project and production artifact a stable identity;
- preserve user-approved decisions and their history;
- let the host agent resume work without relying on chat history;
- connect each shot to its script, visual plan, assets, audio, renders, and QC;
- record asset origin and license evidence;
- identify which outputs become stale when an upstream input changes;
- remain readable and manageable on a small CPU-only machine.

This document defines logical records and invariants. It does not require a database server or a particular programming framework.

## 2. Storage strategy

Start with a project directory containing human-readable JSON records and media files. Use SQLite only when the project demonstrates a real need for indexed queries, transactional updates, or efficient cross-record reporting.

Recommended layout:

    project/
      project.json
      decisions/
        decisions.json
      story/
        screenplay.json
        characters.json
        locations.json
      production/
        scenes.json
        shots.json
        visual-bible.json
        audio-plan.json
      assets/
        assets.json
        source/
        generated/
        approved/
      audio/
        dialogue/
        music/
        sfx/
        subtitles/
        audio-manifest.json
      renders/
        previews/
        shots/
        sequences/
        masters/
        render-manifest.json
      qc/
        reports/
        findings.json
      delivery/
        package.json

The layout is a convention, not a requirement to create every directory at project initialization. Create directories when the project needs them. Keep source assets, generated intermediates, approved assets, and final deliverables distinguishable.

## 3. Common record rules

All records should follow these rules:

- Use stable IDs such as prj_..., scn_..., sht_..., ast_..., rnd_..., and qcf_.... IDs must not depend on filenames or list positions.
- Store paths relative to the project root, using forward slashes. Do not store machine-specific absolute paths as canonical references.
- Include a schema version in each top-level record or document.
- Use ISO 8601 timestamps with timezone information for created/updated times.
- Keep language and locale explicit where relevant.
- Preserve original source text and source files; create new versions rather than silently overwriting approved material.
- Use explicit null or omit optional fields consistently; do not overload empty strings to mean unknown, not applicable, and not yet decided.
- Record provenance for externally sourced or generated content.
- Never store secrets, passwords, API keys, or private credentials in project records.
- Avoid duplicating mutable facts across multiple files. Link to the canonical record by ID.

### Common lifecycle states

Use a small shared vocabulary where applicable:

- draft: created but not ready for review;
- review: awaiting human or designated quality review;
- approved: accepted for the stated purpose;
- rejected: reviewed and not accepted;
- superseded: replaced by a newer version;
- blocked: cannot proceed because a dependency or decision is missing;
- failed: an attempted operation did not complete successfully.

Do not treat approved as universal. An asset can be approved for a specific scene or purpose but not necessarily for every use or distribution.

## 4. Project record

The project record is the root index and should contain:

- schema version;
- project ID and title;
- creation and last-update timestamps;
- project status;
- creative brief summary;
- genre, tone, language, audience, and intended distribution;
- selected duration profile and output profiles;
- resource constraints;
- links to canonical record files;
- current production stage;
- pending approvals and blocking issues.

The project record should be an index, not a copy of every screenplay, shot, asset, or QC finding.

## 5. Decision and approval records

Creative decisions must be traceable. Each decision record should include:

- decision ID;
- subject and scope;
- options considered where useful;
- selected decision;
- rationale;
- source of authority: user instruction, approved brief, or agent recommendation;
- status;
- timestamp;
- affected artifact IDs;
- superseded decision ID, if applicable.

A user-approved decision must not be overwritten by a later agent recommendation. A change creates a new decision record and identifies the earlier decision it supersedes.

Approval should be scoped. For example, approving a character reference image does not automatically approve every generated shot containing that character.

## 6. Story and scene records

A screenplay record should identify:
- screenplay ID and version;
- language;
- status;
- scene order;
- scene IDs;
- dialogue and action text;
- revision history or a reference to versioned source files.

Each scene record should identify:
- scene ID and screenplay version;
- scene heading or location/time context;
- dramatic purpose;
- characters present;
- story events and continuity requirements;
- linked shot IDs;
- status and review notes.

Do not duplicate the complete screenplay in every scene or shot record. Use stable scene IDs and references.

## 7. Character, location, and visual bible records

Character records should capture only details needed for continuity and production, such as:
- character ID and canonical name;
- narrative role;
- approved visual reference IDs;
- stable appearance traits;
- wardrobe and carried-prop constraints;
- voice identity and pronunciation entries where applicable;
- allowed changes across the story;
- status and approval history.

Location records should identify:
- location ID and canonical name;
- spatial layout and visual anchors;
- time-of-day and lighting variants;
- recurring props and environmental details;
- approved reference assets;
- continuity constraints.

The visual bible should hold project-wide style decisions: palette, contrast, texture, framing principles, aspect-ratio treatment, and rules for blending footage, generated imagery, illustration, and graphics. It should not force every scene to look identical when the story requires a deliberate change.

## 8. Shot record

A shot is the primary unit of production, review, caching, and repair. Each shot record should include:

- shot ID and scene ID;
- screenplay and visual-bible versions used;
- shot order within the scene;
- dramatic purpose;
- shot size, angle, composition, and movement intent;
- subjects and required character/location references;
- foreground/background and continuity requirements;
- target duration and output properties;
- required visual, audio, and text elements;
- source asset IDs and dependency IDs;
- generation or assembly instructions;
- approval state;
- preview and final render IDs;
- QC finding IDs.

A shot must not be marked ready for final rendering while required creative references or critical assets remain unresolved.

## 9. Asset record and rights provenance

Every acquired or generated asset should have an asset record.

Required logical fields:
- asset ID;
- asset type: footage, image, graphic, music, sound effect, voice, font, or other;
- local project-relative path;
- origin: user-provided, original, generated, or third-party;
- source URL or provider/reference where applicable;
- creator or rights holder when known;
- license name and source evidence;
- rights status: unverified, verified, restricted, or rejected;
- verification date and evidence location, when checked;
- access/acquisition date;
- attribution text or requirements;
- commercial-use and modification permissions as verified;
- restrictions and territory/term notes when applicable;
- intended use and linked shot IDs;
- checksum where practical;
- status and review findings.

License fields must distinguish verified facts from unknown values. The rights status describes the result of a documented review, not an assumption based on a platform name or download button. Unknown or unverified rights are not permission. Assets with unverified, restricted, or rejected rights must be excluded from final commercial delivery unless the restriction is resolved and the record is updated with evidence.

For generated assets, record the generating tool or model when known, relevant prompt/reference provenance where appropriate, generation date, and any usage terms that apply. Do not claim a generated asset is copyright-free merely because it was AI-generated.

## 10. Audio and speech records

Audio records should identify:
- audio asset ID and type;
- linked scene/shot/dialogue cue IDs;
- source voice or library;
- voice identity and performance direction;
- language and locale;
- sample rate, channel layout, duration, and format where available;
- source text and normalized speech text references;
- pronunciation lexicon version;
- synthesis/runtime version when applicable;
- take/version and approval state.

For dialogue, keep three distinct representations:
- script_text: the screenplay's authored wording;
- subtitle_text: the wording and typography intended for viewers;
- tts_text: context-normalized text supplied to Kokoro.

Example: when 10x is a multiplier, subtitles may show 10x while TTS receives "ten times". The normalization decision must be recorded when ambiguity exists. Do not apply a global substitution without context.

Pronunciation entries should include the written form, intended spoken form or phoneme representation if supported, language/locale, notes about ambiguity, and the test status for the selected Kokoro runtime.

## 11. Render record and cache identity

Each render attempt should create a new render record containing:
- render ID;
- target shot/sequence/master ID;
- input artifact IDs and their versions;
- processing parameters;
- FFmpeg and relevant tool versions;
- target resolution, frame rate, codec, pixel format, and audio settings;
- start/end timestamps and outcome;
- output path and file size;
- checksum where practical;
- ffprobe validation summary;
- QC status and related finding IDs.

A cache key should be derived from the complete set of relevant inputs and processing parameters, not from the output filename alone. At minimum, include:
- shot specification revision;
- source asset identities and versions;
- relevant visual/audio processing parameters;
- output profile;
- tool versions when they can affect output.

If any relevant input changes, mark the old render as stale. Never silently present a stale cached output as the current approved render.

## 12. Dependency and invalidation model

Represent dependencies explicitly enough to answer: "If this changes, what must be reviewed or rebuilt?"

Examples:
- A screenplay dialogue revision may invalidate the affected TTS line, subtitle cue, audio mix, and shots whose timing depends on that line.
- A character reference revision may invalidate only shots that use that character reference, plus their composites and final sequences.
- A music replacement may invalidate the audio mix and final master, but not the source video shots.
- A title-card wording change may invalidate the title graphic and downstream sequence/master, but not unrelated footage.

Use targeted invalidation. Do not rerender the whole film unless the changed dependency truly affects the whole film.

## 13. QC finding record

Each finding should include:
- finding ID;
- severity: blocker, major, minor, or note;
- category: narrative, visual, text, continuity, audio, synchronization, subtitle, licensing, or technical;
- affected artifact IDs;
- timecode or image region where applicable;
- concise description and evidence;
- confidence or uncertainty where detection is automated;
- recommended repair;
- assigned status;
- resolution notes and verification result;
- explicit waiver and approver, if a non-blocking issue is accepted.

Automated OCR or artifact detectors must report uncertainty. They should not silently delete or modify content. A blocker cannot be cleared by changing its status alone; it requires a verified repair or an explicitly authorized exception where policy allows one.

## 14. Delivery package record

A delivery package should identify:
- package ID and project version;
- included master and alternate exports;
- output profile for each file;
- subtitles and language variants;
- poster, trailer, and publishing metadata when included;
- asset credits and attribution statements;
- final QC report;
- known limitations or approved exceptions;
- package creation date and validation status.

The package must not be marked ready while required exports are missing, technical validation fails, or asset rights/attribution remain unresolved.

## 15. Data integrity and recovery

- Write updates atomically where the runtime permits: write a temporary file, validate it, then replace the current record.
- Keep version history or backups for approved records.
- Validate JSON syntax and required fields before accepting an update.
- Detect dangling IDs and missing file paths during project audits.
- Never infer a missing file's contents from its filename.
- If a record is corrupt, preserve the original and recover from the latest valid version or backup.
- If two records disagree, do not guess which is authoritative; use the ownership rules in this contract and surface the conflict.
- Do not delete source media when replacing a derived or approved version.

## 16. Lightweight implementation guidance

The initial implementation should remain simple:
- JSON files for canonical records;
- project-relative media paths;
- stable IDs;
- checksums only where useful;
- SQLite deferred until a demonstrated need;
- no background database service;
- no requirement to load every record into memory at once.

For large projects, load only records relevant to the current scene, shot, asset, or QC task. Media should remain on disk and be processed incrementally by FFmpeg.

## 17. Acceptance checklist

A project-state implementation conforms to this contract when:
- every project and artifact has a stable ID;
- approved decisions and superseded decisions remain traceable;
- scene and shot records link to the correct screenplay and references;
- all external assets have a provenance and rights status;
- screenplay, subtitle, and TTS text are kept separate;
- render records capture inputs and parameters sufficiently for cache validation;
- changes invalidate only affected downstream outputs;
- QC findings include evidence, severity, and resolution;
- final delivery can be traced to approved assets and a final QC report;
- project state can be resumed without depending on chat history;
- storage and processing remain practical within the target CPU/RAM budget.

**Next design task:** define the orchestrator's stage-transition rules and handoff protocol using these records.
