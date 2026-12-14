# Asset Research and Selection — Design Audit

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
| 4 | Shot/cue purpose and approved context | PASS |
| 5 | Creative and technical fit knowledge | PASS |
| 6 | Rights review remains separate | PASS |
| 7 | Source traceability and media inspection workflow | PASS |
| 8 | Shared output envelope | PASS |
| 9 | Failure handling and recovery | PASS |
| 10 | Worked example | PASS |
| 11 | 10 unique acceptance cases | PASS |
| 12 | Rights, fallback, and download-honesty regressions | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime status disclosed honestly | PASS |
| 15 | No legal-clearance claims | PASS |

## Open runtime work

- Execute all 10 acceptance cases using current candidate sources.
- Test preview-to-full-file inspection and metadata capture.
- Verify provider/source URLs and rights evidence can be handed off reliably.
- Measure download/cache behavior on the target VM.

**Promotion decision:** remain `review` until runtime evidence is recorded.
