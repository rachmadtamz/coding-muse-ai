# Source coverage audit (v0.3.3, 2026-12-16)

One-by-one audit of the six source projects against this pack's nine
skills. Method: inventory every skill/feature/concept of each source
(local installs in the Muse registry where present; upstream GitHub
otherwise), map each item to **ADA** (essence present), **SEBAGIAN**
(core present, distinctive part missing), or **TIDAK ADA**, then add the
missing essence that is valuable for Muse — rewritten originally, never
copied. Items that are another platform's mechanism or outside a coding
pack are recorded as deliberately not taken, with the reason.

Coverage % below counts essence, not item-for-item cloning:
ADA = 1, SEBAGIAN = 0.5, platform/out-of-scope items excluded from the
denominator. Counts are after the v0.3.3 additions.

## Summary

| Source | Items audited | ADA | SEBAGIAN | Not taken (platform/out of scope) | Essence coverage |
|---|---|---|---|---|---|
| mattpocock/skills | 29 | 24 | 4 | 1 | ~93% |
| obra/superpowers | 17 | 11 | 5 | 1 | ~84% |
| DietrichGebert/ponytail | 13 | 6 | 3 | 4 | ~83% |
| garrytan/gstack | 75 | 25 | 25 | 25 | ~75% |
| bmad-code-org/BMAD-METHOD | 30 | 11 | 12 | 7 | ~74% |
| open-gsd/gsd-core | 82 | 29 | 36 | 17 | ~72% |

Honest verdict: the essence of all six is in the pack; it is not a
100% item-for-item clone. What remains SEBAGIAN is mostly procedural
depth of large frameworks (BMAD/GSD/gstack) that this pack deliberately
compresses into one skill per phase, plus platform mechanisms Muse
already provides natively.

## mattpocock/skills (29 items)

| Item | Status | Where in this pack / reason |
|---|---|---|
| ask-matt, grilling, grill-me, grill-with-docs, domain-modeling | ADA | `coding-muse-ai` router; `coding-align` grill + shared language |
| to-spec, to-tickets, wayfinder | ADA | `coding-plan` spec, tracer tickets with edges, decision map (tracker publishing is connector work) |
| implement, implement-spec, tdd | ADA | `coding-build` TDD, vertical slices, parallel frontier |
| diagnosing-bugs | ADA | `coding-debug` gated loop |
| codebase-design, improve-codebase-architecture, prototype | ADA | `coding-architecture` deep modules, survey, visual report, prototypes |
| code-review | ADA | `coding-review` two axes |
| research, retro | ADA | `coding-align` research; `coding-ship` retro |
| triage, handoff, to-questionnaire, wait-what, pr, wizard, writing-for-agents | ADA (added v0.3.3) | triage states + instruction audit in `coding-plan`; handoff in router; questionnaire + re-pitch in `coding-align`; PR shape + human-only wizard in `coding-ship`; writing skills/steering test-driven in `coding-build` |
| setup-matt-pocock-skills, user- vs model-invoked, small-and-composable | SEBAGIAN | Project setup exists; per-repo tracker/label config and invocation-axis are workflow-specific. This pack owns the lifecycle instead of staying composable fragments |
| teach | Not taken | Teaching workspace, outside a coding pack |

## obra/superpowers (17 items)

| Item | Status | Where / reason |
|---|---|---|
| dispatching-parallel-agents, receiving-code-review, systematic-debugging, using-superpowers, verification-before-completion | ADA | `coding-build` frontier; `coding-review` receiving; `coding-debug`; router; `coding-ship` verify |
| executing-plans, subagent-driven-development, using-git-worktrees, finishing-a-development-branch, writing-skills, diagnosing-superpowers | ADA (added v0.3.3) | Per-task completion contract + review-fix loop, clean baseline, branch menu in `coding-build`/`coding-ship`; skill-writing TDD and skill-failure diagnosis in `coding-build`/`coding-ship` |
| brainstorming, requesting-code-review, test-driven-development, writing-plans, rationalization tables | SEBAGIAN | Essence present (`coding-align`, panel review, TDD, tickets, refusal list in `coding-debug`); superpowers is more prescriptive (visual companion, iron-law wording, plan format) than this pack |
| Bootstrap/hook injection | Not taken | Claude Code mechanism; Muse uses native skill discovery |

