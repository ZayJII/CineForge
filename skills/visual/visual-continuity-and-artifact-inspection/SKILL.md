---
name: visual-continuity-and-artifact-inspection
version: 0.1.0
status: review
category: visual
summary: Inspects film assets and shots for visual continuity, temporal defects, unwanted text, gibberish glyphs, accidental logos, and image/video artifacts while preserving intentional story elements.
triggers:
  - reviewing character, wardrobe, prop, location, or lighting continuity
  - inspecting generated or sourced frames for visual defects
  - detecting gibberish text, fake subtitles, accidental logos, or unstable lettering
  - diagnosing visual inconsistencies between shots or across video frames
excludes:
  - creating the visual bible or designing characters/locations from scratch
  - final compositing or advanced image repair execution
  - legal clearance of logos, fonts, or third-party media
---

# Visual Continuity and Artifact Inspection

## 1. Purpose and boundaries

Protect visual credibility and story continuity across mixed-source film production. This skill inspects assets, sampled frames, and rendered shots for character/prop/location drift, spatial inconsistencies, anatomy defects, temporal instability, accidental text, and other visible artifacts.

It is a quality-inspection and repair-routing skill. It may recommend a correction, but it must not automatically alter source media or delete text merely because a detector found it.

### Owns
- character appearance, wardrobe, carried props, location anchors, and recurring-object continuity checks;
- spatial logic, anatomy/shape stability, lighting and shadow continuity;
- visual artifact inspection in stills and video;
- text-region inspection: gibberish, malformed glyphs, fake subtitles, unwanted logos/watermarks, and unstable text;
- temporal comparison of suspicious regions across sampled frames;
- defect severity, evidence, and repair recommendations.

### Does not own
- the canonical visual bible, character design, or production design;
- rights/legal decisions about whether a visible trademark or font may be used;
- executing complex inpainting or image/video generation;
- final creative approval or final QC gate ownership.

## 2. When to use

Use before shot approval, after generated or sourced visual media is acquired, during shot production, after revisions, and during final QC when visual/text defects are suspected.

Do not use as a substitute for asset-rights review, art direction, or final export validation.

## 3. Required context and inputs

Required: `project_id`, `task_id`, relevant asset/scene/shot IDs, approved visual bible or reference version where available, expected continuity facts, and `user_intent`.

Optional: source files, video duration/FPS, frame samples, OCR output, detector confidence, previous findings, shot adjacency, output profile, and available inspection/repair tools.

If no approved reference exists, distinguish a confirmed continuity error from a possible design choice. Do not invent canonical character details.

## 4. Knowledge base

### 4.1 Continuity is story information

Continuity protects the audience's understanding of time, space, identity, and cause/effect. Track only details that matter to the story or visual identity. Not every pixel difference is a continuity defect; changes may be intentional due to lighting, action, damage, time, or point of view.

### 4.2 Continuity dimensions

Inspect as relevant:
- face identity, age impression, hair, body proportions, clothing, accessories;
- carried props, object orientation, damage, wetness, dirt, and hand occupancy;
- location layout, doors/windows, furniture, environmental anchors;
- screen direction, eyeline, spatial position, and movement state;
- light direction, shadow, color temperature, weather, and time of day;
- action state between frames and adjacent shots.

Compare against approved references and scene chronology, not generic assumptions about how a character "should" look.

### 4.3 Common visual artifacts

Look for:
- malformed hands, limbs, faces, teeth, eyes, and anatomy;
- fused or duplicated objects, disappearing props, inconsistent geometry;
- impossible reflections, shadows, object contact, or physics;
- warped textures, smeared details, unstable patterns, flicker, morphing;
- frame-to-frame changes in identity, wardrobe, signs, or object shape;
- unintended watermarks, logos, pseudo-subtitles, text strips, and gibberish.

Severity depends on visibility, duration, story importance, and whether the defect is intentional.

### 4.4 Text integrity: intended versus accidental

