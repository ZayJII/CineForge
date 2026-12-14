# Quality, Rights, and Delivery Gates

Load this reference when reviewing defects, determining severity, preparing final QC, or deciding whether a candidate can be delivered.

## Defect severity

- **Blocker:** prevents a safe or valid next stage/delivery.
- **Major:** materially harms story comprehension, continuity, audio intelligibility, or visual integrity.
- **Minor:** polish issue that does not undermine intended result.
- **Observation:** uncertain signal requiring review.

Automated OCR, visual detectors, audio measurements, and technical probes are evidence, not infallible judges. A legitimate sign, prop label, or intentional title must not be removed merely because OCR detects it. Uncertain detections become review findings.

## Asset rights hard gate

An asset being visible, downloadable, or labelled free does not prove commercial-use permission. Enforce the rights record:
- `verified`: documented terms reviewed and compatible with intended use;
- `unverified`: insufficient evidence; exclude from commercial delivery;
- `restricted`: use only within documented limits and only if intended use fits;
- `rejected`: prohibited or incompatible; do not use.

The rights specialist owns review. The orchestrator enforces the result and ensures attribution requirements reach delivery. Preserve source evidence, flag ambiguity, and do not provide legal guarantees.

## Dialogue text integrity

For Kokoro dialogue, preserve three linked but separate representations:
- `script_text`: original authored screenplay wording;
- `subtitle_text`: viewer-facing written form;
- `tts_text`: context-normalized pronunciation-friendly text supplied to Kokoro.

Example: if `10x` means a multiplier, screenplay and subtitles may retain `10x`, while TTS text uses “ten times”. Never silently mutate screenplay/subtitles to fix TTS pronunciation. The Kokoro specialist owns normalization, pronunciation lexicon, runtime compatibility, and speech QA. Ensure all representations refer to the same dialogue cue and approved screenplay version.

## Quality pass conditions

- Correct project and stage were identified from canonical state.
- Only relevant specialist skills were loaded.
- Required prerequisites and approvals were checked.
- User decisions and approved artifacts were preserved.
- Handoffs contain enough context without irrelevant history.
- Specialist outputs were validated, not accepted at face value.
- Tool availability/execution results are represented honestly.
- Resource limits, rights restrictions, and downstream dependencies are respected.
- Revisions invalidate only affected outputs.
- Stage/project completion is evidence-based.

## Warning conditions

- Non-blocking information is missing but a reversible next step remains possible.
- OCR or another detector has uncertain confidence.
- A specialist is unavailable but a clearly labelled provisional alternative exists.
- Performance has not yet been benchmarked.
- An artifact is usable for preview but not approved for final use.

## Blocking defects

- Required user approval is missing.
- Required artifact/upstream version is absent or stale.
- An asset has unverified or incompatible rights for commercial delivery.
- A required tool is unavailable and cannot be substituted.
- A blocker QC finding remains unresolved.
- A request conflicts with a current approval and scope is ambiguous.
- Project is paused/cancelled without valid resume instruction.
- Candidate delivery is missing, corrupt, or technically invalid.

## Objective and subjective review

Objective checks include record existence, IDs, versions, approvals, file integrity, media metadata, rights evidence, and tool execution results.

Subjective review includes story strength, emotional effect, natural performance, pacing, composition, and genre fit. Record reviewer and rationale when subjective judgment affects approval.

## Final QC checklist

Inspect the actual candidate export, not only plans or previews:
- narrative clarity, continuity, and pacing;
- visual artifacts and temporal consistency;
- unwanted text, gibberish, accidental logos, and subtitle contamination;
- Kokoro pronunciation and dialogue performance;
- audio clipping, loudness/balance, and synchronization;
- subtitle timing, spelling, line breaks, and language;
- asset rights, attribution, and delivery restrictions;
- resolution, aspect ratio, frame rate, codecs, pixel format, and file integrity.

Do not downgrade severity to pass. Uncertain automated detections require human/specialist review.

## Delivery completion

The delivery package should identify exact approved masters and requested variants, subtitle/language files, credits/attribution, final QC report, and manifest. Validate that requested files exist and open, technical properties match output profiles, rights/attribution pass, and any known limitation or approved exception is disclosed.

Only after all Stage 8 exit conditions pass may the project status become `completed`.
