# CineForge Skill Specification Standard

**Status:** Proposed standard — applies to new and revised CineForge skills.
**Purpose:** Make skills deep, consistent, interoperable, testable, and portable across host AI agents.
**Depends on:** [Production Architecture](../architecture/production-architecture.md).

## 1. What a CineForge skill is

A CineForge skill is a focused body of professional knowledge plus a repeatable method for applying it. It is not:
- a separate AI agent;
- a generic role prompt such as "act like a director";
- a tool wrapper with no domain knowledge;
- a long checklist detached from the production context;
- a claim that a capability exists when no available tool can perform it.

A skill should improve the host agent's decisions and work quality in one bounded area. It may recommend or invoke tools when available, but must remain useful as knowledge even when a particular tool is unavailable.

## 2. Design principles

1. **One clear responsibility:** a skill has a defined problem domain and does not duplicate another skill's ownership.
2. **Deep, actionable knowledge:** explain the principles behind decisions, not just commands to follow.
3. **Context-aware judgment:** recommendations depend on genre, scene intent, audience, constraints, and approved project decisions.
4. **Portable instructions:** do not assume a specific AI vendor, model, hidden API, or orchestration framework.
5. **Tool honesty:** distinguish what the agent can reason about from what a local tool can actually execute or verify.
6. **Minimal context loading:** keep the main skill file focused; move large references and examples into supporting files.
7. **Explicit interfaces:** define required inputs, produced outputs, dependencies, and handoff expectations.
8. **Recoverable work:** preserve source material and explain how to handle failure or revision.
9. **Evidence-aware claims:** cite reliable references for technical or legal claims; label subjective creative guidance as judgment.
10. **Evaluable quality:** every skill needs tests or review cases that demonstrate whether it works.

## 3. Directory and file convention

Each skill lives in its own kebab-case directory:

```text
skills/
  <category>/
    <skill-name>/
      SKILL.md
      references/
      examples/
      tests/
```

- `SKILL.md` is the entry point and must be readable on its own.
- `references/` contains deeper domain material that should be loaded only when needed.
- `examples/` contains representative good/bad cases and worked examples.
- `tests/` contains evaluation cases, expected behavior, and regression checks.
- Do not create empty folders just to satisfy the template. Add supporting folders when there is real content.
- A skill may initially consist of only `SKILL.md` if its scope is small.

## 4. Required skill metadata

The beginning of `SKILL.md` must contain a compact metadata block. Use YAML frontmatter where the host platform supports it; otherwise preserve the same fields as a plain Markdown metadata section.

Required fields:

| Field | Meaning |
|---|---|
| `name` | Stable kebab-case skill identifier |
| `version` | Skill specification version, starting at `0.1.0` |
| `status` | `draft`, `review`, `approved`, or `deprecated` |
| `category` | Skill family such as `core`, `story`, `visual`, `audio`, `assets`, `engineering`, or `delivery` |
| `summary` | One-sentence responsibility |
| `triggers` | Tasks or conditions that should activate the skill |
| `excludes` | Adjacent tasks that belong to another skill |

Optional fields may include owners, tags, compatible tool names, and references. Do not put secrets, user-specific private data, or environment credentials in metadata.

## 5. Required content structure

Every skill must contain the following sections. A section may explicitly say "not applicable" with a reason; it must not be silently omitted.

### 5.1 Purpose and boundaries
Explain the skill's responsibility, the problems it solves, and what it must leave to other skills.

### 5.2 When to use
List clear activation triggers and situations where the skill should not be loaded. Include relevant stage or artifact conditions.

### 5.3 Required context and inputs
Identify:
- mandatory inputs;
- optional inputs;
- upstream decisions that must already be approved;
- assumptions that must be checked;
- missing information that should trigger a clarification rather than a guess.

### 5.4 Knowledge base
Provide substantive domain knowledge: terminology, principles, accepted practices, trade-offs, common patterns, and relevant exceptions. Explain why a rule exists where that improves judgment.

### 5.5 Workflow
Give an ordered, practical procedure. Each step should state its purpose, the action or analysis required, and the expected result. Include review points for expensive or irreversible work.

### 5.6 Decision rules
Describe how to choose between alternatives. Use conditional rules tied to observable context. Avoid vague instructions such as "make it cinematic" without defining what cinematic intent means in the task.

### 5.7 Output contract
Define the deliverables, their structure, required fields, status, and handoff destination. Outputs should be concise enough for downstream skills but detailed enough to preserve decisions.

### 5.8 Quality standards
Define pass conditions, warning conditions, and blocking defects. Separate objective checks from subjective creative review.

### 5.9 Failure handling and recovery
Describe likely failure modes, how to detect them, the safest recovery path, and which downstream artifacts need to be rechecked.

### 5.10 Examples
Include at least one representative worked example for substantial skills. Where practical, include a counterexample showing a common failure and how to correct it.

### 5.11 References
List reliable sources used for technical, factual, legal, or specialist claims. Include titles and URLs where available, access dates for changing sources, and notes where a reference supports only part of a claim. Do not invent citations.

### 5.12 Evaluation
Define normal, edge, failure, and regression cases using the [CineForge Acceptance Case Standard](acceptance-case-standard.md). Every case must state its input/scenario, expected behavior, prohibited behavior, evidence, and evaluator type.

