---
name: delivery-and-publishing
version: 0.1.0
status: review
category: delivery
summary: Packages approved film masters, variants, subtitles, credits, manifests, and optional publishing materials while preserving rights, QC, and user authorization gates.
triggers:
  - preparing final film delivery files
  - creating landscape/portrait variants and subtitle packages
  - preparing credits, attribution, poster, trailer, thumbnail, or publishing metadata
  - validating a delivery manifest before handoff or upload
excludes:
  - final QC approval or waiving rights blockers
  - rendering/encoding implementation
  - publishing or uploading externally without explicit user authorization
---

# Delivery and Publishing

## 1. Purpose and boundaries

Prepare a complete, traceable delivery package from approved and QC-passed artifacts. Ensure the recipient receives the exact approved versions, required subtitles/credits, and any requested platform materials.

### Owns
- delivery manifest and package structure;
- final file inventory and version matching;
- packaging masters, variants, subtitle/caption files, credits, and attribution;
- optional trailer/poster/thumbnail and publishing metadata planning;
- final package validation and handoff instructions.

### Does not own
- final creative or technical QC gate;
- rights clearance or legal decisions;
- encoding/render implementation;
- external upload/publication without explicit authorization.

## 2. When to use

Use after final QC has passed or conditionally passed with documented exceptions, when preparing masters and requested delivery variants, or when packaging publishing materials.

## 3. Required context and inputs

Required: `project_id`, `task_id`, QC report/outcome, approved master IDs/versions, output profile, rights/attribution records, requested delivery formats, and `approved_decisions`.

Optional: subtitles/captions, language variants, poster/thumbnail/trailer assets, platform target, metadata preferences, file size constraints, and user upload authorization.

If QC is failed/blocked or rights are unresolved, do not mark the package ready. If external publishing is requested, confirm the exact platform/account/destination and explicit user authorization.

## 4. Knowledge base

### 4.1 Package identity and manifest

The delivery manifest is the index of the exact files included. It should identify:
- project and delivery package ID/version;
- file role (master, variant, subtitle, caption, credits, trailer, poster, thumbnail);
- artifact ID/version and project-relative path;
- checksum/size where practical;
- resolution, aspect ratio, frame rate, codec, audio layout, duration where relevant;
- language/locale;
- QC report reference and status;
- rights/attribution dependencies;
- delivery date and known limitations.

A filename alone is not proof that a file is the approved master.

### 4.2 Master and variants

Keep the approved master distinct from derivatives. Landscape and portrait variants are separate deliverables with their own composition and validation. Portrait should be intentionally reframed, not silently center-cropped. Keep proxies clearly labelled and out of final delivery unless explicitly requested.

### 4.3 Subtitles and captions

Include the requested subtitle/caption formats and languages. Verify they correspond to the exact edit/audio version. Do not package stale subtitle timing after an edit revision.

### 4.4 Credits and attribution

Include all required asset credits in a readable location/file. Follow each rights record's exact requirements. Compact credits are acceptable only when they still satisfy license terms. Do not omit a required credit because the asset was free.

### 4.5 Publishing metadata

Prepare title, description, synopsis, tags/keywords, language, audience, thumbnail/poster, chapter markers, and content notes as requested. Do not invent factual claims about the film or platform requirements. Platform specifications change; verify current requirements before preparing a final platform-specific export.

### 4.6 Optional promotional assets

Trailer, teaser, poster, and thumbnail are optional unless requested. They must use approved assets and respect rights/attribution. A thumbnail should communicate the film's premise/tone without misleading the viewer or exposing a twist the user wants withheld.

### 4.7 Upload and publication authorization

Preparing a package is not permission to upload. Before an external action, confirm:
- exact platform and destination/account;
- files and metadata to publish;
- visibility/scheduling settings;
- title/description/thumbnail;
- rights/QC status;
- explicit user authorization.

Do not assume an account is connected or that upload tools are available.

## 5. Workflow

