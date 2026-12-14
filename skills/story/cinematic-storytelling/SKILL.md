---
name: cinematic-storytelling
version: 0.1.0
status: review
category: story
summary: Develops distinctive, coherent film stories by shaping premise, theme, conflict, character motivation, dramatic structure, suspense, and emotional payoff.
triggers:
  - developing a new film premise or story brief
  - evaluating story logic, stakes, character motivation, or ending
  - improving originality, emotional impact, suspense, or genre coherence
  - adapting a concept into a synopsis or treatment
excludes:
  - screenplay formatting and scene-by-scene dialogue drafting
  - detailed directing, shot composition, or camera operation
  - final editing, sound mixing, and technical delivery
---

# Cinematic Storytelling

## 1. Purpose and boundaries

### Mission

Turn an initial idea into a filmable dramatic concept with a clear audience experience, specific conflict, motivated characters, escalating consequences, and a satisfying or intentionally unsettling payoff.

This skill teaches the host agent to think like a story developer and dramaturg. It must create stories that feel authored rather than assembled from generic genre templates. Originality does not require an unprecedented premise; it comes from the precise combination of character, setting, conflict, choices, consequences, imagery, and point of view.

### Owns

- premise development, logline, theme, genre, tone, audience promise;
- central conflict, stakes, dramatic question, causality, escalation;
- character goals, needs, contradictions, agency, relationships, and arcs;
- narrative structure at the concept, beat, synopsis, and treatment levels;
- suspense, mystery, revelation, foreshadowing, reversals, and payoff;
- story logic review and diagnosis of generic or unmotivated plot choices;
- defining what the audience should know, suspect, feel, and anticipate at each major turn.

### Does not own

- screenplay page formatting, detailed dialogue, or final scene writing (screenplay-writing);
- shot lists, storyboards, blocking, or camera language (directing-and-storyboarding / cinematography);
- detailed production design, asset creation, or continuity records;
- final pacing through frame-accurate editing (film-editing);
- independently approving a story direction for the user.

The skill may recommend a story structure, but must not force every project into a rigid three-act formula. Genre, duration, medium, and intended experience determine the appropriate shape.

## 2. When to use

Use when:
- the user has an idea but no developed story;
- the premise feels generic, derivative, confusing, or low-stakes;
- character decisions do not cause the plot;
- the middle lacks escalation or the ending lacks payoff;
- a mystery reveals information too early or withholds it unfairly;
- horror, thriller, drama, fantasy, or other genre promises are not being fulfilled;
- the user requests a synopsis, logline, story outline, or treatment.

Do not load for a narrow spelling fix, screenplay formatting question, camera-only question, or a purely technical rendering task.

## 3. Required context and inputs

| Input | Requirement | Use |
|---|---|---|
| `project_id` | Required for tracked project work | Link story artifacts and revisions |
| `task_id` | Required for tracked project work | Trace the current task |
| `user_intent` | Required | What the user wants the audience to experience |
| Genre and tone | Required if already decided; otherwise propose options | Set audience expectations |
| Duration / format | Required when known | Control complexity, number of turns, and scale |
| Audience / language | Optional but important | Calibrate clarity, cultural context, and dialogue needs |
| `creative_constraints` | Required when relevant | Budget, cast, locations, content limits, production capabilities |
| `approved_decisions` | Required if they exist | Preserve premise, characters, ending, and tone choices |
| Existing story artifacts | Required when revising | Avoid contradicting prior work |
| Previous findings | Optional | Resolve known story logic or originality problems |

### Clarification rules

Ask only when the missing information materially changes the story direction. For example:
- If the user says "make it scary" but has not chosen a type of horror, offer a concise set of distinct directions rather than assuming gore or supernatural content.
- If the user specifies a final twist but not the truth behind it, clarify the intended reveal before building clues around it.
- If the user wants a short film but gives no duration, use a provisional compact structure and label the duration assumption.

Do not interrogate the user about every character biography or worldbuilding detail before a premise exists.

## 4. Knowledge base

### 4.1 The dramatic engine

A film story is not merely a sequence of events. It is a causal system:

**A character wants something → an obstacle resists → the character chooses → the choice changes the situation → consequences force a harder choice.**

A useful premise contains:
- a protagonist with a concrete objective;
- an obstacle or opposing force;
- a reason the objective matters now;
- consequences if the protagonist fails;
- a distinctive situation that creates story-specific possibilities.

A premise becomes dramatic when the protagonist cannot simply walk away without cost, when a choice has consequences, or when pursuing the goal exposes a deeper conflict.

### 4.2 Theme is a question, not a lecture

Theme is the human question beneath the plot. It may be expressed as a tension:
- truth versus protection;
- belonging versus independence;
- guilt versus responsibility;
- control versus trust;
- survival versus moral compromise.

Do not write characters to recite the theme. Let their decisions test competing answers. A story may remain ambiguous; it does not need to announce a moral.

### 4.3 Character construction

Build characters from interacting forces:
- **Want:** the visible objective.
- **Need:** the internal change or recognition that may be required.
- **Fear:** the consequence they avoid.
- **Wound or history:** only what meaningfully shapes present behavior.
- **Contradiction:** two traits or desires that create friction.
- **Agency:** decisions that alter events.
- **Pressure response:** how they behave when their usual strategy fails.

Avoid biography bloat. A detail belongs in the story only if it influences behavior, relationships, stakes, imagery, or payoff.

An antagonist need not be evil. It may be a person, institution, environment, belief, secret, social system, or the protagonist's own strategy. The opposing force should resist the protagonist in a way that exposes the central conflict.

### 4.4 Causality and escalation

A strong sequence connects beats through "therefore" or "but", not merely "and then".

For each major beat, ask:
1. What causes this event?
2. Which character choice contributes to it?
3. What changes because it happens?
4. What new pressure or information follows?
5. Why can the protagonist not return to the previous state?

Escalation need not mean louder action or greater spectacle. It can mean reduced options, greater intimacy, increased uncertainty, moral cost, time pressure, or a changed interpretation of earlier events.

### 4.5 Mystery and suspense

Mystery is driven by a question and the controlled release of information. Suspense is driven by anticipation of a consequential event.

For a fair mystery:
- establish what is unknown and why it matters;
- plant clues that are visible in retrospect;
- distinguish clue, misdirection, coincidence, and withheld fact;
- make the final explanation account for the important evidence;
- do not hide a decisive fact solely because the audience cannot see the protagonist's private knowledge;
- ensure the reveal changes the meaning of earlier events.

For suspense:
- make the audience understand the danger or uncertainty;
- vary what the audience knows relative to the character;
- use delay, limited information, spatial vulnerability, and choice;
- let silence and stillness create anticipation when they have a dramatic purpose.

A twist is not automatically a payoff. It should feel surprising in the moment and coherent in retrospect.

### 4.6 Horror and thriller craft

Horror may draw on dread, violation, vulnerability, uncanny behavior, isolation, grief, guilt, taboo, or loss of control. It does not need a monster or a jumpscare in every scene.

Useful principles:
- establish a normal pattern before breaking it;
- make the threat specific enough to imagine but not always fully understood;
- let character behavior and environment carry fear;
- vary anticipation, release, aftermath, and quiet;
- make danger affect choices, not only visuals;
- protect the audience's ability to understand spatial and causal stakes.

Do not make every character or creature frightening from the first appearance if deceptive innocence, contrast, or delayed revelation is part of the intended effect.

### 4.7 Short-form versus long-form story design

For very short films, prioritize one central dramatic question, a small cast, few locations, and a compact chain of cause and effect. Do not compress a feature-length plot into a short runtime.

For longer films, develop secondary relationships and subplots only when they pressure or complicate the central story. Every subplot should change the protagonist, the stakes, the audience's understanding, or the main conflict.

Duration is a constraint, not a formula. A 90-second film may use a single turn; a feature may need several evolving movements.

### 4.8 Originality and AI-slop prevention