Text in a frame may be:
- **intentional diegetic text:** signs, labels, letters, documents, screens, props;
- **intentional graphic text:** titles, subtitles, credits, overlays;
- **accidental generated text:** gibberish, pseudo-words, malformed glyphs;
- **unwanted contamination:** fake subtitles, watermarks, logos, random text strips;
- **uncertain:** insufficient context to classify safely.

Never assume all text is wrong. A story clue or sign may be essential. Check the shot brief, visual bible, approved text overlays, and narrative context before recommending removal.

### 4.5 OCR and text detection limitations

OCR can locate likely text regions and produce candidate strings, confidence, and sometimes frame/time locations. It can also:
- miss stylized, tiny, distorted, low-contrast, or moving text;
- hallucinate text from textures, edges, patterns, or compression;
- misread non-English text or unusual fonts;
- detect legitimate signs that should remain.

OCR output is evidence, not a final semantic judgment. If a local OCR tool such as Tesseract is available, use it as an optional inspection aid after verifying the installed version and language data. Do not require a cloud OCR service. If OCR is unavailable, use sampled-frame visual review and record the limitation.

### 4.6 CPU-light inspection strategy

On a constrained CPU-only machine:
1. inspect source metadata first;
2. sample frames at scene/shot boundaries and selected intervals;
3. increase sampling around detected changes or suspicious events;
4. run OCR on sampled frames only when useful;
5. group nearby detections into regions/tracks;
6. compare suspicious text across adjacent samples;
7. escalate uncertain cases for visual review.

Do not decode every frame into RAM by default. Use FFmpeg extraction to temporary files when available and process a small batch sequentially. Sampling density should depend on motion, duration, and risk; a sparse sample cannot prove that no transient artifact exists.

### 4.7 Temporal text consistency

Compare region location, approximate shape, and recognized content across adjacent sampled frames. Flag:
- letters that mutate or rearrange;
- text that appears/disappears without a physical or editorial reason;
- fake subtitles that flicker;
- a sign whose wording changes across a continuous shot;
- a watermark/logo that intermittently emerges.

Do not treat an intentional cut, camera move, focus change, or occlusion as temporal corruption. Compare within a continuous shot where possible.

### 4.8 Defect severity

- **Blocker:** identity or visual information is unusable; a critical clue is corrupted; severe artifact dominates the shot; continuity makes action impossible to understand.
- **Major:** obvious defect harms immersion or continuity but may be repairable.
- **Minor:** visible polish defect with limited narrative impact.
- **Observation:** uncertain automated detection or subtle mismatch needing review.

Record confidence separately from severity. A low-confidence detection may be an observation even if the hypothetical defect would be severe.

### 4.9 Repair options

Choose the least destructive viable repair:
1. preserve as-is if intentional or harmless;
2. crop/reframe if composition remains valid;
3. use a mask/overlay to cover a small accidental region;
4. create controlled post-production text for a required readable title/sign;
5. use local repair/inpainting only if an available tool can do it and the result is inspectable;
6. replace the shot/source if contamination is large or temporal;
7. regenerate only if an appropriate capability exists and the replacement can be reviewed.

Keep the original asset and record every derived version. Never claim cleanup succeeded without inspecting the repaired output.

## 5. Workflow

1. Load the approved visual bible, shot brief, scene context, and relevant reference assets.
2. Identify what must remain consistent and what changes intentionally in this shot.
3. Inspect metadata and source duration/frame rate before sampling.
4. Select representative frames: opening, middle, ending, and risk-focused samples.
5. Compare character, wardrobe, props, location, spatial, light, and action continuity.
6. Identify visual defects and assign evidence (frame/timecode/region).
7. If text is present or suspected, inspect intended-text records and run OCR only if available and useful.
8. Classify each text region as intentional, accidental, uncertain, or unverified.
9. For video, compare suspicious regions across time to detect flicker or mutation.
10. Assign severity and confidence separately; explain the narrative/visual impact.
11. Recommend the least destructive repair or replacement.
12. Inspect any repaired output against the same acceptance criteria.
13. Return findings to the orchestrator and owning production skill.

