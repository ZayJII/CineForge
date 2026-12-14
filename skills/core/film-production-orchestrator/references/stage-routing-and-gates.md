# Stage Routing and Production Gates

This reference is loaded only when the current task requires stage selection, stage readiness, specialist routing, or a production-profile decision. The orchestrator entry point remains authoritative for the non-negotiable control rules.

## Canonical lifecycle

Stage identifiers are stable. Do not renumber them casually.

| Stage | Name | Purpose | Typical specialist skills |
|---|---|---|---|
| 0 | Brief | Capture request, audience, format, language, duration, constraints | Orchestrator |
| 1 | Development | Premise, conflict, characters, story arc, ending | cinematic-storytelling |
| 2 | Screenplay | Screenplay, dialogue, scene breakdown | screenplay-writing |
| 3 | Pre-production | Visual bible, character/location references, storyboard, shot/audio plans | directing-and-storyboarding, production-design-and-visual-bible, cinematography |
| 4 | Asset acquisition and creation | Research/prepare media, verify rights, prepare speech/audio | asset-research-and-selection, ai-media-production (optional), asset-rights-and-attribution, kokoro-tts-production |
| 5 | Shot production | Create, inspect, revise, render shots | visual-continuity-and-artifact-inspection, python-media-automation, ffmpeg-video-engineering, render-cache-and-resource-optimization |
| 6 | Editing and post-production | Edit, sound, subtitles, color/finishing, review cut | film-editing, sound-design-and-audio-post, subtitles-and-localization, ffmpeg-video-engineering |
| 7 | Final quality control | Validate actual candidate export across creative, legal, visual, audio, subtitle, technical criteria | production-quality-control and relevant specialists |
| 8 | Delivery | Package approved masters, variants, subtitles, credits, manifest | delivery-and-publishing |

This lifecycle is the default, not a requirement to invoke every skill. Skip a skill only when its work is genuinely not applicable and record why. Optional generation is never a mandatory dependency.

## Stage entry and exit gates

### Stage 0 — Brief
Capture the core request, film type/genre, language/audience, platform/distribution intent, duration/aspect ratio, resource constraints, and available tools when known. Suggestions must remain distinct from user decisions.

Exit only when a brief record exists, known constraints are recorded, unknown choices are identified, and the user agrees development may begin.

### Stage 1 — Development
Expected outputs: premise/logline, synopsis or treatment appropriate to scope, theme/conflict/stakes, character motivations/arcs, and proposed ending/payoff.

Exit only when story logic is coherent enough to write, genre/tone and major choices are recorded, and the user approves story direction. Do not begin full screenplay production while premise or ending remains materially undecided unless exploratory drafting was requested.

### Stage 2 — Screenplay
Expected outputs: versioned screenplay, scene breakdown, character/dialogue references, unresolved questions, and revision notes.

Exit only when required beats/scenes are present, action and cause/effect are understandable, dialogue has been reviewed for voice/subtext/exposition, and the user approves the exact screenplay version. A later approved revision creates a new version and triggers targeted downstream invalidation.

### Stage 3 — Pre-production
Expected outputs: visual bible, character/location bibles, storyboard or shot list, shot-level requirements, audio/subtitle plan, and asset plan.

Exit only when required scenes have practical shot plans, references are approved or clearly pending, asset/audio needs are identified, format/profile choices are explicit, and the user approves the plan before expensive production.

### Stage 4 — Asset acquisition and creation
Expected outputs: asset manifest with provenance/rights status, approved source/generated assets, pronunciation lexicon and TTS preparation when needed, and missing/rejected asset list.

Exit only when every intended asset has source and rights status, commercial-use assets have verified compatible permissions, required assets exist or have an approved fallback, and critical visual/text defects have been inspected.

### Stage 5 — Shot production
Expected outputs: previews/renders, shot QC findings, source/dependency links, render records, approved shot outputs.

Exit only when every required shot has an output or approved omission, visual intent/continuity pass, blocking visual/text defects are repaired or replaced, required audio is linked, and previews are reviewed before final-resolution rendering where practical. Render one shot at a time by default and reuse valid cache.

