# Kokoro TTS Production — Design Audit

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
| 4 | Approved screenplay and dialogue inputs | PASS |
| 5 | Script/subtitle/TTS separation | PASS |
| 6 | Context-aware number, unit, acronym, name, and homograph normalization | PASS |
| 7 | Runtime/version feature verification | PASS |
| 8 | Voice identity, performance direction, and listening QA | PASS |
| 9 | Workflow, output, and quality gates | PASS |
| 10 | Failure handling and recovery | PASS |
| 11 | 12 unique acceptance cases | PASS |
| 12 | Pronunciation regression coverage | PASS |
| 13 | Canonical references | PASS |
| 14 | Runtime test status disclosed honestly | PASS |
| 15 | No unsupported Kokoro feature assumptions | PASS |

## Open runtime work

- Execute all 12 acceptance cases with the exact Kokoro runtime intended for the VM.
- Benchmark CPU synthesis time and peak memory.
- Test number/unit/acronym/name normalization in the target language and voice.
- Verify which phoneme, dictionary, and performance controls the installed wrapper actually supports.
- Listen to synthesized lines; do not approve based on text alone.

**Promotion decision:** remain `review` until runtime evidence is recorded.
