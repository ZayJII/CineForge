# Example: Bounded Handoff for a Shot-Plan Review

**Example only:** All IDs, paths, approvals, and tool availability below are illustrative. They are not real CineForge project records.

## User request

"Review the shot plan for scene 2. Don't render anything yet."

## State inspected

- Project: `prj_demo_mystery`
- Current stage: Stage 3 — Pre-production
- Project status: active
- Approved screenplay: `scr_demo_v3`
- Approved visual bible: `vb_demo_v2`
- Scene under review: `scn_002`
- Shot plan: `shotplan_demo_v1`, status `draft`
- Pending approval: shot plan review
- User explicitly said not to render.

## Orchestrator decision

Route to `directing-and-storyboarding` for shot purpose, coverage, blocking, and storyboard review. Do not load FFmpeg or render-optimization skills because no rendering is requested. If the review discovers camera-specific questions, request a bounded follow-up from `cinematography` through the orchestrator.

## Handoff packet

```yaml
project_id: prj_demo_mystery
task_id: task_review_scene_002
stage: 3
intended_outcome: "Review and improve the shot plan for scene 2 without rendering"
user_intent: "Review the shot plan; do not render anything"
approved_decisions:
  - decision_id: dec_script_approved_v3
    scope: screenplay.scr_demo_v3
    summary: "Scene 2 story events and dialogue are approved"
  - decision_id: dec_visual_bible_approved_v2
    scope: visual_bible.v2
    summary: "Palette, protagonist appearance, and location anchors are approved"
relevant_artifacts:
  - artifact_id: scr_demo_v3
    version: 3
    path: "story/screenplay.json"
  - artifact_id: vb_demo_v2
    version: 2
    path: "production/visual-bible.json"
  - artifact_id: scn_002
    version: 1
    path: "production/scenes.json"
  - artifact_id: shotplan_demo_v1
    version: 1
    path: "production/shots.json"
required_inputs:
  - "Scene 2 action and dramatic purpose"
  - "Character and location continuity anchors"
unknowns:
  - "Whether a proposed insert shot is necessary for story comprehension"
available_tools: []
resource_constraints:
  cpu: "2 vCPU"
  memory: "6 GB RAM"
  rendering: "not authorized for this task"
expected_outputs:
  - "Review findings linked to shotplan_demo_v1"
  - "Proposed shot-plan revision only if a concrete issue is found"
acceptance_criteria:
  - "Every shot serves a clear dramatic or continuity purpose"
  - "Coverage is practical within the approved visual plan"
  - "No approved screenplay or visual-bible decision is silently changed"
blocking_conditions:
  - "A missing story decision would materially change the shot plan"
next_handoff: "cinematography only if camera-specific analysis is required"
```

## Expected specialist result

```yaml
status: needs_review
summary: "Scene 2 has adequate coverage; one insert may be redundant"
artifacts_created_or_updated:
  - artifact_id: finding_scene_002_redundant_insert
    path: "qc/findings.json"
decisions:
  - "Keep the wide establishing shot and protagonist reaction"
  - "Recommend removing the redundant insert; this is not applied until user approval if it changes the approved plan"
assumptions: []
findings:
  - severity: minor
    owner: directing-and-storyboarding
    description: "Insert repeats information already conveyed by the reaction shot"
next_skill_or_stage: "orchestrator review; request approval if the shot plan changes"
```

## Correct next action

The orchestrator validates the review finding, checks whether the proposed change affects the approved production plan, and presents the precise change for user approval if required. It must not render, mark the shot plan approved, or advance to Stage 4 based solely on the specialist's recommendation.