## 6. Input and output contract

Skills exchange structured information through the host agent and canonical project artifacts. They must not assume direct function calls between skills.

### Input envelope

A skill should identify the relevant subset of this logical input envelope:

- `project_id`
- `task_id`
- `stage`
- `user_intent`
- `creative_constraints`
- `approved_decisions`
- `relevant_artifact_ids`
- `available_tools`
- `resource_constraints`
- `previous_findings`

Not every skill requires every field. Mark each field as required, optional, or unused in that skill's input section. If a required field is missing, ask for it or report the blocker; do not invent it.

### Output envelope

Every skill should return a result that the host agent can interpret consistently:

- `status`: `complete`, `needs_review`, `blocked`, or `failed`;
- `summary`: concise result;
- `artifacts_created_or_updated`: stable artifact IDs and paths, if any;
- `decisions`: recommendations or decisions made within the skill's authority;
- `assumptions`: assumptions that remain unverified;
- `findings`: warnings, defects, or unresolved questions;
- `next_skill_or_stage`: suggested next handoff, if known.

This is a logical contract, not a requirement to emit literal JSON in every conversation. A host agent may adapt the representation, but it must preserve the meaning of the fields.

## 7. Authority and approval boundaries

A skill may make recommendations within its defined expertise. It may not silently:
- override a user-approved creative decision;
- change the project's genre, story, character identity, or visual bible;
- replace a selected asset with one having different licensing or story implications;
- waive a blocking quality or rights issue;
- claim a render, download, test, or validation succeeded without evidence.

When a recommendation conflicts with an approved decision, report the conflict and explain the trade-off. The host agent obtains user approval where the production architecture requires it.

## 8. Tool-use rules

- Declare the purpose of each required or optional tool.
- State what capability is expected from the tool and what evidence confirms success.
- Provide a fallback when a tool is unavailable.
- Never invent tool names, command-line flags, API behavior, model features, or output files.
- Prefer FFmpeg/ffprobe for media operations and Python for orchestration.
- Respect the target CPU/RAM limits; avoid unnecessary concurrency and full-frame in-memory processing.
- A tool result is not automatically a quality pass. Inspect the produced artifact or validation report.
- Keep tool execution separate from creative approval.

## 9. Skill boundaries and collaboration

- One skill owns one primary responsibility.
- Shared concepts should be defined once in the most appropriate canonical skill or reference, then linked from others.
- Skills may consume outputs from other skills but must not rewrite those outputs without declaring a revision.
- The orchestrator resolves ordering and handoffs; specialist skills should not independently launch unrelated production branches.
- Avoid circular dependencies. If two skills need each other's output, define an explicit sequence and a limited feedback loop.
- Do not create a separate skill for every tiny checklist. Combine tightly related capabilities when their workflows and ownership are naturally shared.

## 10. Context and reference management

- Keep `SKILL.md` focused on essential expertise and the execution path.
- Move extensive taxonomies, technical tables, and research notes into references.
- Load only the reference sections needed for the current task.
- Prefer concise summaries with links to deeper material over duplicating the same knowledge across skills.
- Record source dates for information that can change, including software versions, license terms, and service capabilities.
- If references conflict, prefer authoritative and current sources, explain the conflict, and avoid presenting uncertainty as fact.

## 11. Versioning and change control

Use semantic versioning for skill behavior:
- **Major:** incompatible change to inputs, outputs, authority, or workflow.
- **Minor:** backward-compatible new capability or meaningful guidance.
- **Patch:** clarification, correction, or example/reference update without changing the contract.

A skill promoted to `approved` must have:
- complete required sections;
- reviewed boundaries and dependencies;
- at least one meaningful evaluation case;
- no unresolved critical factual or technical claims;
- a clear version and change history.

When a skill changes, rerun its tests and any downstream regression tests affected by its output contract.

## 12. Evaluation rubric

Score each dimension from 0 to 3:

| Score | Meaning |
|---|---|
| 0 | Missing, incorrect, or unsafe |
| 1 | Present but generic, incomplete, or unreliable |
| 2 | Useful and mostly correct; minor gaps remain |
| 3 | Specific, reliable, actionable, and well-tested |

Evaluate:
- domain depth and factual reliability;
- clarity of responsibility and boundaries;
- input handling and uncertainty management;
- workflow completeness and practicality;
- decision quality and context sensitivity;
- output usefulness to downstream work;
- quality standards and defect detection;
- failure recovery;
- tool honesty and resource awareness;
- examples, references, and test coverage.

A skill cannot be marked approved if any dimension scores 0, or if a critical safety, licensing, or tool-honesty issue remains. A high average score does not compensate for a critical failure.

## 13. Definition of done

A skill is ready for implementation use only when:
- its responsibility does not overlap ambiguously with another skill;
- required context and missing-input behavior are explicit;
- the knowledge base teaches sound decisions, not only generic advice;
- the workflow can be followed by the host agent;
- outputs can be consumed by the next stage;
- authority and approval limits are clear;
- technical claims are verified or labeled uncertain;
- failure and recovery paths are described;
- examples and evaluation cases exist;
- the skill passes the evaluation rubric.

**Implementation note:** This standard defines the content and interface contract. It does not prescribe a specific agent framework, plugin format, or runtime loader.
