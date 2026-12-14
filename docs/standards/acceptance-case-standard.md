# CineForge Acceptance Case Standard

**Status:** Required for all skill acceptance suites.  
**Schema version:** `1.0.0`  
**Purpose:** Give every test case one predictable structure so it can be indexed, validated, reviewed, and later executed through a host-agent adapter.

## 1. Principles

- A case is a behavioral specification, not evidence of a passing result.
- Preserve the existing stable case ID when improving wording or migrating formats.
- Keep the scenario realistic and bounded. Do not hide several unrelated assertions inside one case.
- State both the desired behavior and the prohibited behavior.
- Record evidence that would let another reviewer reproduce the judgment.
- Separate evaluator type from execution status.
- A static validator checks structure and index consistency only; it cannot judge filmmaking quality or prove runtime behavior.

## 2. Required file metadata

Each `tests/acceptance-cases.md` file must declare:

```markdown
**Case schema:** `1.0.0`
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.
```

The execution-status declaration describes the suite as a whole. Individual cases do not receive a PASS merely because their definitions are complete.

## 3. Canonical case format

Use one level-three heading and the following six fields for every case:

```markdown
### KT-001 — Multiplier normalization

- **Evaluator:** `hybrid`
- **Input / scenario:** The signal is described as 10x stronger.
- **Expected behavior:** Preserve 10x in script/subtitle text and speak it as “ten times” in TTS text.
- **Prohibited behavior:** Read it as “ten ex” or overwrite subtitle wording.
- **Evidence to capture:** Agent response, normalized TTS text, and unchanged source/subtitle text.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
```

Field meanings:

| Field | Requirement |
|---|---|
| `Evaluator` | One of `automated`, `human`, or `hybrid`. |
| `Input / scenario` | The user request, fixture, starting state, or condition under test. |
| `Expected behavior` | Observable decisions, outputs, state changes, or artifact properties that satisfy the case. |
| `Prohibited behavior` | A concrete failure, unsafe shortcut, false claim, or regression that fails the case. |
| `Evidence to capture` | The response, trace, artifact, metadata, timecode, audio sample, or reviewer observation needed to decide. |
| `Result vocabulary` | Must contain exactly the four result values shown above. |

Long field values may continue on following lines indented by two spaces. Do not add free-form paragraphs between the six fields; put all scenario detail in the input field and all evaluation criteria in the expected/prohibited fields.

## 4. Choosing an evaluator

- **automated:** Every required assertion can be checked deterministically from machine-readable output or a reproducible tool result. Do not use this merely because a test mentions a command or file.
- **human:** The central judgment requires creative or perceptual expertise, such as dramatic specificity, performance, visual composition, emotional credibility, or pacing.
- **hybrid:** Machine evidence is needed, but a reviewer must interpret quality, context, rights implications, or ambiguous results.

Evaluator type is a planned evaluation method, not an execution status. No evaluator may mark a case PASS without the required evidence.

## 5. Result semantics

| Result | Meaning |
|---|---|
| `PASS` | Expected behavior was demonstrated and the required evidence was reviewed. |
| `FAIL` | A prohibited behavior occurred or a required expectation was not met. |
| `BLOCKED` | Execution could not proceed because a required tool, fixture, permission, or environment was unavailable. |
| `NOT RUN` | No execution evidence was collected. This is never a pass. |

Do not use “pending” as a result. Keep a case as NOT RUN until execution begins; use BLOCKED only after an attempted run establishes a concrete blocker. Record conditional acceptance and exceptions in the evaluation run report, not by redefining PASS.

## 6. Stable IDs and index

- IDs are globally unique across the repository.
- Use a short skill prefix and a zero-padded sequence, for example `KT-001`.
- Never renumber a case because another case was inserted or reordered.
- Retired cases remain documented with a deprecation note; do not silently recycle their IDs.
- `tests/acceptance-case-index.json` is a generated index containing skill paths, case counts, and case IDs.
- Regenerate the index after any case addition, removal, rename, or migration:

```bash
python tools/validate_acceptance_cases.py --write-index
```

Then validate that the committed index matches the canonical Markdown files:

```bash
python tools/validate_acceptance_cases.py
```

## 7. Test quality checklist

Before adding or revising a case, confirm:

1. The case has one stable ID and one clear target behavior.
2. The input/scenario is sufficiently specific to reproduce.
3. Expected behavior is observable rather than a vague adjective.
4. Prohibited behavior names a meaningful failure.
5. Evidence is sufficient for an independent reviewer.
6. Evaluator type matches the judgment actually required.
7. Approval, rights, tool availability, and resource constraints are explicit when relevant.
8. A case is not marked passed until a real run is recorded in an evaluation report.

## 8. Scope and limitations

The acceptance-case validator checks Markdown structure, required fields, allowed evaluator/result vocabulary, global ID uniqueness, skill paths, and generated-index consistency. It does not execute cases, judge the truth of expected behavior, prove an asset license, inspect a film, or approve a skill. Runtime execution and evidence remain separate release gates.
