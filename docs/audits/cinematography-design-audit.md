# Cinematography — Design Audit

**Skill version:** 0.1.0  
**Audit type:** Static specification and catalog-consistency audit  
**Result:** 15 / 15 static checks passed  
**Status:** Keep skill in `review`; runtime tests remain pending.

## Checks

| # | Check | Result |
|---:|---|---|
| 1 | Required metadata | PASS |
| 2 | All 13 required sections | PASS |
| 3 | Catalog responsibility and handoff boundaries | PASS |
| 4 | Approved screenplay and shot-intent inputs | PASS |
| 5 | Cinematography knowledge coverage | PASS |
| 6 | Ordered workflow | PASS |
| 7 | Decision rules and quality gates | PASS |
| 8 | Shared output envelope | PASS |
| 9 | Failure handling and recovery | PASS |
| 10 | Worked example | PASS |
| 11 | 10 unique acceptance cases | PASS |
| 12 | Camera, lighting, continuity, and resource regressions | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime test status disclosed honestly | PASS |
| 15 | Lightweight production principles | PASS |

## Coverage

The skill covers framing, angle, composition, lens language, motivated camera movement, lighting intent, atmosphere/depth, continuity, mixed-source coherence, and feasible low-cost alternatives. Directing owns staging and performance; production design owns the visual bible.

## Open runtime work

- Execute all 10 acceptance cases.
- Validate shot-spec handoff from directing/storyboarding.
- Test camera-movement feasibility on still-image and stock-footage sources.
- Benchmark any FFmpeg transform on the target CPU-only environment.

**Promotion decision:** remain `review` until runtime evidence is recorded.
