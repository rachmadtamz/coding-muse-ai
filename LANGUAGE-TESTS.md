# Language lens tests — v0.5.0

Measured exercise of `docs/languages.md`, run 2026-12-17 on the build
machine. Honest scope first: Python 3.12.3 and Node v24.22.1 were
present and exercised for real. Rust and Go toolchains were verified
absent (`rustc`/`cargo`/`go` not found), so Rust/Go below is static
review only, labelled static. Fixtures were written for this exercise;
this is local evidence the lenses guide real work, not proof of
performance in other people's projects or languages.

## Python — run for real

Task: token-bucket rate limiter following the Python lens (type hints,
dataclass, injected monotonic clock, explicit `ValueError` on bad input,
no mutable defaults, no naive datetime).

- `python3 -m py_compile ratelimit.py test_ratelimit.py` — clean.
- `python3 -m unittest -v` — 2 tests, OK: burst-then-refill semantics,
  refill capped at capacity, invalid cost/capacity rejected.
- Not run: pytest, mypy, ruff — verified not installed on this machine;
  the lens verify line names them for machines that have them. Stdlib
  `unittest` was used instead and is reported as such.

## JavaScript — run for real

Task: idempotency store following the TypeScript/JavaScript lens (ESM,
private field, boundary validation, every promise awaited or returned,
failure clears the key so retries work).

- `node --check idempotency.mjs` — clean.
- `node --test` — 2 tests, pass: duplicate key runs the function once
  including concurrent calls; failure clears the key; empty key
  rejected with `TypeError`.
- Not run: TypeScript compiler and ESLint — not installed here; plain
  JavaScript with the built-in test runner was exercised instead.

## Rust — static review against the lens

Snippet with planted traps, reviewed by an independent reviewer using
only the Rust lens and the `coding-review` checklist. Caught:

- `unwrap()` on user input in port parsing (panic instead of `Result`).
- `unwrap()` on network calls, plus unchecked HTTP error status.
- `u64` addition overflow: panic in debug, silent wrap in release.
- `lock().unwrap()` mutex-poisoning propagation.
- Unvalidated URL / no visible timeout (SSRF and hang risk).
- `&[String]` forcing allocation where `&str` suffices.

Correctly passed as safe: `copied().unwrap_or(0)` for missing keys,
`unwrap_or("")` in `first_word`, lock not held across `.await`,
`Mutex<HashMap<...>>` for shared state. No false positives.

## Go — static review against the lens

Snippet with planted traps, same independent reviewer, Go lens only.
Caught:

- SQL built with `fmt.Sprintf` from user input (injection).
- Ignored `row.Scan` error creating a session for a missing user.
- Session issued with no credential check visible.
- `math/rand` session token (predictable, collision-prone).
- Global map written without synchronisation (data race, fatal
  concurrent-map-write risk).
- Goroutine leak: busy-loop forever, no context cancellation.
- Missing `context.Context` on the database query; sessions never
  expire; empty user not validated.

Correctly passed as safe: map initialised before writes (no nil-map
write), `QueryRow` shape for a single row, no invented stdlib helpers.
No false positives.

## Verdict and limits

The lenses caught every planted trap in both static snippets and
guided two real, tested implementations in the languages whose
toolchains exist here. Not proven: compilation or tests in Rust/Go or
any other lens language, behaviour in large real codebases, and
trigger reliability in other people's Muse installs. Those need the
toolchains present and real projects; the lens verify lines state
exactly what to run when they are.
