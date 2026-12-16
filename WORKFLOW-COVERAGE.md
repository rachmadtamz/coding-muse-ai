# Workflow coverage — every coding phase, where it lives

Audited 2026-12-16 against the full coding lifecycle. One phase, one owner
skill; sections added where coverage was thin are marked **added**.

| Phase | Owner skill | Coverage |
|---|---|---|
| Brainstorm / ideation | `coding-align` | **Added**: diverge before converging, option space, criteria |
| Align / grill & glossary | `coding-align` | Grill, shared language, role lenses, exit criteria |
| Research & discovery | `coding-align` + `coding-plan` | **Added**: primary sources, spikes, cited findings |
| Spec / PRD | `coding-plan` | Spec template, success criteria, out of scope |
| Planning & ticket decomposition | `coding-plan` | Tracer-bullet tickets, blocking edges, phases, STATE |
| Architecture & ADR | `coding-architecture` | Deep modules, ADR template, plan review lenses |
| Prototype / spike | `coding-architecture` | Throwaway logic/UI prototypes, deleted after answer |
| Project setup & context engineering | `coding-plan` + router | **Added**: scaffold, steering artifacts, fresh-context subagents |
| Implementation / TDD | `coding-build` | Red-green-refactor, behaviour tests, real checks |
| Vertical slice | `coding-build` | End-to-end slices, always working |
| Parallel work / subagents | `coding-build` + router | Parallel frontier, self-contained briefs, coordinator integrates |
| Simplicity / anti over-engineering | `coding-simple` | Smallest complete solution, abstraction at second use |
| Refactor & code health | `coding-architecture` | **Added**: characterisation tests, measured health |
| Debugging | `coding-debug` | Feedback loop, reproduce, minimise, hypothesise, regression-test |
| Code review | `coding-review` | Two axes (standards/spec), adversarial panel, receiving review |
| QA & testing | `coding-review` + `coding-build` | **Added**: unit/integration/e2e/manual matrix, flaky policy |
| Security | `coding-review` | **Added**: threat model, authz, injection, secrets, supply chain |
| Performance | `coding-review` + `coding-debug` | **Added**: measured before/after, budgets as CI gates |
| Documentation | `coding-build` | **Added**: docs land with code, ADRs, changelog, stale docs are bugs |
| Git workflow & PR | `coding-build` + `coding-ship` | **Added**: branch/worktree per spec, bisectable history, PR with evidence |
| CI/CD | `coding-review` + `coding-ship` | **Added**: pipeline gates, red blocks merge, reversible deploy |
| Ship / release & changelog | `coding-ship` | Verify vs spec, deploy order, canary, rollback named |
| Observability / monitoring | `coding-ship` | **Added**: logs, metrics, traces, symptom alerts with runbooks |
| Retrospective & learning | `coding-ship` | Retro, environment improvements, lessons to memory/skills |
| Tech debt management | `coding-simple` | Debt ledger with repayment triggers, bloat hunts |
| Migration & deprecation | `coding-architecture` | **Added**: expand-migrate-contract, deprecation contract, template |
| Incident & hotfix | `coding-ship` | **Added**: mitigate first, timeline, blameless postmortem, template |

Templates: spec, plan/STATE, ADR, glossary, review, ship report, incident,
migration. Router (`coding-muse-ai`) maps phase → skill and resolves
collisions; depth modes scale ceremony, never cap output.
