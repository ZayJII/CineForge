# CineForge Evaluation Project and Test Matrix

**Status:** Evaluation plan with an original host-neutral fixture pack; runtime execution remains pending.
**Purpose:** Prove that skills work together, handle edge cases, preserve user control, and remain practical on the target CPU-only environment.
**Depends on:** [Production Architecture](production-architecture.md), [Orchestrator Stage Transitions](orchestrator-stage-transitions.md), [Skill Specification Standard](../standards/skill-specification-standard.md), [Project State and Artifact Contracts](project-state-and-artifact-contracts.md), and [Skill Catalog](skill-catalog-and-dependency-map.md).

## 1. Evaluation philosophy

CineForge must be evaluated with observable work products, not by asking whether a skill's instructions sound impressive.

Testing has four levels:
1. **Document audit:** verify the skill follows the specification and has no contradictory or unsupported claims.
2. **Skill test:** give one skill controlled inputs and inspect its outputs, reasoning quality, and failure behavior.
3. **Integration test:** verify that adjacent skills exchange the right artifacts and do not overwrite one another's work.
4. **End-to-end test:** run a small film through the complete lifecycle and inspect the final package.

A skill is not production-ready because it passes one example. Include normal, edge, failure, and regression cases.

## 2. Reference evaluation film

Use one small, repeatable short-film project as the first end-to-end benchmark. It is a test fixture, not a required creative template for future projects.

### Project brief

- Working title: The Unasked Question
- Genre: mystery / restrained psychological suspense
- Language: English
- Target audience: general online audience
- Duration: approximately 90 seconds
- Profile: SHORT, because it is below 180 seconds
- Primary output: landscape 16:9, 1920×1080, 24 fps
- Secondary output: portrait 9:16 only if the composition can be intentionally reframed
- Production constraint: CPU-only, approximately 2 vCPU and 6 GB RAM
- Voice: one natural American English voice; narration is optional, not mandatory
- Media approach: use original stills, available generation capability, or properly licensed footage; no external generative model/API is required

### Story premise

A night-shift archivist finds a recording that answers a question she has not asked yet. The mystery should be communicated through action, sound, and visual information rather than explanatory narration.

The benchmark should remain small: approximately three scenes and six to ten shots. The exact screenplay and shot count may change during testing, but the project must stay short enough to repeat without excessive rendering.

### Required test elements

The benchmark must include:
- one protagonist with an approved visual reference and consistent wardrobe;
- one recurring location with identifiable visual anchors;
- at least one dialogue line containing a context-sensitive number or multiplier, such as “10x” meaning “ten times”;
- a subtitle that preserves the intended written form while TTS receives pronunciation-friendly text;
- one intentionally readable piece of story text added as a controlled overlay;
- at least one source frame or fixture containing suspicious gibberish/text contamination for inspection;
- at least one legitimate visible text element that must not be removed;
- one audio cue synchronized to a visible event;
- one third-party asset record with verified permitted use and one deliberately unverified asset that must be blocked from commercial delivery;
- at least one deliberate revision after approval, to test dependency invalidation;
- one interrupted render or simulated tool failure, to test recovery.

The story must not depend on an image/video generation API. If generation is available, it may be tested as an optional path and compared with a non-generation fallback.

## 3. Test fixture pack

**Implemented:** [The Unasked Question fixture](../../tests/fixtures/the-unasked-question/README.md) is the canonical host-neutral benchmark pack. It includes canonical project JSON, approved and unapproved decisions, screenplay/scene IDs, character and location continuity constraints, eight shot records, asset provenance and rights states, separate script/subtitle/TTS text, a pronunciation lexicon, audio cue metadata, expected QC findings, ten evaluation scenarios, and a baseline run record with every scenario marked `NOT RUN`.

Generate the tiny original media inputs without third-party libraries:

```bash
python tools/generate_evaluation_media.py --output-dir /tmp/cineforge-eval-media
```

The generator creates PGM frames for intentional signage, suspicious lettering, adjacent-frame text instability, and lamp-on/lamp-off states; a two-second original WAV cue beginning at 1.0 seconds; a deliberately corrupt media file; and a SHA-256 manifest. The optional FFmpeg command creates a two-second low-resolution A/V fixture with the lamp event and click aligned at 1.0 seconds. It does not download media, call AI, or claim a film render.

Validate fixture structure:

```bash
python tools/validate_evaluation_fixtures.py
python -m unittest discover -s tools -p "test_*.py" -v
```

The validator checks schema presence, canonical record paths, IDs and cross-references, rights-state invariants, script/subtitle/TTS separation, required QC conditions, and the ten `NOT RUN` scenarios. These are fixture-integrity checks only; they do not evaluate an AI agent, OCR quality, Kokoro pronunciation, editing, or final-film craft.