## 6. Decision rules

- If the region is approved story text, preserve it even if OCR confidence is low.
- If OCR returns gibberish but the region is not clearly visible to a viewer, record an observation rather than automatically repairing.
- If suspicious text changes across consecutive frames in a continuous shot, raise temporal-consistency severity.
- If text is essential and must be readable, recommend a controlled overlay instead of relying on generator-rendered lettering.
- If a logo or watermark is detected, do not decide rights status; route the source to asset-rights-and-attribution.
- If a defect originates in a character/location reference, route to production-design-and-visual-bible before regenerating dependent shots.
- If a defect is isolated to one shot, do not invalidate unrelated shots.
- If an automated detector has low confidence, require review before destructive cleanup.
- If a repair tool is unavailable, report the limitation and recommend crop, replacement, or manual review rather than claiming repair.
- If a change affects approved composition or story text, obtain the required approval through the orchestrator.

## 7. Output contract

Return the shared envelope and include:
- `status`, `summary`;
- `artifacts_created_or_updated`;
- `decisions`, `assumptions`, `findings`;
- `next_skill_or_stage`.

Each finding should contain:
- finding ID and severity;
- confidence/detection source where available;
- asset, scene, shot, and frame/timecode IDs;
- region coordinates or a reproducible region description when available;
- expected approved state;
- observed state;
- narrative/visual impact;
- classification: continuity, anatomy, geometry, temporal, text, watermark/logo, lighting, or other;
- recommended repair and owner;
- verification status after repair.

Do not output raw OCR text as a confirmed fact if recognition confidence is low. Label it as a candidate transcription.

## 8. Quality standards

**Pass:** all required references are checked; intentional text is preserved; suspicious text is reviewed; temporal artifacts are considered for video; findings include evidence; repair claims are verified; source assets remain preserved.

**Warning:** sparse sampling, missing OCR language data, low confidence, unclear reference, or an artifact that may be stylistic.

**Blocker:** a critical visual clue is corrupted; identity/continuity makes the scene unintelligible; severe unwanted text dominates a required shot; a claimed repair cannot be verified.

## 9. Failure handling and recovery

- **OCR false positive:** inspect the region and context; mark as legitimate or uncertain; do not delete.
- **OCR miss:** increase targeted visual sampling or use manual review; do not infer absence from no OCR result.
- **Temporal mutation:** compare adjacent frames, identify the affected interval, and replace/repair the shot if necessary.
- **Character drift:** compare to approved references and identify which attributes changed.
- **Prop discontinuity:** trace the prop's last valid state and affected shots.
- **Over-cleanup:** restore from preserved source and apply a smaller mask/crop.
- **Unrepairable artifact:** replace the shot or seek user approval for an alternative.
- **No inspection tool:** provide a manual review protocol and mark automated inspection unavailable.

## 10. Examples

### Example — A sign and a gibberish strip

A generated hallway shot contains a readable room number on a door and a long distorted text strip on the wall.

1. The shot brief confirms the room number is an intentional clue.
2. OCR detects both regions. The room number is classified as intentional; the strip is suspicious.
3. Sampled frames show the strip mutating across the continuous shot.
4. The finding records the time range, region, OCR candidates, and confidence.
5. A crop or localized mask is proposed. If it damages the wall geometry, replace the shot.
6. Reinspect the repaired clip and confirm the room number remains readable.

The system does not erase both regions simply because both were detected as text.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Optional local OCR tooling must be evaluated against the installed version and language packs. This skill does not require a cloud OCR API and does not treat OCR as a semantic truth source.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for continuity, false positives/negatives, intended text preservation, temporal mutations, repair verification, and CPU-light sampling.

## 13. Definition of done

Promote to `approved` only when the skill can produce evidence-linked findings, preserve intentional text, distinguish confidence from severity, and pass the acceptance cases with runtime evidence.
