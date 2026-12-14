# Directing and Storyboarding — Design Audit

**Skill version:** 0.1.0  
**Audit type:** Static specification and catalog-consistency audit  
**Result:** 15 / 15 static checks passed  
**Status:** Keep skill in `review`; runtime tests remain pending.

## Checks

| # | Check | Result |
|---:|---|---|
| 1 | Required metadata | PASS |
| 2 | All 13 required sections | PASS |
| 3 | Responsibility and boundaries match catalog | PASS |
| 4 | Required context and approved screenplay input | PASS |
| 5 | Directing knowledge coverage | PASS |
| 6 | Ordered workflow and cinematography handoff | PASS |
| 7 | Decision rules and pass/warning/blocker criteria | PASS |
| 8 | Shared output envelope | PASS |
| 9 | Failure handling and recovery | PASS |
| 10 | Worked example | PASS |
| 11 | 10 unique acceptance cases | PASS |
| 12 | Continuity, coverage, constraints, and canon regressions | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime test status disclosed honestly | PASS |
| 15 | No unsupported execution claims | PASS |

## Coverage

The skill defines scene intention, blocking, spatial continuity, performance tactics, visual beats, storyboard communication, purposeful coverage, and constraint-aware staging. Technical camera decisions remain with cinematography.

## Open runtime work

- Execute all 10 acceptance cases.
- Validate handoff from an approved screenplay into a scene/shot plan.
- Confirm shot IDs and continuity anchors can be consumed by the project-state model.
- Test one constrained staging alternative without changing screenplay canon.

**Promotion decision:** remain `review` until runtime evidence is recorded.
