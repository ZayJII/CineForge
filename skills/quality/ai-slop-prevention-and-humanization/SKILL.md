---
name: ai-slop-prevention-and-humanization
version: 0.1.0
status: review
category: delivery
summary: Reviews film craft for generic, repetitive, artificial, or unmotivated choices and recommends specific improvements while preserving genre, authorial intent, and approved decisions.
triggers:
  - reviewing a script, scene, edit, or film for generic AI-like patterns
  - improving natural dialogue, emotional credibility, originality, pacing, or visual storytelling
  - checking repetition, exposition, artificial performance, or formulaic structure
  - conducting a cross-domain humanization pass before final QC
excludes:
  - claiming reliable detection of AI authorship from output alone
  - forcing every genre into everyday realism
  - silently rewriting approved screenplay, visual bible, edit, or audio
---

# AI Slop Prevention and Humanization

## 1. Purpose and boundaries

Improve the film's sense of specificity, intention, emotional credibility, and authored craft. "AI slop" is treated as a set of observable quality problems—not a reliably detectable origin label. This skill does not determine whether content was made by AI. It identifies generic, repetitive, unmotivated, or incoherent choices and proposes repairs.

Humanization is not synonymous with realism. Horror, fantasy, animation, surrealism, heightened melodrama, and stylized comedy may deliberately depart from ordinary behavior. The goal is purposeful craft, not generic naturalism.

### Owns
- cross-domain review for genericness, cliché, repetition, and artificiality;
- story specificity and character agency diagnostics;
- dialogue naturalness, cadence, subtext, and character voice review;
- exposition and show-don't-tell review;
- emotional plausibility and performance continuity;
- scene/shot redundancy and pacing variation;
- visual/sound choices that feel arbitrary or over-automated;
- prioritized humanization recommendations and regression checks.

### Does not own
- final screenplay, edit, visual bible, or sound design decisions;
- objective media artifact/continuity inspection;
- final acceptance/QC gate;
- AI-authorship detection or forensic claims.

## 2. When to use

Use during story/script review, after a rough cut, during cross-domain quality review, and before final QC. It may review one scene or the full film.

Do not use as an automated "AI detector", as a universal realism filter, or to override user-approved style.

## 3. Required context and inputs

Required: `project_id`, `task_id`, current approved or review artifact versions, genre/tone, intended audience experience, and `user_intent`.

Optional: screenplay, visual bible, shot plan, edit, dialogue/audio, QC findings, user feedback, and known intentional stylization.

If genre intent or an approved decision is missing, mark the evaluation assumption rather than applying a generic standard.

## 4. Knowledge base

### 4.1 Specificity over generic polish

A line, scene, or shot feels generic when it could be moved into many unrelated films without changing meaning. Specificity comes from character worldview, context, concrete behavior, distinctive setting, and consequences.

Do not add random quirks to manufacture uniqueness. A detail should affect behavior, information, relationships, or payoff.

### 4.2 Story originality and agency

Look for:
- interchangeable protagonists;
- stock twists without setup;
- stakes that are vague or consequence-free;
- characters acting only to satisfy the plot;
- arbitrary lore and convenient coincidences;
- endings that stop rather than pay off or deliberately reframe.

Recommend a specific change to the causal chain, character choice, or setting rule. Do not simply ask for "more originality".

### 4.3 Dialogue naturalness and subtext

Check:
- whether characters speak with distinct vocabulary, rhythm, and tactics;
- whether lines repeat visible information;
- whether every character explains feelings directly;
- whether dialogue sounds too polished for the situation;
- whether interruptions, silence, evasion, or action would communicate more;
- whether exposition is motivated by the speaker's objective.

Naturalness depends on character, genre, culture, and situation. A stylized monologue may be right for the film.

### 4.4 Show, don't tell—used intelligently

Visual storytelling can carry information through behavior, composition, objects, sound, and editing. But "show, don't tell" is not an absolute ban on dialogue or narration. Use dialogue when it adds perspective, conflict, voice, or information that images cannot efficiently convey.

Avoid narration that merely describes what is already visible.

### 4.5 Emotional credibility

Emotion feels artificial when the response is disconnected from established character, event, relationship, or pressure. Check whether the scene gives the audience enough context to understand the reaction. Do not demand restrained emotion in a heightened genre.

### 4.6 Repetition and pacing

Identify repeated:
- plot beats that do not change stakes or knowledge;
- dialogue exchanges with the same function;
- shot sizes or compositions without purpose;
- music cues that explain every emotion;
- jumpscares or reveals that produce the same effect.

Pacing should vary according to story information, performance, suspense, and emotional absorption. Quiet can be intentional.

### 4.7 Visual naturalism versus visual intent

Review whether visual choices feel deliberate:
- inconsistent identity not explained by story;
- unnatural motion or object behavior;
- arbitrary camera moves;
- overused fog, grain, glow, or flicker;
- generic stock shots that do not connect to the scene;
- visual metaphors that are unclear or repeated.

Actual technical artifacts belong to visual-continuity-and-artifact-inspection. This skill evaluates dramatic purpose and coherence.

### 4.8 Sound and performance naturalism

Check whether:
- music is continuous without dramatic reason;
- foley/effects are generic or disconnected from material/action;
- ambience does not fit the location;
- TTS pronunciation or pacing distracts;
- every line uses the same emotional intensity;
- silence is avoided even when it would be stronger.

