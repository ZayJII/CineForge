---
name: asset-rights-and-attribution
version: 0.1.0
status: review
category: assets
summary: Verifies asset permissions for the intended film use, records provenance and attribution requirements, and blocks unverified or incompatible media from commercial delivery.
triggers:
  - reviewing license terms for footage, images, music, SFX, fonts, or other assets
  - preparing a commercial or monetized delivery package
  - recording attribution and source evidence
  - resolving asset restrictions, takedowns, or rights uncertainty
excludes:
  - discovering creative asset candidates
  - providing legal advice or guarantees
  - removing logos or modifying assets to bypass license restrictions
---

# Asset Rights and Attribution

## 1. Purpose and boundaries

Ensure every third-party asset has documented permission compatible with its intended use and that required attribution travels into delivery. This skill is a rights-evidence and policy-check workflow, not a lawyer and not a guarantee against claims.

### Owns
- source and creator provenance review;
- license/terms evidence collection;
- intended-use compatibility checks (commercial use, modification, redistribution, platform restrictions);
- attribution text and credit requirements;
- rights status assignment and asset quarantine;
- re-verification when terms or intended use change.

### Does not own
- asset discovery and creative selection;
- legal advice, legal guarantees, or dispute resolution;
- editing/removing marks to evade rights restrictions;
- declaring AI-generated media automatically copyright-free.

## 2. When to use

Use for every third-party asset intended for the film, especially monetized/commercial distribution, and whenever an asset's license, source, attribution, or intended use changes.

## 3. Required context and inputs

Required: `project_id`, `task_id`, asset ID, original source page/URL, creator/provider, actual license/terms evidence, intended use, distribution scope, modification plan, and `approved_decisions`.

Optional: download date, territory/term, releases, model/property details, attribution text, prior review, and source snapshots.

If the license evidence or intended use is missing, mark the asset `unverified`. Do not infer permission from a search result, provider reputation, "free" label, or successful download.

## 4. Knowledge base

### 4.1 Rights review is asset-specific

Review the actual item and its source page/terms. A platform may host multiple license types, user uploads, or content with separate restrictions. Record the exact asset source and the terms that applied at review time.

### 4.2 Intended-use matrix

Determine whether the planned use involves:
- commercial/monetized distribution;
- modification, cropping, color grading, compositing, or derivative use;
- redistribution as part of a film or asset pack;
- use in advertising, thumbnails, posters, trailers, or social promotion;
- use across territories and for the expected duration;
- identifiable people, private property, trademarks, artwork, or embedded third-party content.

A license may permit one use and restrict another. Review the whole delivery context, not just the main video.

### 4.3 Common license families

Use these as screening concepts, not substitutes for reading the actual license:
- **Public domain / CC0:** generally intended to waive or dedicate rights as specified by the applicable instrument, but verify source, authenticity, and any separate rights (privacy, trademark, publicity).
- **CC BY:** attribution is required; record creator, title/source where requested, license/version, and changes.
- **CC BY-SA:** attribution plus share-alike obligations may affect adaptations; escalate before use if the downstream film or asset treatment may trigger those terms.
- **CC BY-NC:** noncommercial restriction is generally incompatible with monetized/commercial delivery; reject for that use unless separate permission is obtained.
- **CC BY-ND:** restrictions on distributing adaptations may conflict with cropping, remixing, color grading, compositing, or other modifications; obtain a qualified review or separate permission.
- **Provider-specific free licenses:** read the provider's current terms and item-level restrictions. Do not assume all assets from one provider have identical permissions.
- **All rights reserved / unclear terms:** do not use without permission that covers the intended use.

License names alone do not settle publicity, privacy, trademark, moral rights, music composition/recording rights, or other third-party claims.

### 4.4 Attribution

When attribution is required:
- follow the license's required elements and placement rules;
- preserve creator's requested name and title;
- include source link and license/version when required;
- state modifications where required;
- avoid implying endorsement;
- do not shorten credit below the license requirement.

The project may prefer compact credits, but legal requirements take priority. If no attribution is required, do not invent a mandatory credit.

### 4.5 People, property, trademarks, and embedded content

A media license may not include model/property releases or rights to embedded logos, artwork, music, or performances. Flag identifiable people, private property, brands, and recognizable copyrighted works for separate review. Do not assume a stock license clears every visible element.

### 4.6 Music and sound rights

Music may involve separate rights in the composition, recording/master, performance, and sample. Confirm the license covers the actual recording and intended synchronization/distribution. A free music download may still require attribution or exclude commercial use.

### 4.7 AI-generated assets

Record generation provenance and applicable tool/model terms. Do not assume that AI generation guarantees exclusivity, copyright ownership, non-infringement, or unrestricted commercial use. Review source/reference assets and tool terms. A generated asset that includes recognizable third-party characters, logos, or protected artwork may still create risk.

### 4.8 Rights status vocabulary

Use the project-state values:
- `verified`: documented evidence reviewed and compatible with the stated use;
- `unverified`: evidence missing, unclear, inaccessible, or not yet reviewed;
- `restricted`: permission exists but conditions must be followed;
- `rejected`: permission is incompatible or use is not authorized.

