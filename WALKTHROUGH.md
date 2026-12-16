# Walkthrough — one request, end to end

A complete example you can imitate. User request (Indonesian, short on
purpose — the pack supplies the depth):

> "Mode max, buatkan rate limiter per user untuk API saya, harus aman
> dipakai bersamaan dan tidak hilang saat restart."

## Phase by phase

**1. Align (`coding-align`)** — Muse grills before coding: limit per what
window, burst allowed?, fail open or closed?, one process or many? Shared
language fixed: *bucket*, *refill*, *key*. Riskiest assumption named:
"single process" — if wrong, the design changes.

**2. Plan (`coding-plan`)** — Spec with measurable success criteria
(exactly N admissions under race; state survives restart; O(1) per check),
tickets with blocking edges, spike first for the riskiest unknown.

**3. Architecture (`coding-architecture`)** — Hypothesis tournament:
sliding-window log vs fixed window vs token bucket, scored on semantics,
complexity at real scale, reversibility. Token bucket wins on O(1) checks
and exact refill semantics; losers recorded in the ADR.

**4. Build (`coding-build`)** — TDD: failing tests first (refill timing,
race admission count, persistence round-trip), smallest change to green,
vertical slice end to end, invariants written down.

**5. Simple (`coding-simple`)** — Standard library only, one module, no
config system for three settings. Debt ledger: "revisit if multi-process".

**6. Review (`coding-review`)** — Adversarial panel: concurrency lens
races 500 checks (exactly 100 admitted), data lens kills the process
mid-save (atomic write required), performance lens benchmarks 20,000
checks. Findings become regression tests, then fixes.

**7. Ship (`coding-ship`)** — Report with evidence:
Changed: token-bucket limiter + atomic persistence.
Verified: 4/4 tests, race exact, benchmark 0.019s vs 12.536s naive.
Unverified: multi-process deployment. Rollback: feature flag off.

## What you copy

- Say the goal and the constraints; skip the ceremony words.
- Add "mode max" when stakes are high, "sederhana saja" when small.
- Expect questions before code, tests before claims, numbers before "fast".
