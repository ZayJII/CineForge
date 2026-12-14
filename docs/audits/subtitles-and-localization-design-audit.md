# Subtitles and Localization — Design Audit

**Skill version:** 0.1.0  
**Audit type:** Static specification and catalog-consistency audit  
**Result:** 15 / 15 static checks passed  
**Status:** Keep skill in `review`; runtime tests remain pending.

## Checks

| # | Check | Result |
|---:|---|---|
| 1 | Required metadata | PASS |
| 2 | All 13 required sections | PASS |
| 3 | Catalog boundaries | PASS |
| 4 | Approved script and edit inputs | PASS |
| 5 | Script/subtitle/TTS separation | PASS |
| 6 | Segmentation, timing, localization, captions, and overlays | PASS |
| 7 | Timing and revision workflow | PASS |
| 8 | Shared output envelope | PASS |
| 9 | Quality gates and recovery | PASS |
| 10 | Worked example | PASS |
| 11 | 10 unique acceptance cases | PASS |
| 12 | Critical regression coverage | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime status disclosed honestly | PASS |
| 15 | No invented universal subtitle standard | PASS |

## Open runtime work

- Execute all 10 acceptance cases with real dialogue and edit timelines.
- Validate SRT/WebVTT output in the intended playback targets.
- Test localization with a glossary and plot-critical ambiguity.
- Verify subtitle placement against portrait and landscape compositions.

**Promotion decision:** remain `review` until runtime evidence is recorded.
