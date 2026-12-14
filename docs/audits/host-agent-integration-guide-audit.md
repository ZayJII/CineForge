# Host Agent Integration Guide — Design Audit

**Audit type:** Static architecture and interface audit  
**Result:** 16 / 16 static checks passed  
**Status:** Proposed integration contract; runtime adapter testing remains pending.

## Checks

| # | Check | Result |
|---:|---|---|
| 1 | One host agent remains the execution brain | PASS |
| 2 | No mandatory multi-agent framework | PASS |
| 3 | Skill discovery uses the repository index/catalog | PASS |
| 4 | Loading policy avoids loading every skill | PASS |
| 5 | Draft/review/approved/deprecated statuses defined | PASS |
| 6 | Orchestrator owns stage transitions and routing | PASS |
| 7 | Shared input envelope preserved | PASS |
| 8 | Shared specialist output envelope preserved | PASS |
| 9 | Project state/persistence references canonical contracts | PASS |
| 10 | Tool adapter lists capabilities and fallbacks | PASS |
| 11 | Tool honesty and output inspection rules | PASS |
| 12 | CPU-only/2-vCPU/6-GB execution guidance | PASS |
| 13 | Approval, rights, privacy, and upload gates | PASS |
| 14 | Integration acceptance checklist | PASS |
| 15 | Runtime readiness is not falsely claimed | PASS |
| 16 | Host adapter contract defines logical operations, traces, and conformance levels | PASS |

## Additional adapter contract

A separate [Host Adapter Contract](../architecture/host-adapter-contract.md) now defines logical operations, event trace schema, conformance levels, and evidence requirements without selecting a vendor. It is still a design contract, not an implemented adapter.

## Open runtime work

- Select the actual host agent/runtime.
- Implement skill discovery/loading and shared envelope mapping.
- Run the integration acceptance checklist.
- Execute the reference evaluation film and all relevant skill tests.
- Benchmark the actual target VM.

**Promotion decision:** keep this as a proposed vendor-neutral integration guide until an adapter is implemented and tested.
