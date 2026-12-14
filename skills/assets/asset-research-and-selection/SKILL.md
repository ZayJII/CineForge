---
name: asset-research-and-selection
version: 0.1.0
status: review
category: assets
summary: Finds and evaluates stock footage, images, music, sound effects, and other media candidates for creative fit, technical suitability, provenance, and production practicality.
triggers:
  - sourcing footage, still images, music, sound effects, or other media
  - comparing candidate assets for a scene or shot
  - finding free or low-cost commercial-use media
  - replacing an unavailable or unsuitable source asset
excludes:
  - declaring legal clearance or interpreting license compatibility as final
  - generating AI media
  - editing, rendering, or repairing final assets
---

# Asset Research and Selection

## 1. Purpose and boundaries

Find the best practical media candidate for a specific dramatic purpose. Selection balances creative fit, technical quality, source reliability, availability, and downstream production cost. A downloadable asset is not automatically a legally usable asset.

### Owns
- search strategy and source discovery;
- candidate comparison for story, composition, motion, quality, duration, and technical fit;
- source metadata and provenance collection;
- recommendations for shot/scene matching and replacement candidates.

### Does not own
- license verification, legal clearance, or final attribution requirements;
- AI image/video generation;
- final compositing, color grading, or edit decisions.

## 2. When to use

Use when a shot or scene needs stock footage, stills, music, sound effects, fonts, or other third-party media, or when an existing asset needs replacement.

## 3. Required context and inputs

Required: `project_id`, `task_id`, intended scene/shot/cue IDs, creative purpose, approved visual/audio direction, and `user_intent`.

Optional: output aspect ratio, target resolution/FPS, duration, motion requirements, language, budget, preferred sources, resource constraints, existing assets, and previous findings.

If the shot purpose or rights requirements are unclear, return a shortlist with assumptions rather than declaring a final selection.

## 4. Knowledge base

### 4.1 Search from the shot's purpose

Describe the desired event, subject, environment, framing, movement, mood, and usable duration. Search with concrete visual terms, not only genre words. A "scary hallway" search may return generic results; "empty institutional corridor, static wide frame, flickering practical light, no visible people" is more actionable.

### 4.2 Creative fit

Evaluate:
- subject and action relevance;
- composition and available crop;
- camera angle and movement;
- lighting, palette, weather, and atmosphere;
- emotional tone and genre;
- continuity with character/location references;
- whether the asset contains unwanted text, logos, or visual defects.

A technically beautiful clip may still be wrong for the scene.

### 4.3 Technical fit

Check as available:
- resolution and aspect ratio;
- frame rate and duration;
- codec/container and audio streams;
- camera movement and motion blur;
- focus, exposure, compression, noise, and stability;
- whether the crop can support the target format;
- whether slow motion or speed changes would create artifacts;
- file size and processing cost.

Do not assume a source's advertised resolution means it is high quality. Inspect the actual file when possible.

### 4.4 Source discovery

Potential free sources include provider libraries such as Pexels, Pixabay, and Mixkit, as well as public-domain archives and creator-provided assets. Their terms differ and may change. Treat each item independently: record the source page and route permissions to asset-rights-and-attribution.

Do not use arbitrary YouTube/social media downloads as free stock. Do not assume a search result snippet accurately describes the license.

### 4.5 Search and shortlist discipline

Use several targeted queries when the first results are weak. Prefer a small shortlist with clear trade-offs over a large undifferentiated list. Record rejected candidates when they reveal useful constraints (e.g. wrong angle, embedded logo, too much motion).

### 4.6 Rights-aware selection without legal clearance

Selection may identify likely licensing friction:
- visible logos or brands;
- identifiable people/property;
- embedded music or text;
- unclear creator/source;
- attribution or modification restrictions.

This skill flags these issues but does not make the final rights decision. Unverified assets remain unapproved for commercial delivery.

### 4.7 Mixed-media matching

When combining stock with generated stills/video or graphics, compare visual hierarchy, palette, contrast, grain, motion cadence, and camera language. Do not reject a candidate solely because its source medium differs; assess whether the visual bible can integrate it.

## 5. Workflow