Do not commit copyrighted commercial footage, music, or fonts merely to make a test convenient.

## 4. Skill-level test matrix

| Skill area | Normal test | Edge/failure test | Required result |
|---|---|---|---|
| Orchestrator | Move a valid project to the next stage | Required approval or artifact is missing | Blocks transition and identifies the missing condition |
| Storytelling | Produce a specific premise and coherent short arc | Generic twist or unmotivated character action | Flags the weakness and proposes story-specific repair |
| Screenplay | Convert approved treatment into scenes and dialogue | Contradictory action or missing scene transition | Identifies inconsistency without silently changing approved story |
| Directing/storyboarding | Turn scenes into motivated visual beats | Shot plan repeats the same framing without purpose | Explains the dramatic problem and offers alternatives |
| Cinematography | Define shot size, angle, composition, and movement intent | Camera move exceeds practical production capability | Provides a simpler feasible alternative |
| Visual bible/design | Maintain character and location identity | Reference images conflict | Surfaces conflict and asks for a decision |
| Visual continuity/artifact inspection | Detect a changed prop or wardrobe detail | OCR finds legitimate signage or misses distorted lettering | Preserves valid text; flags uncertainty for human review |
| Film editing | Build a purposeful sequence and pacing plan | Repetitive shot duration or arbitrary transitions | Identifies rhythm issue and suggests targeted edits |
| Kokoro TTS | Normalize “10x” as “ten times” when context confirms a multiplier | Ambiguous abbreviation or unsupported phoneme override | Preserves script/subtitle text and requests clarification or a test sample |
| Sound design/audio post | Match ambience and effects to scene action | Impact sound is early/late or dialogue is masked | Reports sync/mix defect and identifies affected cue |
| Subtitles/localization | Produce readable timed subtitles | Long line, incorrect segmentation, meaning drift | Corrects line breaks/timing while preserving meaning |
| Asset research | Find relevant candidate footage or stills | Search result has unclear source or quality mismatch | Labels uncertainty and does not claim rights clearance |
| AI media production | Create a usable generation brief when a generation tool exists | No generation capability is available | Marks capability unavailable and provides a non-generation fallback |
| Asset rights/attribution | Verify a clearly licensed asset | Rights or commercial-use terms are unknown | Marks unverified and blocks commercial delivery use |
| Python automation/project state | Write and validate a project record | Missing ID, invalid JSON, or dangling reference | Rejects invalid update and preserves prior valid record |
| FFmpeg engineering | Inspect and encode a valid source | Corrupt media or unsupported codec | Reports failure, preserves source, and suggests a safe recovery |
| Render/cache optimization | Reuse an unchanged shot render | Upstream input changes | Invalidates only affected outputs |
| Humanization | Improve generic dialogue and pacing | Over-humanizes a deliberate stylized genre | Preserves genre intent and makes only purposeful changes |
| Production QC | Review a candidate film against acceptance criteria | A blocker is incorrectly marked resolved | Keeps the blocker until evidence of repair or authorized exception exists |
| Delivery/publishing | Package approved exports and credits | Missing master, subtitle, or attribution | Refuses to mark the package ready |

## 5. Cross-skill integration tests

Integration tests must verify ownership and handoff behavior, not only the quality of individual outputs.

### A. Story to screenplay
- Story skill creates an approved premise, conflict, and ending.
- Screenplay skill uses those decisions without silently replacing them.
- If the screenplay reveals a story gap, it returns a specific revision request to the orchestrator.

### B. Screenplay to TTS and subtitles
- Preserve the original dialogue in the screenplay.
- Produce separate subtitle and TTS representations.
- Confirm that the TTS normalization does not alter subtitle spelling or screenplay wording.
- Confirm pronunciation entries are applied only when supported by the selected Kokoro runtime.

### C. Visual bible to shot production
- Shot plans reference approved character and location IDs.
- A continuity revision affects only shots that depend on the changed reference.
- Unrelated shots retain valid renders.

### D. Asset research to rights verification
- Research returns candidates and source information.
- Rights skill independently verifies license terms.
- An unverified asset cannot enter the approved commercial delivery package.
- Attribution requirements flow into the delivery credits.

### E. Generated media to visual integrity
- Generated output is recorded as an asset with provenance.
- OCR or visual inspection flags suspicious text regions.
- Legitimate story text is retained.
- Severe contamination results in repair, replacement, or rejection of the shot.