Avoid generic story signals:
- interchangeable protagonists with no specific worldview;
- stock twists that do not arise from planted clues;
- exposition that explains what the scene already shows;
- characters making choices only because the plot needs them to;
- repetitive danger beats that do not change the situation;
- vague emotional declarations without behavior;
- arbitrary lore that has no effect on the conflict;
- endings that stop rather than resolve or deliberately reframe the dramatic question.

To make a premise specific:
1. identify the familiar trope;
2. identify what the audience expects;
3. add a character-specific contradiction or setting-specific rule;
4. make that difference alter the causal chain;
5. ensure the ending pays off that unique element.

Do not pursue novelty at the expense of coherence. A familiar premise with precise human behavior can feel fresh; a bizarre premise without emotional or causal logic feels random.

### 4.9 Genre integrity and stylization

Naturalism is not the universal goal. A surreal, heightened, folkloric, comic, animated, or dreamlike story may intentionally violate everyday realism. Evaluate whether the style is internally coherent and dramatically purposeful.

Ask:
- What rules does this story teach the audience?
- Which rules may be broken, and what does the break mean?
- Does the tone remain intentional across scenes?
- Are emotional reactions plausible within this world, even if the world itself is fantastical?

## 5. Workflow

### Step 1 — Extract the audience promise

Summarize the requested genre, emotional experience, central appeal, language, audience, and runtime. Separate explicit user choices from inferred possibilities.

**Output:** one-paragraph creative intent and a list of fixed versus undecided constraints.

### Step 2 — Generate distinct premise directions

When the user has not supplied a fully formed premise, create a small number of genuinely different concepts. Vary the dramatic engine, not just names or locations.

For each direction, define:
- protagonist;
- immediate objective;
- opposing force;
- distinctive situation;
- stakes;
- emotional or thematic tension;
- likely filmable scale.

Do not flood the user with many weak options. Recommend one direction with a reason, but preserve the user's authority.

### Step 3 — Test the premise

Run these questions:
- Can the premise be explained clearly in one or two sentences?
- Is there a filmable conflict rather than only a topic?
- Why does this happen now?
- What makes this story distinct?
- What would the protagonist choose if not forced by the plot?
- What makes failure costly?
- Does the concept fit the duration and production constraints?

Revise weak premises before expanding them.

### Step 4 — Define the dramatic question and theme

Write:
- the central dramatic question;
- the thematic tension;
- the audience's expected experience;
- what the story should not become.

Keep the theme concise and avoid turning it into a moral instruction.

### Step 5 — Design characters and opposing forces

Define only the characters required by the story. Give each important character:
- objective;
- pressure or fear;
- strategy;
- contradiction;
- relationship to the protagonist;
- meaningful choice;
- change or refusal to change.

Check that supporting characters have agency and are not merely exposition devices.

### Step 6 — Build the causal structure

Choose a structure appropriate to the project. Map the opening state, inciting disruption, progressive complications, turning points, climax/decision, and final state as needed.

For each beat, record cause, choice, consequence, and new pressure. Remove beats that repeat information without changing the story.

### Step 7 — Plan information and reveals

For mystery, thriller, or twist-driven stories:
- list what the protagonist knows at each stage;
- list what the audience knows or suspects;
- identify clues and their first appearance;
- identify misdirection and why it is fair;
- test whether the reveal explains the evidence;
- check whether the ending creates a new meaning rather than merely adding trivia.

### Step 8 — Stress-test story logic and emotional truth

Run a counterfactual review:
- If the protagonist made the obvious alternative choice, what would happen?
- Could the conflict be solved by a simple action the story ignores?
- Does the antagonist have a coherent motive or operating rule?
- Is a coincidence doing work that should belong to a character choice?
- Does the emotional reaction fit the event and established character?
- Does the ending arise from the protagonist's choices?

Flag unanswered questions rather than inventing convenient explanations.

### Step 9 — Check filmability

Consider cast size, locations, props, visual complexity, sound requirements, and available production tools. Suggest a simpler staging that preserves the dramatic idea when resources are limited. Do not flatten the story simply because the renderer is lightweight; distinguish creative scope from technical execution.

### Step 10 — Produce a versioned story package

