# Examples by language

The pack is language-agnostic: the phases stay the same, the tools adapt
to the project. Each example shows request -> skills -> artifacts ->
verification. Examples are illustrative workflows, not measured results.

## JavaScript / TypeScript — API endpoint

Request: "Mode deep, tambah endpoint POST /orders dengan validasi dan
idempotency key."

- `coding-align` — what counts as a duplicate order, who retries, error
  shape agreed in the glossary.
- `coding-plan` — spec + tickets: schema, handler, idempotency store,
  tests; blocking edges marked.
- `coding-build` — failing test first (duplicate key returns first
  response), then handler, then store; vertical slice end to end.
- `coding-review` — adversarial: two concurrent requests with same key,
  oversized payload, missing auth.
- Verification: `npm test` green, typecheck clean, concurrent-duplicate
  test proves exactly one order created.

## Python — data pipeline bug

Request: "Pipeline harian kadang menghasilkan baris duplikat, perbaiki."

- `coding-debug` — reproduce first: script reruns the day and counts
  duplicates (e.g. 3/10 runs), minimise to overlapping input windows,
  competing hypotheses ranked, cheapest discriminator run.
- `coding-simple` — dedupe at the boundary with a natural key instead of
  a new framework.
- `coding-build` — regression test written before the fix, red -> green.
- Verification: `pytest` green, rerun script 0 duplicates in 50 runs,
  row counts before/after recorded.

## Rust / Go — performance-sensitive service

Request: "Mode max, rate limiter per user, harus cepat dan aman konkuren."

- `coding-architecture` — complexity first: token bucket O(1) vs sliding
  window scan O(n); invariant written down; threat model for key spoofing.
- Hypothesis tournament: two designs scored, cheapest benchmark decides.
- `coding-build` — tests for refill semantics, concurrency exactness,
  persistence round-trip.
- `coding-review` — race lens, overflow lens, clock-skew lens.
- Verification: benchmark report with numbers (ops/sec, p95), race
  detector / `go test -race` or `cargo test` clean.

## Web project — feature end to end

Request: "Bangun halaman dashboard dengan filter dan ekspor CSV."

- `coding-align` — who reads it, what decision it supports, empty and
  error states named before code.
- `coding-plan` — tickets: data contract, filter UI, table, export;
  independent frontier parallelised.
- `coding-build` — slice by slice, always runnable; component tests for
  filter logic.
- `coding-review` — QA in the browser: keyboard flow, slow network,
  10k-row export; accessibility lens.
- `coding-ship` — changed/verified/unverified report, rollback note.
- Verification: tests green, browser QA exercised, export file opened
  and row count checked.

## Any language — the pattern

Say the goal in one line, name the mode (`quick` for small fixes,
`deep`/`max` for big or risky work), and the router picks the phase
owner. "Done" always comes with evidence: tests, benchmark, or QA —
never just a claim.