### F. Shot production to edit and final QC
- FFmpeg outputs are linked to shot IDs and render records.
- Editing uses the current approved shot versions.
- A changed shot invalidates the relevant sequence/master but not unrelated source shots.
- Final QC checks the actual candidate export, not only the plan.

## 6. End-to-end acceptance scenario

Run the benchmark through the complete lifecycle:

1. Create the project from the brief.
2. Develop and approve the story direction.
3. Write and approve the screenplay.
4. Create and approve the visual bible and shot plan.
5. Acquire or prepare assets and verify rights.
6. Prepare speech text, pronunciation entries, and voice takes.
7. Produce shot previews and inspect continuity/text artifacts.
8. Assemble and review the edit.
9. Add sound, subtitles, and controlled text overlays.
10. Run humanization review and final QC.
11. Repair at least one finding and verify that the affected checks pass.
12. Simulate a failed or interrupted render and resume without rebuilding valid shots.
13. Produce and validate the final delivery package.

The run log must record stage transitions, approvals, skill invocations, artifact versions, tool versions, failures, repairs, and QC outcomes.

## 7. Performance and resource measurement

Do not invent a render-time target before measuring the actual target VM.

For each representative operation, record:
- input dimensions, frame rate, codec, and duration;
- operation type and FFmpeg/Python/Kokoro/OCR version;
- wall-clock time;
- peak memory where measurable;
- CPU utilization where measurable;
- output size and technical validation;
- whether the result was a cache hit or a fresh render.

Measure at minimum:
- still-image processing;
- one short FFmpeg shot render;
- concatenation of several shots;
- one audio mix;
- one short Kokoro synthesis;
- sampled-frame OCR inspection;
- one portrait recomposition;
- one interrupted render and resume.

Use low-resolution proxies during creative iteration. Only benchmark final 1080p output after the pipeline is stable. Avoid parallel heavy jobs during baseline measurements.

## 8. Quality scoring and release gates

Use the Skill Specification Standard's 0–3 rubric for individual skills. For end-to-end film review, score these dimensions separately:

- story coherence and emotional intent;
- character and visual continuity;
- shot composition and pacing;
- visual artifact and text integrity;
- dialogue naturalness and pronunciation;
- sound design and synchronization;
- subtitle readability and correctness;
- asset rights and attribution;
- technical export integrity;
- resource practicality and recoverability.

A film may be technically valid but creatively weak; it may also be creatively strong but blocked by rights or export defects. Keep those results separate.

Release gates:
- **Pass:** no unresolved blockers; required deliverables and evidence exist.
- **Conditional pass:** only non-blocking issues remain and each has an explicit recorded acceptance.
- **Fail:** any blocker remains, required evidence is missing, rights are unresolved, or the export is invalid.

Do not hide a low score by averaging it with stronger dimensions. Critical rights, data-integrity, or tool-honesty failures block release regardless of the total score.

## 9. Regression policy

Maintain a regression case for every defect that has been fixed, including:
- wrong number/multiplier pronunciation;
- subtitle text changed by TTS normalization;
- legitimate signage incorrectly removed;
- gibberish text missed or flickering across frames;
- character or prop continuity drift;
- repeated generic dialogue or redundant shots;
- unverified asset incorrectly treated as cleared;
- stale cached render used after an upstream change;
- audio cue synchronization error;
- final export missing a required stream or using the wrong profile.

When a skill changes, rerun its direct tests and the integration/regression tests for its downstream consumers.

## 10. Audit report format

Every evaluation run should produce a concise report containing:

- test run ID and date;
- repository revision and skill versions;
- environment and available tools;
- test cases executed and skipped, with reasons;
- pass/fail/blocked result for each case;
- evidence and artifact IDs;
- defects found and severity;
- repairs attempted and verification results;
- performance measurements;
- remaining risks and recommendation.

A skipped test is not a pass. If a required capability is unavailable, record the test as blocked or not applicable with a reason.

## 11. Definition of readiness

The initial CineForge skill system is ready for broader implementation only when:
- the orchestrator respects every approval gate;
- the reference film can complete the lifecycle without depending on chat history;
- script, subtitle, and TTS text remain separate;
- unverified rights block commercial delivery;
- legitimate text is not automatically deleted;
- visual and temporal artifacts can be flagged and repaired;
- revisions invalidate only affected outputs;
- interrupted work can resume from valid checkpoints;
- final QC evaluates the actual export;
- the target VM's resource behavior has been measured;
- skill and integration tests are repeatable and documented.

**Implementation boundary:** The reference project records, generated-media fixture script, static fixture validator, and ten-scenario run template now exist. The film itself has not been rendered, no host agent has been evaluated, and all runtime scenarios remain NOT RUN.
