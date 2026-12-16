---
name: coding-build
description: Implement code with TDD and vertical slices. Use when building a feature, fixing a bug, refactoring, or when the user says "implement", "bangun", "kerjakan", "TDD", "red green refactor", "implementasikan spec", "git workflow", "branch", "worktree", "dokumentasi", "write docs". Failing test first, smallest change to green.
---

# Coding Build

Feedback loops are the speed limit. Build them first, then go fast safely.

## Red → green → refactor

- New behaviour or bug fix: write the failing test first, watch it fail for
  the right reason, smallest change to green, refactor with tests green.
- Test behaviour through public interfaces, not implementation details.
  Good tests survive refactors; bad tests freeze the current shape.
- Cover critical paths and edge/error cases — they are part of the feature.
  Chase coverage of behaviour, not a percentage.
- Types, lint, and the project's real checks run after every meaningful
  change. Never claim passing without running them in this session.

## Vertical slices, incremental

- One slice at a time, end to end, always leaving the system working.
  No big-bang integration at the end.
- Match existing style and patterns; prefer proven libraries over inventing.
  Check current docs for APIs you rely on.
- Surgical scope: touch what the task requires. Unrelated dead code is
  mentioned, not deleted. Clean up only orphans your change created.

## Parallel frontier

- Independent tickets run in parallel subagents, each with a self-contained
  brief (goal, scope, acceptance check, what not to touch) and fresh context.
- One integration branch per spec; implementers never edit the same files
  concurrently — re-cut tickets if they would.
- The coordinator integrates, runs the full checks, and owns the result.
  Parallelism multiplies throughput; it never multiplies unverified claims.

## Close out

Implementation ends with `coding-review` on the diff, then `coding-ship`.
Done means verified, not written.

## Git workflow

One branch (or worktree) per spec/ticket, small commits that each leave
tests green, messages that say what and why. Never commit secrets, generated
junk, or unrelated changes. Parallel implementers get separate branches or
worktrees; the coordinator integrates and re-runs full checks after merge.
History is documentation: keep it bisectable and honest.

## Documentation as you build

Docs land with the code, not after: README run/test instructions stay true,
public APIs get examples, decisions get ADRs, user-facing changes get
changelog entries. Write for the next engineer in fresh context — the
commands, the gotchas, the why. Stale docs are bugs; fix them in the same
change that made them stale.

## Layered test strategy and invariants

Match the test weapon to the risk: unit for logic, integration for seams,
property-based for invariants over input spaces (round-trips, ordering,
conservation), fuzz for parsers and untrusted input, mutation testing
sparingly to audit whether tests actually catch faults. State invariants
explicitly — contracts at module boundaries, idempotency keys on retried
operations, exactly-once claims proven or downgraded to at-least-once with
deduplication. Concurrency is designed: ownership of shared state, lock
ordering, race-free by construction where possible, stress-tested where not.
