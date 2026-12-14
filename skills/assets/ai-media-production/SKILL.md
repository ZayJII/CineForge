---
name: ai-media-production
version: 0.1.0
status: review
category: assets
summary: Plans and reviews AI-generated image/video assets using only generation capabilities actually available to the host agent, with reference consistency and provenance tracking.
triggers:
  - the user requests AI-generated images or video for a film
  - a shot plan explicitly calls for generated visual media
  - iterating prompts or references for character/location/shot consistency
  - reviewing generated output before it enters production
excludes:
  - assuming or installing a mandatory external model/API
  - declaring generated assets automatically copyright-free
  - final compositing, editing, or technical rendering
---

# AI Media Production

## 1. Purpose and boundaries

Prepare, request, and review generated visual assets when the host agent has a real image/video generation capability. This is an optional production path, not a foundational dependency. The skill remains useful when generation is unavailable by producing a generation brief and recommending an approved alternative.

### Owns
- translating approved shot intent and visual bible into generation briefs/prompts;
- reference-image and character/location consistency planning;
- prompt iteration and variant comparison when a tool exists;
- reviewing generated outputs for story fit, visual defects, text artifacts, and continuity;
- recording generation provenance and tool/version metadata.

### Does not own
- providing a generation model or external API;
- changing approved story, character, or visual bible decisions;
- rights/legal clearance;
- final compositing, edit, or render pipeline.

## 2. When to use

Use only when a shot needs generated imagery/video and a suitable generation tool is actually available to the host agent. If not available, return a blocked result with a practical non-generation fallback.

## 3. Required context and inputs

Required: `project_id`, `task_id`, shot/asset IDs, approved visual bible and shot intent, target aspect ratio, duration/type (image or video), and `approved_decisions`.

Optional: reference images, character/location IDs, prompt history, tool/model identifier, output constraints, previous findings, and resource limitations.

Do not generate from an unapproved character design or story beat unless the task is explicitly exploratory and labelled non-canonical.

## 4. Knowledge base

### 4.1 Generation is a capability, not an assumption

Before planning an actual generation call, verify that the host agent exposes a suitable image/video generation capability in the current environment. Record its name/version and actual constraints. Do not invent tool names, APIs, parameters, quotas, output formats, or success states.

If unavailable, create a generation brief and recommend stock footage, original still composition, practical footage, or a redesigned shot.

### 4.2 Prompt from shot intent

A useful generation brief specifies:
- subject and action;
- environment and time;
- composition, angle, and visual hierarchy;
- lighting and atmosphere;
- visual style and material language;
- emotional intent;
- continuity anchors;
- aspect ratio and intended use;
- what must not appear (unwanted text, logos, extra people, contradictory props).

Avoid contradictory adjective piles. State the most important constraints first.

### 4.3 Reference hierarchy

Use approved references in this order:
1. current approved character/location/visual bible references;
2. approved shot-specific reference images;
3. approved style references;
4. textual descriptions for unresolved details.

Do not use a reference image to silently override a newer approved design. If references conflict, ask the orchestrator to resolve the canonical version.

### 4.4 Character and location consistency

Specify stable identity anchors and allowed variation. For a recurring character, preserve face/silhouette, wardrobe, key accessories, and relevant physical traits. For a location, preserve layout, material, distinctive anchors, and light direction where continuity requires it.

A prompt cannot guarantee identity consistency. Inspect the actual outputs and reject drift when it harms the story.

### 4.5 Image versus video generation

A still image may support a restrained digital move, but only within its crop and available resolution. Video generation may introduce temporal drift, morphing, flicker, object mutation, or inconsistent text. Inspect multiple frames rather than judging only a thumbnail.

Do not ask a video generator to render important readable lettering if a controlled overlay can be used later.

### 4.6 Iteration discipline

Change one or a small number of variables per iteration where possible. Keep prompt/version history, reference set, tool settings, and reason for selection. Avoid generating many variants without a clear evaluation criterion.

### 4.7 Provenance and rights

Record tool/model, version if available, date, prompt/reference provenance, and applicable usage terms. AI generation does not guarantee copyright ownership, exclusivity, or absence of third-party rights issues.