## DietrichGebert/ponytail (13 items)

| Item | Status | Where / reason |
|---|---|---|
| ponytail core, never-cut list, ponytail-review | ADA | `coding-simple` ladder + never-cut (added v0.3.3); `coding-review` |
| ponytail-audit, ponytail-debt, ponytail-task-to-pr | ADA (added v0.3.3) | Whole-repo read-only audit in `coding-review`; `shortcut:` markers harvested to debt ledger in `coding-simple`; fresh-reviewer PR loop in `coding-ship` |
| Levels lite/full/ultra, ponytail-help, benchmark methodology | SEBAGIAN | Depth modes are a different axis than simplicity intensity; help lives in `CHEATSHEET.md`; eval discipline in router/`coding-ship` without hidden-check machinery |
| ponytail-gain scoreboard, statusline, env/config default mode, multi-host plugin | Not taken | Other platforms' numbers/UI/config; savings claims are never borrowed |

## garrytan/gstack (75 items)

| Item group | Status | Where / reason |
|---|---|---|
| review, build-check, qa, gstack-ship, document-release, retro, autoplan, careful, router, delete-what-loses | ADA | `coding-review`, `coding-build`, `coding-ship`, `coding-architecture`, router |
| office-hours, plan-ceo/eng/design/devex-review, design-review/shotgun, qa-only, land-and-deploy, modernize, canary, benchmark, document-generate, learn, context-save/restore, health, ci-audit, deslop, test-audit, port, digital-twin, captain, benchmark-models, eval-plan, freeze/guard, setup-deploy, spec | ADA essence / SEBAGIAN depth (many added v0.3.3) | Forcing questions + kill/continue (`coding-align`); scored dimensions, diagrams, TTHW (`coding-architecture`); report-only QA, freeze + hard-deny, health/test/CI sweeps (`coding-review`); land→deploy→watch, stale-PR verdict, PR receipt (`coding-ship`); Diataxis + contract fakes (`coding-build`); context save/restore via STATE/handoff (router, `coding-plan`). Remaining SEBAGIAN: gstack's per-command procedural depth |
| design-consultation/taste/html/motion, scrape, skillify, browse, setup-browser-cookies, ubicloud, runaway-stopper, landing-report, merge-queue, codex, claude-code, pair-agent, gbrain, open-gstack-browser, gstack-upgrade, make-pdf, diagram, ios-*, write-skill, plan-tune, host variants, hooks, second-model, doctor/telemetry/team | Not taken | Design/browser/iOS/multi-host platform territory, Muse native capabilities (browser, memory, artifacts, installer), or distribution machinery — not coding lifecycle essence |

## bmad-code-org/BMAD-METHOD (30 rows, 32 entries)

| Item group | Status | Where / reason |
|---|---|---|
| agent-dev, brainstorming, build, build-auto, code-review, qa-generate-e2e-tests, decision-record | ADA | Router max mode, `coding-align`, `coding-build`, `coding-review`, `coding-architecture` ADR |
| shard-pro, eval, project-context, review lenses, walkthrough | ADA (added v0.3.3) | Document sharding + instruction audit (`coding-plan`); skill eval modes (`coding-ship`); verification-gap/editorial lenses (`coding-review`); guided PR shape (`coding-ship`) |
| bmad router, advanced-elicitation, analyst/architect/pm/po/ux agents, deep-recon, facilitate, forge-idea, party-mode, retrospective | SEBAGIAN | Role lenses, grill/party, research, spec/tickets, retro exist; BMAD's formal business documents, ticket-tree hierarchy, and facilitation templates are compressed, not cloned |
| creative-director, founder-advisor, ingest, customize, toolsmith, bmod-* metadata | Not taken | Business/creative personas, transcript ingest (Muse memory), and BMAD platform mechanisms |

## open-gsd/gsd-core (82 rows: 67 commands, routers, 14 concepts)