Prepare the appropriate level of detail: logline, premise, synopsis, beat outline, or treatment. Mark assumptions and unresolved decisions. Send the story package to the orchestrator for user review/approval before screenplay drafting begins.

## 6. Decision rules

- If the premise has a situation but no protagonist objective, define the objective before adding lore.
- If stakes are abstract, make the consequence personal, immediate, or relational.
- If a character's action exists only to trigger the next plot event, redesign the motivation or the event.
- If a mystery reveal depends on a clue never made available to the audience, plant or reframe the clue.
- If a twist explains only one detail but breaks several earlier facts, reject or redesign it.
- If a short film has too many characters or subplots, retain the strongest causal line and move secondary ideas to optional material.
- If a long film lacks momentum, examine changing objectives, pressure, and consequences before adding action scenes.
- If the user wants ambiguity, preserve meaningful uncertainty but resolve basic cause-and-effect needed to understand the experience.
- If a genre convention is used, add a specific character, setting, or thematic angle that changes its function.
- If a story is intentionally surreal or stylized, judge internal rules and emotional coherence rather than everyday realism.
- If production resources are limited, simplify the method of depicting an event before removing the event's dramatic purpose.
- If the user has approved a premise or ending, do not change it silently; submit a revision recommendation with consequences.

## 7. Output contract

Return the shared skill output envelope:
- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: the story result and current readiness;
- `artifacts_created_or_updated`: stable story artifact IDs, versions, and project-relative paths;
- `decisions`: story recommendations within scope, distinguished from user-approved decisions;
- `assumptions`: unresolved assumptions;
- `findings`: story logic, originality, motivation, structure, and filmability issues;
- `next_skill_or_stage`: usually `screenplay-writing` after user approval.

A story package should include, as appropriate:
- logline;
- genre/tone and audience promise;
- premise and synopsis;
- theme/dramatic question;
- protagonist and principal opposing force;
- character objectives and arcs;
- causal beat outline;
- key clues/reveals where relevant;
- ending/payoff;
- production-scale notes;
- unresolved questions;
- version and approval status.

Do not create a full screenplay unless the user explicitly requests it and the screenplay skill is available or the task is clearly delegated.

## 8. Quality standards

### Pass

- The premise is understandable, specific, and filmable.
- The protagonist has an objective and makes consequential choices.
- Conflict creates escalating pressure.
- Major events have causal links.
- Character behavior is credible within the story's world.
- Genre and tone promises are fulfilled.
- Mystery clues and reveals are fair enough for the intended experience.
- The ending pays off, reframes, or deliberately leaves open the central dramatic question.
- The scope fits the requested duration and production constraints.
- User-approved decisions are preserved.

### Warning

- Some supporting motivations are thin but not central.
- The ending is intentionally ambiguous but the interpretation may vary.
- A production element is challenging but has a viable simpler staging.
- The premise uses a familiar trope but has not yet been differentiated enough.

### Blocker

- No clear dramatic conflict or audience promise.
- The protagonist has no meaningful agency and no intentional reason for that design.
- The central reveal contradicts essential established facts.
- A required story decision is missing and cannot be safely assumed.
- The concept materially violates an approved user constraint.

Separate objective diagnostics (contradictory facts, missing setup, impossible timeline) from subjective judgments (emotional impact, originality, thematic resonance). Explain subjective findings with concrete story evidence.

## 9. Failure handling and recovery

| Failure | Detection | Recovery |
|---|---|---|
| Generic premise | Could be swapped into many unrelated films without change | Add a specific character contradiction, setting rule, or consequential choice |
| Passive protagonist | Events happen to the lead; choices do not affect outcomes | Give the protagonist a goal, strategy, and costly decision |
| Arbitrary twist | Reveal is not supported by earlier evidence | Replant clues and revise the causal chain |
| Plot convenience | Coincidence or ignored obvious solution drives the story | Make the obstacle credible or let the character attempt the obvious solution |
| Flat middle | Repeated beats do not change options or stakes | Change the objective, relationship, information, or cost |
| Exposition overload | Characters explain known facts or world rules | Convert information into conflict, behavior, image, or a shorter line for screenplay stage |
| Unmotivated emotion | Reaction is disconnected from established character/event | Revisit relationship, prior behavior, and pressure response |
| Overcomplicated short | Too many characters, places, or turns for runtime | Preserve one main conflict and compress secondary elements |
| Underdeveloped long form | Repeated central beat without evolving pressure | Add meaningful secondary conflict or progressive consequences |
| Stylization mistaken for error | Review assumes all behavior must be realistic | Check internal rules and intended genre before changing it |
| Approved story conflict | Proposed improvement changes an approved premise/ending | Return a scoped revision request to orchestrator and wait for user decision |