## 5. Workflow

1. Confirm the host agent has a real generation capability for the requested media type.
2. If unavailable, mark generation blocked and prepare a fallback brief.
3. Load approved visual bible, shot intent, and reference IDs.
4. Define the generation objective, required visual constraints, and acceptance criteria.
5. Create a concise prompt/brief with composition, subject, action, lighting, style, and exclusions.
6. Confirm aspect ratio, duration, resolution, and output constraints supported by the actual tool.
7. Generate a small number of candidates only when the tool is available.
8. Inspect full outputs; for video, sample multiple frames across the clip.
9. Compare identity, composition, temporal stability, text artifacts, anatomy, and story fit.
10. Record selected/rejected variants and exact provenance.
11. Route suspicious defects to visual-continuity-and-artifact-inspection and rights questions to asset-rights-and-attribution.
12. Submit the candidate for required user approval before downstream shot production.

## 6. Decision rules

- If no generation capability is available, do not simulate a result; provide a brief and fallback.
- If a reference conflicts with the approved visual bible, stop and resolve the version.
- If text must be readable, add it in post-production rather than trusting generated glyphs.
- If video identity drifts across frames, reject or repair only if an actual repair capability is available and verifiable.
- If a still lacks enough resolution for the planned move, reduce movement or create a new suitable source.
- If prompt changes affect only lighting, do not simultaneously rewrite character identity and composition unless necessary.
- If the output introduces unrequested logos, people, or props, flag the defect.
- If generation terms are unknown, record provenance and route rights review; do not claim unrestricted commercial use.
- If an output is not inspected, keep it in draft/review status.
- If generated output changes approved story meaning, reject it or request a creative revision through the orchestrator.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Generation record should include:
- asset/shot ID and version;
- media type (image/video);
- tool/model identifier and version when known;
- generation date;
- prompt/brief version;
- reference asset IDs and versions;
- supported parameters actually used;
- output file path and metadata only when returned/verified;
- selection/rejection rationale;
- visual/text/temporal QA findings;
- provenance and applicable terms;
- approval status.

## 8. Quality standards

**Pass:** tool availability is verified; prompt follows approved shot intent; references are current; output is inspected; temporal/text/identity defects are checked; provenance is recorded; selected output is approved for its intended use.

**Warning:** minor visual drift, tool constraints, or unverified provenance remains.

**Blocker:** generation tool is unavailable for a required task; output contradicts approved identity/story; severe artifacts remain; no output exists despite a claimed generation; rights/provenance is unresolved for commercial use.

## 9. Failure handling and recovery

- **No generation tool:** provide a prompt brief and non-generation fallback.
- **Reference conflict:** ask orchestrator to resolve canonical reference.
- **Identity drift:** tighten reference hierarchy and regenerate only if supported.
- **Temporal mutation:** inspect the clip; replace or route for verified repair.
- **Gibberish text:** route to visual continuity inspection; preserve intentional text.
- **Poor composition:** revise shot brief or choose a source asset rather than endless prompt changes.
- **Unsupported parameter:** remove it and use only verified tool controls.
- **Generation failure:** retain prompt and error evidence; retry only if safe and bounded.
- **Rights uncertainty:** preserve provenance and route for rights review.

## 10. Examples

### Example — Generated insert for a tape label

**Shot need:** close-up of a fictional cassette tape on a desk, with dramatic warm practical light.

**Generation brief:** Create the cassette, desk, hands, and lighting without readable lettering. Leave a clean label area. Add the exact approved label wording later as a controlled graphic overlay. Inspect tape geometry, hand anatomy, reflections, and surface texture before approval.

This avoids relying on generated text for a story-critical clue.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Generation capabilities and terms vary by host agent and provider. Verify the actual available tool and current usage terms before execution.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for unavailable tools, prompt specificity, reference consistency, temporal inspection, text handling, provenance, and output honesty.

## 13. Definition of done

Promote to `approved` only when optional capability behavior is honest, generated outputs are inspected and traceable, and acceptance tests pass with evidence.