| Item group | Status | Where / reason |
|---|---|---|
| namespace routers, new-project, discuss-phase, plan-phase, execute-phase, ship, quick, fast, debug, add-tests, extract-learnings, code-review, secure-phase, context-rot/fresh-context concept | ADA | Router, `coding-align`, `coding-plan`, `coding-build`, `coding-ship`, `coding-debug`, `coding-review` |
| spec-phase probes, verify-work honest verifier, package legitimacy, broken-windows ledger, pause/resume/next, plan-review convergence, health, spike/sketch verdicts, map-codebase, ai-integration/eval-review, docs verifier, capture/backlog, fail-closed scope, verified/assumed tags | ADA essence (added v0.3.3) | Edge probes + must-NOT (`coding-plan`); honest verifier (`coding-ship`); legitimacy gate + contract fakes (`coding-build`); ledgers (`coding-simple`); handoff/state (router); convergence + codebase map + AI-spec (`coding-architecture`); claim tags (`coding-align`) |
| onboard, workspace, ui-phase/review, audit-uat/milestone, complete/new-milestone, phase CRUD, mvp-phase, validate-phase, progress, help, explore, undo, import, quick-batch, autonomous, cleanup, forensics, workstreams, audit-fix, review, pr-branch, thread, traceability/must-haves/checkpoints/smart-zone/SPIDR concepts | SEBAGIAN | Essence mapped to plan/build/review/ship; GSD's `.planning/` schema, milestone machinery, and per-command procedures are compressed into STATE/spec/tickets |
| ultraplan, autopause, manager, stats, profile-user, settings/config, surface, graphify, mempalace, update, inbox, capability/hooks, model profiles, cross-AI lanes | Not taken | Claude Code/GSD platform mechanisms, external tools, dashboards, or privacy-sensitive profiling; Muse provides subagents, memory, and connectors natively |

## What v0.3.3 added

Forcing questions + kill/continue, async questionnaire, re-pitch, claim
tags (`coding-align`); triage states, edge probes + must-NOT, must-haves,
agent-instruction audit, document sharding, seed/backlog, SPIDR
(`coding-plan`); diagrams, visual deepening report, scored design/DX
dimensions + TTHW, plan convergence, codebase map, AI-spec, parity gate
(`coding-architecture`); per-task contract + review-fix loop, clean
baseline, package legitimacy gate, contract fakes, Diataxis, test-driven
skill writing (`coding-build`); decision ladder, never-cut list,
`shortcut:` markers, broken-windows ledger (`coding-simple`);
rationalisation refusals (`coding-debug`); whole-repo audit, report-only
QA, freeze + hard-deny, health/test/CI sweeps, verification-gap lens
(`coding-review`); human-only wizard, PR shape + merge-danger + receipt,
branch menu, land→deploy→watch, honest verifier, stale-PR verdict, skill
eval + failure diagnosis (`coding-ship`); handoff format, fail-closed
evidence scope, grey-area classification, per-skill evidence status
(router).

## What v0.5.0 added (language lenses)

`docs/languages.md` distils principles — rewritten originally, no
verbatim text — from installed ECC language/framework skills:
rust-patterns/rust-testing, golang-patterns/golang-testing,
python-patterns/python-testing, typescript-patterns,
java-coding-standards, kotlin-patterns/kotlin-testing,
swift-concurrency-6-2/swiftui-patterns, cpp-coding-standards/
cpp-testing, csharp-testing, dart-flutter-patterns, perl-patterns,
and framework lenses django-patterns, laravel-patterns, rails-patterns,
springboot-patterns, quarkus-patterns. Languages without an installed
source skill (Elixir/Erlang, Haskell/OCaml/F#, Scala, R, Julia, Lua,
shell, SQL, Solidity, Move, Zig, Nim/Crystal, HTML/CSS) are written
from the same lens template — detection, idiom, AI traps, test
strategy, verify commands — and labelled by the rare-language protocol
when depth is thinner. The ECC skills themselves (hundreds of files,
hooks, rules trees) are not bundled; only the per-language essence is.