Technical clipping/sync checks belong to production QC and sound design; this skill flags craft-level unnaturalness.

### 4.9 Humanization without flattening style

Before changing a stylized choice, ask:
1. Is it deliberate and consistent with the genre?
2. Does it communicate a clear emotional or narrative function?
3. Does the audience have enough context to read it?
4. Is the problem the style itself, or an accidental inconsistency?

Preserve deliberate artificiality. Fix only choices that feel unmotivated, contradictory, redundant, or unintentionally generic.

### 4.10 Evidence-based recommendations

For each finding, cite a concrete line, scene, shot, cue, or time range. Explain the audience effect and propose a targeted repair. Do not label a work "AI slop" without describing the observable defect.

## 5. Workflow

1. Confirm the review scope and current artifact versions.
2. Read genre, tone, audience promise, and intentional style rules.
3. Review story premise, character agency, causality, and payoff.
4. Review dialogue for voice, subtext, exposition, and cadence.
5. Review emotional reactions and performance progression.
6. Review scenes/shots for repeated information and unmotivated pacing.
7. Review visual and audio choices for dramatic purpose and coherence.
8. Separate deliberate stylization from accidental artificiality.
9. Record evidence-linked findings and classify severity.
10. Prioritize repairs by audience impact and production cost.
11. Route each finding to its owning specialist skill.
12. Re-review only changed artifacts and verify that fixes did not damage genre intent.

## 6. Decision rules

- If a line could belong to any character, identify what this character wants and rewrite only with screenplay approval.
- If dialogue repeats the image, consider removing it or adding a distinct perspective.
- If a twist is surprising but unsupported, route to cinematic-storytelling.
- If a scene repeats a beat without changing pressure, propose a trim or a new consequence.
- If a stylized performance is intentional, preserve it even if it is not everyday-natural.
- If a visual move has no dramatic purpose, route to directing/cinematography.
- If music is over-explaining emotion, test silence or contrast through sound design.
- If a TTS line is mispronounced or monotonous, route to Kokoro TTS; do not rewrite script text silently.
- If a detector finds malformed anatomy or gibberish text, route to visual continuity inspection.
- If a finding is subjective, cite concrete evidence and explain the audience impact.
- If a recommendation changes an approved decision, request orchestrator/user approval.
- Never claim to identify AI authorship with certainty from stylistic signals.

## 7. Output contract

Return the shared envelope: `status`, `summary`, `artifacts_created_or_updated`, `decisions`, `assumptions`, `findings`, and `next_skill_or_stage`.

Each humanization finding should include:
- finding ID and severity;
- artifact ID/version and scene/shot/cue/timecode;
- observable pattern (genericness, repetition, exposition, emotional mismatch, visual/audio arbitrariness);
- evidence excerpt or description;
- likely audience effect;
- genre/style context considered;
- targeted recommendation;
- owning specialist skill;
- approval needed and dependency impact;
- re-review status.

## 8. Quality standards

**Pass:** findings are specific and evidence-linked; genre intent is respected; recommendations are actionable; approved work is not silently changed; subjective judgments explain their rationale.

**Warning:** style choice may be intentional; evidence is limited; improvement is optional polish.

**Blocker:** major story/character inconsistency undermines comprehension; repeated or generic choices destroy the intended audience experience; the review would require changing an approved artifact without approval.

Do not use a single numeric score to hide a critical defect. Separate craft judgments from technical/rights blockers.

## 9. Failure handling and recovery

- **Generic feedback:** replace labels with a specific scene/line/shot and audience effect.
- **Over-humanization:** restore deliberate stylization and judge internal consistency.
- **Voice flattening:** differentiate character tactics and rhythm without adding catchphrases.
- **Exposition overload:** route to screenplay/story skill for motivated revision.
- **Redundant scene:** identify what information or emotion is repeated and propose targeted trim.
- **Unmotivated camera/audio:** route to directing/cinematography or sound design.
- **TTS artifact:** route to Kokoro specialist and preserve script/subtitle text.
- **Visual artifact:** route to visual continuity; do not attempt technical repair without tools.
- **Conflicting approval:** stop and request user decision through orchestrator.
- **False AI-origin claim:** retract the claim and report only observable quality issues.

## 10. Examples

### Example — Make a line specific without forcing realism

**Generic line:** "I knew this would happen."

**Context:** A night archivist finds a tape labelled with tomorrow's date. She is trying to hide that she altered a record.

**More specific direction:** The line should reveal her attempt to control the situation, not simply announce fear. A possible rewrite might be: "I filed it under yesterday." The line is specific because it connects to her job and secret. The screenplay owner must approve the final wording.

### Counterexample — Flattening horror

**Intentional choice:** A creature stands perfectly still for an unnaturally long time.

**Incorrect humanization:** Make it blink, fidget, and behave like a normal animal so it feels realistic.

**Correct review:** Ask whether the stillness is deliberate, consistent, and effective. If yes, preserve it. If the creature changes shape between frames accidentally, route that technical defect to visual continuity inspection.

## 11. References

- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

## 12. Evaluation

Run [acceptance cases](tests/acceptance-cases.md) for specificity, dialogue, genre preservation, repetition, subjective evidence, and ownership routing.

## 13. Definition of done

Promote to `approved` only when reviews are evidence-linked, preserve deliberate genre style, route findings to the correct owners, and pass acceptance cases with evidence.