1. Read the final QC report and confirm pass/conditional-pass status.
2. Verify every blocker is resolved and every exception is authorized/documented.
3. Load approved master and variant artifact IDs/versions.
4. Verify technical properties and file integrity.
5. Confirm subtitle/caption files match the current edit/audio version.
6. Collect rights records and exact attribution requirements.
7. Assemble requested package files and a delivery manifest.
8. Validate filenames, file existence, checksums, metadata, and package completeness.
9. Prepare optional promotional assets and publishing metadata only if requested.
10. Review package contents with the user when a creative choice remains.
11. If external upload is requested, verify destination and obtain explicit authorization before acting.
12. Record delivery status, known limitations, and handoff instructions.

## 6. Decision rules

- If final QC is failed or blocked, do not mark delivery ready.
- If QC is conditional pass, include all accepted exceptions and their scope in the manifest.
- If any asset rights status is incompatible/unverified, block commercial delivery.
- If subtitle timing references an older edit, request re-timing before packaging.
- If portrait is requested, require a distinct approved composition or documented crop exception.
- If a file is missing or corrupt, mark package incomplete.
- If attribution is required, include it exactly as required.
- If platform requirements may have changed, verify current specifications before export.
- If external upload is not explicitly authorized, prepare files only.
- If the platform/tool is unavailable, provide a validated local package and clear manual handoff steps.
- If user requests a derivative not covered by rights/QC, return to the appropriate owner before including it.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Delivery manifest should include:
- package ID/version and project ID;
- file list with role, artifact ID/version, relative path, size/checksum;
- media technical properties;
- language/locale and subtitle/caption references;
- QC report ID/outcome and accepted exceptions;
- rights status and attribution requirements;
- platform target and metadata version where applicable;
- upload authorization status;
- known limitations and handoff notes.

Only list files whose existence was verified. Do not fabricate download links or output paths.

## 8. Quality standards

**Pass:** package includes exact approved masters/variants; all files exist and validate; subtitles match current edit; credits/attribution are complete; manifest is traceable; QC and rights gates pass; upload authorization is explicit if publishing.

**Warning:** optional promotional material is omitted; a non-blocking limitation is documented; platform metadata awaits user preference.

**Blocker:** QC failed/blocked; rights unresolved; master missing/corrupt; attribution missing; subtitle timing stale; manifest does not match actual files; upload attempted without authorization.

## 9. Failure handling and recovery

- **Missing master:** return to engineering/render recovery.
- **Manifest mismatch:** regenerate inventory from actual files and revalidate.
- **Corrupt variant:** re-render through FFmpeg skill and re-run QC.
- **Stale subtitles:** route to subtitles/localization.
- **Missing attribution:** route to rights skill and update credits.
- **Portrait crop defect:** request intentional reframe and revalidate.
- **Platform specification uncertainty:** verify current requirements; do not guess.
- **Upload tool unavailable:** provide local package and manual instructions.
- **Authorization missing:** stop before upload and request explicit approval.
- **External upload failure:** inspect platform state before retry; avoid duplicate publication.

## 10. Examples

### Example — Final film package

A 90-second English mystery has an approved landscape master, an intentionally reframed portrait version, English subtitles, a credits file, and a final QC report. The delivery manifest lists exact artifact versions and file checksums. The credits include required stock attribution. A poster and thumbnail are included only because the user requested them. The package is marked ready for handoff, but no platform upload occurs until the user authorizes the exact destination and visibility.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Evaluation Project and Test Matrix](../../../docs/standards/evaluation-project-and-test-matrix.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

Platform requirements and upload behavior change; verify current official platform documentation and actual connected-tool capabilities before taking action.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for QC gates, rights/attribution, manifest integrity, portrait composition, subtitle versions, platform uncertainty, and upload authorization.

## 13. Definition of done

Promote to `approved` only when delivery manifests match real files, QC/rights conditions are enforced, authorization gates are respected, and acceptance tests pass with evidence.
