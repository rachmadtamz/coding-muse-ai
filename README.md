# Coding Muse AI

*One install, nine coding skills, no artificial caps. "100x" names the ambition and the max mode, not a measured multiplier.*

Version 0.3.0 — see [CHANGELOG.md](CHANGELOG.md).

A coding skill pack for [Muse](https://muse.ai) that distils the best
side of six popular agent-coding projects into nine non-conflicting skills:
align, plan, architect, build, simplify, debug, review, ship — with depth
modes (quick / standard / deep / max) that scale to the task instead of
capping it. Small task, small ceremony; big task, as deep as the result
deserves, with parallel subagents and adversarial review in max mode.

**The problem it solves.** Great coding collections exist, but installing
several at once means duplicate rituals (three planning systems, four TDD
loops), wasted context, and rules that fight. Coding Muse AI keeps one
skill per phase, written fresh for Muse, and removes skill-imposed hard
caps: no word limits, no step limits, no scope ceilings. Guardrails that
protect the result stay — secrets are never stored, destructive commands
are confirmed, "done" means verified. Those are not limits on output;
they are what keep maximal output trustworthy. This pack cannot and does
not claim to bypass Muse's own platform or safety limits.

## The nine skills

| Skill | Phase | Distilled from |
|---|---|---|
| `coding-muse-ai` | Router: phase map, depth modes, context engineering, priority order | — (new) |
| `coding-align` | Grill the idea, shared language/glossary, push back on framing, role lenses | mattpocock/skills, gstack, BMAD |
| `coding-plan` | Spec, tracer-bullet tickets with edges, phase loop, STATE artifacts | GSD, mattpocock/skills, BMAD, superpowers |
| `coding-architecture` | Deep modules, ADRs, plan review lenses, prototypes | mattpocock/skills, BMAD, gstack |
| `coding-build` | TDD red-green-refactor, vertical slices, parallel frontier | superpowers, mattpocock/skills |
| `coding-simple` | Smallest complete solution, debt ledger, delete what loses | ponytail |
| `coding-debug` | Feedback loop, reproduce, minimise, hypothesise, regression-test | superpowers, mattpocock/skills |
| `coding-review` | Two-axis review, adversarial panel, real QA, destructive guard | gstack, mattpocock/skills, superpowers, BMAD |
| `coding-ship` | Verify against spec, PR with evidence, release, retro/learn | gstack, GSD, BMAD, superpowers |

## Install in Muse

Repository: https://github.com/rachmadtamz/coding-muse-ai

1. Open [Muse](https://muse.ai) and send this ready-to-copy prompt:

   > Install this skill pack: https://github.com/rachmadtamz/coding-muse-ai
   > Then verify all 9 skills are active: coding-muse-ai, coding-align,
   > coding-plan, coding-architecture, coding-build, coding-simple,
   > coding-debug, coding-review, coding-ship.

   Indonesian:

   > Instal paket skill ini: https://github.com/rachmadtamz/coding-muse-ai
   > Lalu verifikasi 9 skill aktif: coding-muse-ai, coding-align,
   > coding-plan, coding-architecture, coding-build, coding-simple,
   > coding-debug, coding-review, coding-ship.

2. Try it: "mode max, bangun fitur X" for full depth, or just describe the
   coding task — the router picks the phase and depth.

## How it thinks harder (v0.3.0)

- **Hypothesis tournaments**: competing approaches scored on explicit
  criteria, cheapest discriminating experiment run, winner proven, losers
  recorded.
- **First principles + riskiest assumption first** in align; critical path
  and fastest proof of value in plan.
- **Complexity-aware architecture**: data structures chosen by Big-O at
  real scale, reversible vs irreversible decisions, threat modeling.
- **Layered testing**: unit, integration, property-based, fuzz, mutation
  where each pays; invariants, idempotency, concurrency by design.
- **Measured simplicity**: complexity and coupling numbers, delete before
  adding, capability proven unchanged.
- **Adversarial review panel**: correctness, security, performance,
  concurrency, data, UX/API lenses with concrete attack scenarios;
  "fast" only with a benchmark report.
- **Effort by stakes × uncertainty**, stopping only on proven criteria —
  never on fatigue or round numbers.

## Modes

- `quick` small and clear: act, verify, report.
- `standard` normal feature/bugfix: align briefly, plan, TDD, self-review.
- `deep` large or risky: research, spec, architecture review, adversarial review.
- `max` ("mode max", "gas penuh", "100x", "maksimalkan"): parallel
  subagents, review panel, eval before/after, iterate until proven.

## Included tools and templates

- `scripts/validate-pack.py` — validates frontmatter, internal links,
  placeholders, and measures pack size. Run: `python3 scripts/validate-pack.py`
- `templates/` — spec, plan/STATE, ADR, glossary, review, ship report, incident, migration,
  hypothesis tournament, threat model, benchmark report.
- [WORKFLOW-COVERAGE.md](WORKFLOW-COVERAGE.md) — every coding phase mapped to its owner skill: brainstorm to incident.
- `docs/muse-tools.md` — how each phase maps to Muse tools.
- [EXAMPLES.md](EXAMPLES.md) — worked examples per phase and mode.
- [EVAL.md](EVAL.md) — evaluation plan; [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) — measured results.

## With Efisiensi Muse AI

Compatible by design with
[efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai):
that pack owns output style and memory; this pack owns the coding
lifecycle. Install either or both; neither duplicates the other.

## Honest limits

This is a distillation of principles, not a replacement for the full
source projects (their CLIs, hooks, browser QA, and hundreds of skills are
not included). Claims here are limited to what [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md)
measures locally; real-world proof needs other users and controlled
benchmarks. Attribution and licenses: [ATTRIBUTION.md](ATTRIBUTION.md).

---

## Ringkasan Bahasa Indonesia

Coding Muse AI adalah paket skill coding khusus Muse: gabungan intisari
terbaik mattpocock/skills, superpowers, ponytail, gstack, BMAD, dan GSD
menjadi 9 skill tanpa tabrakan dan tanpa batas buatan. Mode kedalaman
quick/standard/deep/max menyesuaikan besar tugas; mode max memakai
subagent paralel, review adversarial, dan iterasi sampai terbukti.
"100x" adalah nama ambisi/mode, bukan pengali terukur. Instal dengan
mengirim link repo ini ke Muse dan minta instalasi, lalu verifikasi
9 skill aktif.