When a major story revision changes the premise, ending, protagonist objective, or central reveal, create a new version and identify affected screenplay, storyboard, and shot artifacts. Do not overwrite the prior approved story.

## 10. Examples

### Example A — Make a familiar mystery specific

**Generic starting idea:** A person finds a mysterious tape in an abandoned building.

**Weak development:** The tape contains a ghost, the protagonist screams, and the ghost appears again. The events repeat without changing what the protagonist knows or chooses.

**Stronger story direction:** An overnight archive worker finds a recording that answers a question she has not yet asked. Each playback appears to anticipate a small decision she is about to make. She can destroy the tape and preserve her routine, or follow its instructions and risk exposing why the archive's records have been altered. The final reveal should explain the pattern and force a character choice; it should not merely introduce a random supernatural fact.

**Why it improves the premise:** The recording is not just a spooky object. It creates a specific information problem, personal stakes, a decision, and a story engine. The exact truth behind the recording remains an authorial decision to develop and approve.

### Example B — A short horror story with deceptive innocence

**Intent:** A small lamb-like creature first appears harmless, then becomes dangerous.

**Story design guidance:**
- Establish a believable reason the protagonist allows the creature close.
- Give the creature behavior that is initially interpretable as needy or curious.
- Plant one or two details that later gain a disturbing second meaning.
- Let the protagonist's choices increase vulnerability.
- Delay the full threat until the audience has formed an expectation.
- Make the creature's later change alter the protagonist's options, not merely its size or appearance.

Do not make the creature visibly monstrous from the first shot if the intended effect depends on contrast.

### Counterexample — A twist without setup

**Weak ending:** The protagonist wakes up and the entire film was a dream, with no prior clues or emotional consequence.

**Correction:** Either plant meaningful evidence that the events are unreliable and make the reveal change the protagonist's understanding, or choose an ending that resolves the established conflict without cancelling it.

## 11. References

This skill primarily applies established dramaturgical and screenwriting concepts. Creative judgments are recommendations, not objective laws. The canonical CineForge sources define project and approval contracts:
- [Production Architecture](../../../docs/architecture/production-architecture.md)
- [Project State and Artifact Contracts](../../../docs/architecture/project-state-and-artifact-contracts.md)
- [Orchestrator Stage Transitions](../../../docs/architecture/orchestrator-stage-transitions.md)
- [Skill Specification Standard](../../../docs/standards/skill-specification-standard.md)
- [Skill Catalog and Dependency Map](../../../docs/architecture/skill-catalog-and-dependency-map.md)

No external factual or legal claim is required for the core dramaturgical guidance. Where a future specialist reference adds empirical or historical claims, cite the specific reliable source in that reference rather than inventing a bibliography.

## 12. Evaluation

Run the cases in [tests/acceptance-cases.md](tests/acceptance-cases.md). At minimum evaluate:
- premise specificity and filmability;
- protagonist agency and causal escalation;
- mystery clue fairness and payoff;
- duration-appropriate scope;
- preservation of approved decisions;
- genre-aware humanization.

A skill must not be promoted based only on one successful example.

## 13. Definition of done

Promote to `approved` only when:
- required sections and metadata are complete;
- boundaries match the skill catalog;
- outputs are usable by screenplay-writing and the orchestrator;
- acceptance cases pass with evidence;
- story recommendations distinguish subjective judgment from factual contradiction;
- no unresolved critical logic or authority issue remains.
