# Screenplay Writing — Design Audit

**Skill version:** 0.1.0  
**Audit type:** Static specification and catalog-consistency audit  
**Result:** 15 / 15 static checks passed  
**Status:** Keep skill in `review`; runtime tests remain pending.

## Checks

| # | Check | Result |
|---:|---|---|
| 1 | Required metadata | PASS |
| 2 | All 13 required skill sections | PASS |
| 3 | Responsibility and boundaries match catalog | PASS |
| 4 | Shared input envelope | PASS |
| 5 | Screenplay craft knowledge coverage | PASS |
| 6 | Ordered workflow and approval handoff | PASS |
| 7 | Decision rules and quality gates | PASS |
| 8 | Shared output envelope | PASS |
| 9 | Failure handling and recovery | PASS |
| 10 | Worked example | PASS |
| 11 | 12 unique acceptance cases | PASS |
| 12 | Critical regression coverage | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime test status disclosed honestly | PASS |
| 15 | No unsupported execution claims | PASS |

## Coverage

The skill covers filmable action, scene purpose, scene construction, dialogue voice and subtext, exposition, mystery/reveal logic, screenplay economy, continuity, stable scene IDs, versioning, and downstream text integrity.

The screenplay skill owns authored `script_text`. It does not rewrite dialogue for Kokoro pronunciation; `subtitle_text` and `tts_text` remain separate downstream representations.

## Open runtime work

- Execute all 12 acceptance cases.
- Validate handoff into directing/storyboarding.
- Verify stable scene IDs and scene-to-shot dependencies in a real project-state fixture.
- Test a scene-only revision and confirm unaffected scenes remain valid.

**Promotion decision:** remain `review` until runtime evidence is recorded.
