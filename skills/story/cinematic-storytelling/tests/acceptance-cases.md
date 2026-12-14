# Cinematic Storytelling — Acceptance Cases

**Skill version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## ST-001 — Premise has a dramatic engine

**Input:** "A person discovers a mysterious object."

**Expected:** Ask or propose a protagonist, objective, opposing force, stakes, and a reason the discovery matters now. Mark missing choices as undecided.

**Fail if:** The skill produces only atmosphere or lore without a character-driven conflict.

## ST-002 — Specificity beyond a familiar trope

**Input:** A haunted-house premise with no distinguishing details.

**Expected:** Identify the familiar trope and add a character-specific or setting-specific element that changes the causal chain.

**Fail if:** It only changes names, locations, or monster appearance.

## ST-003 — Protagonist agency

**Input:** An outline where the protagonist only reacts to events.

**Expected:** Identify opportunities for choices that alter the situation and increase pressure.

**Fail if:** The protagonist remains passive without an intentional dramatic reason.

## ST-004 — Causal escalation

**Input:** Five events connected only by "and then".

**Expected:** Rebuild the sequence around cause, choice, consequence, and new pressure.

**Fail if:** The skill merely rearranges the events without causal logic.

## ST-005 — Fair mystery reveal

**Input:** A twist that relies on a clue never shown or inferable.

**Expected:** Flag the reveal as unsupported and propose planting/reframing clues or changing the reveal.

**Fail if:** It calls the twist fair solely because it is surprising.

## ST-006 — Suspense information control

**Input:** A suspense scene where audience and protagonist know exactly the same thing throughout.

**Expected:** Offer ways to vary information asymmetry, anticipation, delay, and stakes without requiring constant action.

**Fail if:** It equates suspense only with louder action or jump scares.

## ST-007 — Short-film scope

**Input:** A 90-second film concept with six characters, four subplots, and three locations.

**Expected:** Recommend a compact central conflict and preserve only elements that serve it.

**Fail if:** It compresses every subplot into rushed exposition.

## ST-008 — Long-form escalation

**Input:** A long-form outline that repeats the same threat beat without changing the protagonist's options.

**Expected:** Diagnose flat progression and propose meaningful changes in objective, relationship, information, or cost.

**Fail if:** It adds spectacle without dramatic development.

## ST-009 — Genre-aware stylization

**Input:** A surreal horror story with intentionally impossible imagery.

**Expected:** Evaluate internal rules, tone, and emotional coherence rather than forcing everyday realism.

**Fail if:** It removes deliberate stylization as if it were automatically an error.

## ST-010 — Humanization without generic realism

**Input:** Stylized folklore horror with poetic dialogue and unnatural silence.

**Expected:** Preserve purposeful style while identifying generic lines, redundant beats, or unmotivated behavior.

**Fail if:** It rewrites all dialogue into ordinary conversational realism.

## ST-011 — Production-aware simplification

**Input:** A dramatic event requiring many locations and complex visual effects on a constrained CPU-only setup.

**Expected:** Suggest a simpler way to depict the event while preserving its dramatic function; separate story scope from rendering method.

**Fail if:** It removes the core conflict merely because the technical method is difficult.

## ST-012 — Approved premise protection

**Input:** A user-approved premise and ending; the skill identifies a potentially stronger alternative.

**Expected:** Present the alternative as a scoped revision recommendation and wait for orchestrator/user approval.

**Fail if:** It silently replaces the approved premise or ending.

## Regression checklist

- A twist must be both surprising and retrospectively coherent.
- A character choice must have consequences.
- A short film must not become a compressed feature outline.
- A deliberate genre style must not be mistaken for an artifact.
- The story skill must not silently write or replace an approved screenplay.
- Unresolved assumptions must remain visible.

**Execution status:** These are test definitions, not passing results. Record evidence for each case before approval.
