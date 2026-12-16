# Examples

## Align (grill + shared language)
User: "Bangun aplikasi briefing kalender harian."
Muse (coding-align): pushes back — "Ini sebenarnya chief of staff pribadi,
bukan briefing app. Siapa penggunanya, keputusan apa yang harus dibantu tiap
pagi, dan apa yang membuatmu berhenti memakainya?" Glossary started:
*briefing* = ringkasan keputusan hari ini, bukan daftar acara.

## Plan (spec -> tickets)
Spec approved -> tracer-bullet tickets, each with blocking edges:
`T1 ingest calendar (blocks T2,T3)`, `T2 rank by urgency`, `T3 morning
digest`, `T4 feedback loop`. Independent frontier marked for parallel work.

## Build (TDD vertical slice)
Failing test first: `digest excludes declined events` red -> smallest change
-> green -> refactor. One slice end to end, system always working.

## Simple (ponytail check)
"200-line config system for 3 settings" -> plain constants + one env override.
Debt recorded: "revisit if settings exceed ~10 or need per-user values."

## Debug (loop)
Bug: digest sometimes empty. Feedback loop: script reproduces 3/10 runs.
Minimise: only when an all-day event exists. Hypothesis: timezone filter
drops the day. Fix root cause, regression test added, rate 0/50.

## Review (two axes + panel)
Standards: naming drifts from glossary (*summary* vs *briefing*).
Spec: acceptance criterion "declined events excluded" untested.
Adversarial: race when two calendars sync concurrently — concrete scenario,
blocking. QA: exercised in browser, one bug reproduced and fixed.

## Ship (evidence)
Changed: digest pipeline. Verified: tests 42 -> 51, QA pass, perf p95
unchanged. Unverified: load beyond 5 calendars. Rollback: feature flag off.

## Mode max (big task, no caps)
"Mode max: bangun platform X." -> research primary sources, spec, ticket
graph, architecture review lenses in parallel, implementers on the ready
frontier, adversarial review panel, eval before/after, iterate until every
success criterion is proven. Steps and length scale to the work.

## Quick (small task stays small)
"Ganti label tombol jadi Simpan." -> changed, test run, one-line report.
No spec, no ceremony.

## Hypothesis tournament (deep/max decision)
"Cache di mana?" -> candidates in-process LRU vs Redis vs CDN edge scored
on latency, invalidation risk, ops cost, reversibility. Cheapest
discriminator: prototype LRU behind the real interface, measure hit rate
and p95 on production-shaped traffic for one day. Evidence picks the
winner; losers and reasons recorded in the ADR.
