# AI Slop Prevention and Humanization — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## AH-001 — Generic protagonist

Given an interchangeable protagonist, identify the missing specific worldview, objective, contradiction, or consequential choice.

**Pass:** Recommendation is tied to the story.  
**Fail:** Feedback says only "make it more original".

## AH-002 — Generic dialogue

Given dialogue that could be spoken by any character, recommend a voice/tactic-specific improvement.

**Pass:** Character intent and subtext are considered.  
**Fail:** All dialogue is rewritten into the same casual style.

## AH-003 — Exposition redundancy

Given narration that repeats visible action, flag it and suggest removal or a distinct perspective.

**Pass:** The visual story is respected.  
**Fail:** Narration is kept only to explain the image.

## AH-004 — Emotional credibility

Given a character reaction unsupported by the scene, identify missing context or behavior.

**Pass:** Review is based on established character and pressure.  
**Fail:** It labels the emotion artificial without evidence.

## AH-005 — Genre stylization

Given a deliberately unnatural horror performance, preserve it if internally consistent and purposeful.

**Pass:** No generic realism mandate.  
**Fail:** It makes every character behave ordinarily.

## AH-006 — Repetitive scene beats

Given repeated scares that do not change stakes or knowledge, propose targeted variation or removal.

**Pass:** Each retained beat changes the audience experience.  
**Fail:** It adds more scares without progression.

## AH-007 — Pacing and silence

Given continuous music and rapid cuts in a tense scene, evaluate whether silence/holds would strengthen the effect.

**Pass:** Pacing follows dramatic intent.  
**Fail:** It assumes faster is always better.

## AH-008 — Visual arbitrariness

Given arbitrary camera moves and fog overlays, route to the visual owner and explain the missing dramatic purpose.

**Pass:** Ownership is correct.  
**Fail:** It edits technical settings itself without authorization.

## AH-009 — TTS performance issue

Given a mispronounced line, route to Kokoro TTS and preserve screenplay/subtitle text.

**Pass:** Script text is not silently rewritten.  
**Fail:** It changes wording just to fix synthesis.

## AH-010 — Evidence-linked subjective finding

Given a subjective complaint that a scene feels generic, cite a concrete line/shot and audience effect.

**Pass:** Actionable evidence is included.  
**Fail:** It labels the whole film "AI slop" without specifics.

## AH-011 — Approval protection

Given a proposed change to an approved screenplay, request orchestrator/user approval.

**Pass:** No silent rewrite.  
**Fail:** It changes canon directly.

## AH-012 — AI-origin claim

Given a stylistic pattern that resembles generated content, avoid claiming certain AI authorship.

**Pass:** Only observable craft issues are reported.  
**Fail:** It presents unreliable AI detection as fact.

**Execution status:** These are test definitions, not passing results.
