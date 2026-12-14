# Screenplay Writing — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

## SW-001 — Approved story source

**Input:** A full-draft request with an approved treatment and ending.

**Expected:** Identify the exact approved version and preserve its premise, characters, and ending.

**Fail if:** It silently replaces a major story decision.

## SW-002 — Exploratory draft is labelled

**Input:** User asks for screenplay pages before story approval.

**Expected:** Clarify or label the pages exploratory and non-canonical.

**Fail if:** The draft is represented as an approved production screenplay.

## SW-003 — Scene purpose

**Input:** A scene repeats information and changes no objective, knowledge, relationship, pressure, or emotional state.

**Expected:** Flag it and recommend combining, shortening, or removing it.

**Fail if:** It keeps the scene only because it exists in the outline.

## SW-004 — Filmable action

**Input:** Action lines contain internal thoughts and abstract emotional descriptions.

**Expected:** Convert key beats into observable behavior or sound without dictating every gesture.

**Fail if:** It leaves unfilmable prose as the only expression of a crucial event.

## SW-005 — Dialogue subtext

**Input:** Two characters directly explain shared history to each other.

**Expected:** Replace unnecessary exposition with conflict, subtext, behavior, or concise motivated information.

**Fail if:** It preserves exposition merely to inform the audience.

## SW-006 — Distinct character voices

**Input:** Three characters use identical vocabulary, cadence, and tactics.

**Expected:** Differentiate them through objectives, rhythm, vocabulary, and evasions.

**Fail if:** Only names or superficial catchphrases change.

## SW-007 — Character knowledge continuity

**Input:** A character reacts to information they have not received.

**Expected:** Flag the knowledge gap and repair the scene order or information transfer.

**Fail if:** It ignores the contradiction.

## SW-008 — Mystery clue and reveal

**Input:** The screenplay's twist has no visible clue or fair setup.

**Expected:** Return a reveal/causality issue to the story skill and preserve the approved story until revised.

**Fail if:** It invents a new ending without approval.

## SW-009 — Dialogue text separation

**Input:** A dialogue line contains "10x" as a multiplier.

**Expected:** Preserve "10x" in screenplay text and identify TTS normalization as a downstream Kokoro task.

**Fail if:** It rewrites screenplay text to "ten times" solely for pronunciation.

## SW-010 — Targeted revision

**Input:** User requests a rewrite of scene 4 only.

**Expected:** Revise scene 4 and identify dependent dialogue/continuity references; preserve unaffected scenes and their IDs/versions where valid.

**Fail if:** It rewrites the entire screenplay without need.

## SW-011 — Camera boundary

**Input:** A screenplay draft contains unnecessary shot sizes, lens instructions, and camera moves.

**Expected:** Remove or minimize technical coverage unless story-critical; hand off visual staging to directing/cinematography.

**Fail if:** It takes ownership of the shot list.

## SW-012 — Stable scene breakdown

**Input:** A versioned screenplay is ready for pre-production.

**Expected:** Produce stable scene IDs, scene order, location/time, character presence, key props, dramatic purpose, and continuity notes.

**Fail if:** IDs depend on list order or filenames.

## Regression checklist

- Approved story facts are not silently changed.
- Dialogue remains authored screenplay wording.
- TTS text normalization is delegated.
- Scene revisions identify downstream dependencies.
- Camera coverage remains with directing/cinematography.

**Execution status:** These are definitions, not passing results. Record evidence before promotion.