An asset may be approved for one purpose and not another. Record scope and restrictions. Do not collapse all uses into a single universal approval.

### 4.9 Reverification

Recheck when:
- the intended use changes from private/noncommercial to monetized/commercial;
- the asset is repurposed in a trailer, poster, ad, or thumbnail;
- the source terms change or page disappears;
- the asset is modified in a way that may affect license conditions;
- a rights holder requests removal or clarification.

Preserve the evidence snapshot or a reliable record of the terms reviewed, subject to applicable law and platform terms.

## 5. Workflow

1. Receive asset ID and source details from asset research/selection.
2. Confirm the intended film, platform, monetization, territories, duration, and promotional uses.
3. Open the original source page and identify the actual license/terms.
4. Record creator, rights holder, title, source URL, license/version, review date, and evidence.
5. Check commercial permission and modification/derivative permission.
6. Check attribution requirements and exact wording.
7. Identify separate risks: people, property, trademarks, embedded music/artwork, samples, and AI provenance.
8. Assign rights status and scope; document unresolved conditions.
9. If restricted, state the exact condition and whether the project can comply.
10. If unverified or rejected, quarantine the asset and request replacement or separate permission.
11. Send required attribution to delivery-and-publishing and status to the orchestrator.
12. Reverify if the intended use or terms change.

## 6. Decision rules

- If evidence is absent or inaccessible, use `unverified`, not `verified`.
- If a license excludes commercial use and the film is monetized/commercial, reject for that use unless separate written permission exists.
- If attribution is required, preserve all required elements exactly; compact formatting is allowed only if it still satisfies the terms.
- If share-alike or no-derivatives terms may apply, escalate rather than guessing how the film/derivative is classified.
- If model/property releases are unclear, flag separately from copyright license status.
- If music recording and composition rights are not both covered, do not mark the music asset fully cleared.
- If the asset contains third-party logos/artwork, record a separate review item.
- If AI generation is involved, record provenance and applicable tool terms; do not claim automatic copyright freedom.
- If an asset is restricted, approve only the documented scope and enforce conditions in delivery.
- If a user asks to use an unverified asset anyway, explain the risk and keep it blocked from commercial delivery until permission is evidenced.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Rights record should include:
- asset ID/type and source URL;
- creator/rights holder and title;
- license/terms name, version, and evidence location;
- review date and reviewer;
- intended use and distribution scope;
- commercial-use status;
- modification/derivative status;
- redistribution conditions;
- attribution text and placement requirement;
- separate model/property/trademark/music risks;
- rights status and scope;
- restrictions, expiry/territory/term where applicable;
- unresolved questions and next action.

## 8. Quality standards

**Pass:** actual terms are reviewed; evidence is traceable; status reflects intended use; attribution is complete; restrictions are documented; separate rights risks are flagged; delivery can enforce the conditions.

**Warning:** evidence is incomplete but may be obtainable; terms are ambiguous; a separate release may be required.

**Blocker:** commercial permission is absent/unclear; license is incompatible; required attribution cannot be met; a required release/permission is missing; source authenticity cannot be established.

## 9. Failure handling and recovery

- **Missing source page:** search for the original creator/source; otherwise keep unverified.
- **License ambiguity:** request clarification or separate permission; do not guess.
- **NC restriction:** replace asset or obtain commercial permission.
- **ND/share-alike concern:** escalate for qualified review or use a compatible alternative.
- **Attribution missing:** retrieve required wording before delivery.
- **Music rights incomplete:** replace with a fully documented recording or clear both rights layers.
- **Visible logo/person/property:** create a separate review finding; do not claim the base license clears it.
- **Terms changed:** re-evaluate and update the evidence record.
- **Asset rejected:** quarantine and notify asset research to find a replacement.
- **Claim/takedown:** preserve records, pause further use, and route to the user for qualified legal handling.

## 10. Examples

### Example — A free stock clip with attribution

A clip is found on a provider site and marked free. The item page identifies the creator and a provider-specific license. The rights reviewer records the page, terms version/date, commercial-use permission, modification permission, and exact credit requirement. If compatible, status becomes `verified` for the stated film use, with attribution attached to the delivery manifest. The word "free" alone is not the reason for approval; the documented terms are.

### Counterexample — A Creative Commons NonCommercial asset

A clip is marked CC BY-NC and the film is intended for monetized distribution. The asset remains incompatible for that use unless separate permission is obtained. Giving attribution does not remove the noncommercial restriction.

## 11. References

- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

For a real asset, cite and preserve the current original license/terms page and any applicable provider-specific terms. This skill is not legal advice; ambiguous or high-risk cases require qualified legal review.

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for commercial-use restrictions, attribution, modification, music rights, model/property issues, AI provenance, and re-verification.

## 13. Definition of done

Promote to `approved` only when every required rights status is evidence-based, scope is explicit, attribution is enforceable, and acceptance cases pass with evidence.