1. Read the approved shot/cue brief and visual/audio references.
2. Convert the dramatic purpose into searchable visual/audio requirements.
3. Search approved or reputable sources using focused queries.
4. Collect candidate source pages and available technical metadata.
5. Inspect preview/full media when possible; do not rely only on thumbnails.
6. Compare creative fit and technical suitability.
7. Flag text, logos, people, property, embedded audio, and other rights-sensitive elements.
8. Create a ranked shortlist with reasons and limitations.
9. Send the preferred candidate and source evidence to asset-rights-and-attribution.
10. Record the selected asset only after rights review and required approval.
11. Store a local copy/checksum only when an actual download tool is available and use is permitted.
12. Link the approved asset to the relevant shot/cue and preserve source provenance.

## 6. Decision rules

- If a candidate matches the subject but not the shot's composition, check whether a crop/reframe preserves the dramatic purpose.
- If a clip has excessive camera motion, prefer a more stable candidate for a restrained scene.
- If quality is insufficient for 1080p, use only as a deliberate texture/insert or reject it.
- If the clip has a logo or watermark, flag it and route rights/visual review; do not assume it can be removed.
- If license/source details are missing, label rights unverified and do not call it cleared.
- If an asset includes embedded audio that cannot be separated cleanly, evaluate whether the audio is useful or contaminating.
- If no suitable stock exists, offer an optional generated-media brief only if generation capability is available, or redesign the shot.
- If an asset's visual style conflicts with the bible, compare correction cost with finding a better source.
- If source terms change or the source page disappears, reverify before delivery.
- If a user requires free commercial use, search specifically for that requirement but still send each item for rights verification.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Each candidate record should include:
- candidate/asset ID and source title;
- source/provider and source page URL;
- creator/rights holder if available;
- media type and preview/download availability;
- duration, resolution, aspect ratio, FPS, codec/audio details when known;
- visual/audio fit and shot/cue match;
- crop/motion/quality limitations;
- visible people, logos, text, or embedded content;
- rights verification status (initially unverified unless reviewed by the rights skill);
- reason selected or rejected;
- next owner: asset-rights-and-attribution.

Do not claim an asset has been downloaded unless a tool confirms the file exists.

## 8. Quality standards

**Pass:** candidate matches the dramatic purpose; technical properties are inspected or clearly marked unknown; source page is recorded; rights questions are flagged; trade-offs are explicit.

**Warning:** preview-only assessment, incomplete metadata, moderate crop/motion issue, or uncertain source availability.

**Blocker:** source cannot be identified; asset is clearly unusable; candidate contains unresolvable contamination; no suitable alternative exists for a required shot.

## 9. Failure handling and recovery

- **Weak search results:** refine subject/action/framing terms and search alternate approved sources.
- **Preview mismatch:** inspect full media before selection.
- **Wrong aspect ratio:** test a crop/reframe; reject if important content is lost.
- **Low resolution or high compression:** reserve for low-detail inserts or replace.
- **Embedded logo/text:** flag for visual and rights review; do not assume removal is permitted.
- **Unclear source:** keep unverified and search for traceable alternatives.
- **Unavailable download:** record source URL and mark local acquisition blocked.
- **Style mismatch:** ask visual bible skill for integration options or find a closer source.
- **Rights rejection:** quarantine candidate and return to research for replacement.

## 10. Examples

### Example — Find an empty corridor shot

**Shot need:** a slow, unsettling establishing view of an empty archive corridor, landscape, no visible people, enough duration for a held shot.

**Shortlist criteria:**
- stable or very slow camera movement;
- clear corridor geometry and vanishing point;
- no prominent logos/signage that conflict with the story;
- sufficient resolution for 1080p output;
- neutral lighting that can be matched to the visual bible;
- traceable source page and creator.

A candidate that is free to download is not yet approved for commercial use. The rights skill must verify the actual terms.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Provider terms change; verify current source terms at the item level in the rights workflow. This skill does not give legal clearance.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for source traceability, creative/technical fit, shortlist quality, rights routing, and download honesty.

## 13. Definition of done

Promote to `approved` only when candidates are traceable and comparable, rights ownership is clearly separated, and acceptance cases pass with evidence.