### Stage 6 — Editing and post-production
Expected outputs: ordered edit, dialogue/ambience/music/effects mix, subtitle files/graphics, controlled titles/text overlays, review export, candidate master.

Exit only after story clarity/pacing, audio intelligibility/balance, subtitle timing/readability, and relevant sound/action synchronization are reviewed, and the user approves the creative cut before final QC.

### Stage 7 — Final quality control
Check narrative clarity/continuity/pacing; visual and temporal artifacts; unwanted text/gibberish/logos/subtitle contamination; Kokoro pronunciation/performance; clipping/loudness/balance/sync; subtitle timing/spelling/line breaks/language; rights/attribution/restrictions; resolution/aspect ratio/frame rate/codecs/pixel format/file integrity.

Exit only with no unresolved blockers, major issues repaired or explicitly accepted where policy allows, technical validation passed, attribution/delivery records complete, and a QC report linked to the candidate master. Never lower severity merely to pass. Uncertain automated detections require review.

### Stage 8 — Delivery
Expected outputs: approved master/variants, subtitle/language files, credits/attribution, final QC report, delivery manifest, optional publishing materials.

Exit only when requested files exist and open, technical properties match profiles, manifest identifies exact approved versions, rights/attribution pass, and limitations/exceptions are disclosed. Only then may project status become completed.

## Specialist routing map

Choose the owning specialist; add supporting skills only when the task genuinely crosses domains.

| User task | Owning skill |
|---|---|
| Premise, theme, conflict, motivation, story structure | cinematic-storytelling |
| Scene/action/dialogue/page structure | screenplay-writing |
| Blocking, storyboard, performance intention, shot purpose | directing-and-storyboarding |
| Framing, camera angle/movement, lighting language | cinematography |
| Palette, wardrobe, props, environment, style consistency | production-design-and-visual-bible |
| Visual drift, malformed imagery, unwanted/gibberish text, temporal artifacts | visual-continuity-and-artifact-inspection |
| Stock media discovery/suitability | asset-research-and-selection |
| Permissions, license, credits | asset-rights-and-attribution |
| Generated media, only if a real host capability exists | ai-media-production |
| Pronunciation, Kokoro normalization, voice identity, speech takes | kokoro-tts-production |
| Ambience, foley, SFX, music, dialogue mix, audio sync | sound-design-and-audio-post |
| Subtitle timing, line breaks, language, localization | subtitles-and-localization |
| Edit structure and pacing | film-editing |
| Project files/JSON/orchestration helpers | python-media-automation |
| Filters, encoding, muxing, probing | ffmpeg-video-engineering |
| Cache keys, dependency invalidation, resource profiles | render-cache-and-resource-optimization |
| Cross-domain acceptance and severity | production-quality-control |
| Craft naturalism, genericness, repetitive dialogue, AI-slop | ai-slop-prevention-and-humanization |
| Final package and publishing materials | delivery-and-publishing |

If a skill is absent or unavailable, say so. Use general reasoning only when safe, label it provisional, and never claim the missing skill ran. Specialists do not invoke or control one another; all handoffs return through the orchestrator.

## Profile and creative guardrails

- SHORT means duration below 180 seconds; LONG means above 180 seconds. Exactly 180 seconds requires an explicit project rule or user choice.
- Use separate SHORT and LONG configuration profiles; profile-specific decisions must not leak between them.
- Mixed footage, generated media, illustrations, and motion graphics require a visual bible explaining how they coexist. Preserve intentional stylistic differences while maintaining coherent palette, contrast, texture, framing, and transitions.
- Portrait is a separate composition target. Do not silently center-crop landscape output; require intentional reframing or an explicitly approved exception.
- Humanization improves specificity, emotional credibility, dialogue cadence, subtext, purposeful silence, visual storytelling, and pacing. Do not force horror, fantasy, animation, or other stylized work into generic realism.
- Never auto-delete all OCR-detected text. Distinguish intentional signage/letters/props/titles from accidental gibberish, fake subtitles, unstable glyphs, and unwanted logos. Uncertain detections require review; important readable text is generally safer as controlled post-production overlays.
