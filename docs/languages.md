# Language lenses

One lens per language or family: how to detect it, what idiomatic code
looks like, the traps AI-written code falls into, and the exact commands
that prove the work. The router (`coding-muse-ai`) loads the matching
lens before align/plan/build; `coding-build`, `coding-review`,
`coding-debug`, and `coding-ship` use it as their checklist and gate.

A lens is principles plus tooling, not a bundled compiler. It makes the
agent careful in a language; it does not install that language.

## How a lens is chosen

1. The user's named language wins. Never switch the user's language
   without a strong reason stated plainly and their agreement.
2. Otherwise detect from the repo: manifest first, then file extensions,
   then shebangs and build files. Mixed repos load one lens per part
   (for example TypeScript frontend + Python API + SQL migrations).
3. Verify the toolchain actually exists before claiming or running it
   (`rustc --version`, `go version`, `python3 --version`, ...). Missing
   toolchain: say so, offer installation, install only with the user's
   permission. Static review without a toolchain is labelled static.
4. Unknown or rare language: research the official documentation and
   idiomatic examples first. Never invent APIs, flags, or stdlib names.
   State what was checked and what remains unverified.
5. The project's own conventions (formatter config, lint rules, test
   runner, pinned versions) beat every default in this file.

## Detection map

| Signal | Lens |
|---|---|
| `Cargo.toml`, `.rs` | Rust |
| `go.mod`, `.go` | Go |
| `package.json`, `tsconfig.json`, `.ts/.tsx/.js/.jsx/.mjs` | TypeScript / JavaScript |
| `pyproject.toml`, `requirements.txt`, `.py` | Python |
| `pom.xml`, `build.gradle`, `.java` | Java |
| `build.gradle.kts`, `.kt/.kts` | Kotlin |
| `Package.swift`, `.swift`, `.xcodeproj` | Swift |
| `CMakeLists.txt`, `Makefile`, `.c/.h` | C |
| `CMakeLists.txt`, `.cpp/.cc/.hpp` | C++ |
| `.csproj`, `.sln`, `.cs` | C# |
| `composer.json`, `.php` | PHP |
| `Gemfile`, `.rb`, `Rakefile` | Ruby |
| `mix.exs`, `.ex/.exs`, `rebar.config`, `.erl` | Elixir / Erlang |
| `stack.yaml`, `*.cabal`, `.hs`, `dune-project`, `.ml`, `.fsproj`, `.fs` | Haskell / OCaml / F# |
| `build.sbt`, `.scala` | Scala |
| `pubspec.yaml`, `.dart` | Dart / Flutter |
| `DESCRIPTION`, `.R`, `renv.lock` | R |
| `Project.toml`, `.jl` | Julia |
| `.lua`, `*.rockspec` | Lua |
| `cpanfile`, `Makefile.PL`, `.pl/.pm` | Perl |
| `.sh`, `.bash`, shebang `#!/bin/sh` | Shell / Bash |
| `.sql`, migration folders | SQL |
| `foundry.toml`, `hardhat.config.*`, `.sol` | Solidity |
| `Move.toml`, `.move` | Move |
| `build.zig`, `.zig` | Zig |
| `.nim`, `*.nimble`, `shard.yml`, `.cr` | Nim / Crystal |
| `.html`, `.css`, `.scss` | HTML / CSS |

## Universal rules, every language

- Match the codebase's existing style, naming, and error-handling shape
  before importing textbook idioms.
- Pin and respect versions: language edition, runtime, framework major.
  API advice from the wrong major version is a bug generator.
- Dependencies pass the legitimacy gate in `coding-build`: official
  registry, age, downloads, source repo. A failed install is never
  silently replaced with a similar-looking name.
- Types, lint, format, and tests run after every meaningful change;
  the ship gate is the lens's verify line, run in this session.
- Error paths, empty inputs, boundaries, concurrency, and time zones
  are part of the feature in every language.
- Secrets never enter code, logs, or fixtures, whatever the language.

## Rust

- **Idiom:** ownership and borrowing over clones; `Result` + `?` with
  `thiserror` in libraries, `anyhow` in binaries; enums and exhaustive
  matching so illegal states are unrepresentable; iterators over index
  loops; small `pub` surface; `Arc<Mutex<T>>`/channels for shared state.
- **AI traps:** `unwrap()`/`expect()` on user input paths; cloning to
  silence the borrow checker; `unsafe` without a written safety argument;
  blocking calls inside async; integer overflow that panics in debug and
  wraps in release; invented crate APIs; fighting lifetimes instead of
  restructuring ownership; `String`/`&str` and `Vec`/`&[T]` confusion.
- **Test:** unit tests beside code, integration tests in `tests/`,
  doc-tests, property tests (`proptest`) for parsers/invariants,
  `cargo fuzz` for untrusted input.
- **Verify:** `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test`
  and `cargo audit` when dependencies changed.

## Go

- **Idiom:** simplicity over cleverness; errors wrapped with `%w` and
  context; small interfaces defined by the consumer; goroutines with a
  known owner and exit; `context.Context` threaded through calls;
  table-driven tests; `gofmt` is law.
- **AI traps:** ignored errors (`_ =`); goroutine leaks and missing
  `context` cancellation; data races on maps/slices; `defer` in a loop;
  nil map writes; loop-variable capture (pre-1.22 semantics);
  `math/rand` for tokens; string-formatted SQL; invented stdlib helpers.
- **Test:** table tests, `httptest` for handlers, fuzzing with
  `go test -fuzz` for parsers, benchmarks before performance claims.
- **Verify:** `gofmt -l . && go vet ./... && go test -race ./...`
  and `govulncheck ./...` when dependencies changed.

## TypeScript / JavaScript

- **Idiom:** `strict: true` baseline; discriminated unions over boolean
  flags; `unknown` + narrowing instead of `any`; ESM; async/await with
  explicit error handling; schema validation at boundaries (zod/valibot
  or the project's choice); types that make illegal states unrepresentable.
- **AI traps:** `any` and `as` casts to silence the compiler; floating
  promises (missing `await`); `==` and truthiness bugs (`0`, `""`);
  mutating props/state; prototype pollution via deep merge; ReDoS-prone
  regexes; CommonJS/ESM mixing; invented npm packages (slopsquatting) —
  verify every new dependency exists in the registry first.
- **Test:** vitest/jest unit tests, type-level tests for tricky generics,
  Playwright for critical user journeys, contract tests at API seams.
- **Verify:** the project's scripts, typically
  `npm run typecheck && npm run lint && npm test` (or pnpm/yarn/bun
  equivalents matching the lockfile), plus `npm audit` on dependency
  changes. Respect the lockfile's package manager; never mix.

## Python

- **Idiom:** type hints on public functions; dataclasses/pydantic at
  boundaries; context managers for resources; comprehensions where they
  stay readable; `pathlib` over string paths; explicit over implicit.
- **AI traps:** mutable default arguments; bare `except:` swallowing
  errors; `eval`/`exec`/pickle/yaml.load on untrusted data; blocking
  calls in async code; naive datetimes; float money; assuming the GIL
  makes shared state safe; invented PyPI packages — verify first.
- **Test:** pytest with fixtures, hypothesis for invariants, mypy/pyright
  in strict-ish mode on new code, coverage of behaviour not percentages.
- **Verify:** `ruff check . && ruff format --check . && mypy . && pytest`
  (or the project's configured equivalents: black/isort/flake8/uv/poetry).

## Java

- **Idiom:** immutability by default (records, final); `Optional` for
  return values, never parameters; streams where they clarify, loops
  where they don't; try-with-resources; constructor injection; checked
  exceptions only where recovery is real.
- **AI traps:** `==` on strings/boxed numbers; null returns instead of
  `Optional`/empty collections; catching `Exception` broadly; mutable
  static state; thread-unsafe `SimpleDateFormat`; deserialization of
  untrusted data; N+1 queries through an ORM; invented Maven coordinates.
- **Test:** JUnit 5 + AssertJ, Testcontainers for database seams,
  ArchUnit for architecture rules where the project uses it.
- **Verify:** `./mvnw -q verify` or `./gradlew check` — always the
  wrapper, never a bare `mvn`/`gradle` assumption.

## Kotlin

- **Idiom:** null safety used, not fought (`?.`, `?:`, `let`); data
  classes; sealed classes for state; coroutines with structured
  concurrency; extension functions sparingly; `val` over `var`.
- **AI traps:** `!!` sprinkled to silence the compiler; `GlobalScope`;
  blocking the main dispatcher; leaking coroutines without cancellation;
  platform types from Java treated as non-null; `lateinit` as a habit.
- **Test:** JUnit/kotest, `runTest` for coroutines, Turbine for Flows.
- **Verify:** `./gradlew test` plus the project's lint (ktlint/detekt).

## Swift

- **Idiom:** value types first; optionals handled, never force-unwrapped
  on real paths; protocols over inheritance; `async/await` + actors for
  concurrency (Swift 6 strict concurrency); SwiftUI state owned in one
  place.
- **AI traps:** force unwrap `!` and force cast `as!`; retain cycles in
  closures (`[weak self]` forgotten); main-thread violations; invented
  SwiftUI modifiers/APIs from the wrong OS version; `DispatchQueue`
  habits in async code.
- **Test:** XCTest/Swift Testing, protocol-based fakes, snapshot tests
  where the project already uses them.
- **Verify:** `swift build && swift test`, or the project's
  `xcodebuild test` scheme when it is an app target. State which ran.

## C

- **Idiom:** clear ownership for every allocation; `const` correctness;
  fixed-width integer types; error codes checked at every call; no
  hidden global state; headers that declare exactly what exists.
- **AI traps:** buffer overflows (`strcpy`, unbounded `scanf`/`sprintf`);
  use-after-free and double free; signed overflow (undefined behaviour);
  missing `free` on error paths; format-string vulnerabilities;
  uninitialised memory; pointer arithmetic without bounds.
- **Test:** unit tests (Unity/cmocka or the project's), fuzzing parsers,
  valgrind/ASan runs on the test suite.
- **Verify:** build with `-Wall -Wextra -Werror` (or the project's
  CMake/Meson flags) and run tests under ASan+UBSan:
  `cmake -B build -DCMAKE_C_FLAGS='-fsanitize=address,undefined' && cmake --build build && ctest --test-dir build`.

## C++

- **Idiom:** RAII for every resource; smart pointers over raw `new`;
  `std::span`/`string_view` for non-owning views; value semantics;
  `const`/`constexpr`; standard algorithms over hand loops; exceptions
  or `expected`-style results, consistently with the codebase.
- **AI traps:** raw owning pointers; dangling `string_view`/references
  to temporaries; iterator invalidation; signed overflow UB; slicing
  polymorphic objects; `using namespace std` in headers; invented
  standard-library functions; data races dressed as "atomics everywhere".
- **Test:** Catch2/GoogleTest, sanitizer builds, fuzzing for parsers,
  clang-tidy as a review checklist.
- **Verify:** CMake build + `ctest`, with ASan/UBSan (and TSan for
  threaded code) on at least the test configuration.

## C#

- **Idiom:** nullable reference types on; `async` all the way (no
  `.Result`/`.Wait()`); records for DTOs; LINQ where readable;
  dependency injection through the host; `IDisposable` honoured with
  `using`.
- **AI traps:** sync-over-async deadlocks; `async void` outside event
  handlers; swallowing exceptions in fire-and-forget tasks; EF Core N+1
  and tracking surprises; string-concatenated SQL; invented NuGet
  packages — verify first.
- **Test:** xUnit/NUnit, WebApplicationFactory for API seams,
  Testcontainers for databases.
- **Verify:** `dotnet build -warnaserror && dotnet test` (or the
  solution's configured equivalents).

## PHP

- **Idiom:** `declare(strict_types=1)`; typed properties and returns;
  PDO/prepared statements; framework conventions (Laravel/Symfony)
  followed, not reinvented; Composer autoloading.
- **AI traps:** loose comparison `==` in auth checks (type juggling);
  SQL string interpolation; `unserialize` on untrusted data; missing
  output escaping (XSS); `$_GET` trusted directly; invented Composer
  packages.
- **Test:** PHPUnit/Pest, framework feature tests for HTTP seams,
  static analysis (PHPStan/Psalm) at the project's level.
- **Verify:** `vendor/bin/phpunit` plus the project's PHPStan/Psalm and
  Pint/PHP-CS-Fixer checks.

## Ruby

- **Idiom:** blocks/iterators over index loops; symbols for keys;
  Rails conventions when in Rails (fat models are out, service objects
  or concerns per codebase); frozen string literals; explicit keyword
  arguments.
- **AI traps:** monkey-patching core classes; mass assignment without
  strong parameters; N+1 queries; `YAML.load` on untrusted data;
  rescuing `Exception`; metaprogramming where a plain method works;
  invented gems.
- **Test:** RSpec/Minitest, factory-based test data, system tests for
  critical journeys.
- **Verify:** `bundle exec rspec` (or `bin/rails test`) plus RuboCop
  and `bundle audit` on dependency changes.

## Elixir / Erlang

- **Idiom:** let-it-crash with supervision trees; pattern matching over
  conditionals; immutable data and pipelines; GenServer only when state
  truly needs a process; Ecto changesets at boundaries.
- **AI traps:** processes as objects (a GenServer per noun); catching
  every error instead of supervising; atom creation from user input
  (`String.to_atom/1`); blocking the scheduler with CPU work in a
  request process; invented Hex packages.
- **Test:** ExUnit, doctests, property tests (StreamData), dialyzer
  where the project runs it.
- **Verify:** `mix format --check-formatted && mix test` (plus
  `mix credo --strict` / dialyzer when configured).

## Functional family — Haskell / OCaml / F#

- **Idiom:** total functions; algebraic data types making illegal
  states unrepresentable; effects at the edges; exhaustive pattern
  matching with warnings as errors; small pure core, thin impure shell.
- **AI traps:** partial functions (`head`, `fromJust`, non-exhaustive
  matches); laziness space leaks (Haskell); `Obj.magic`/unsafe casts
  (OCaml); mutability smuggled into F# pipelines; invented library
  functions — check the actual package docs.
- **Test:** hspec/QuickCheck, Alcotest/QCheck, Expecto/FsCheck —
  property tests are the native strength here; use them.
- **Verify:** `stack test` / `cabal test`, `dune build && dune runtest`,
  or `dotnet test` for F#, with incomplete-pattern warnings enabled.

## Scala

- **Idiom:** immutable collections; `Option`/`Either` over nulls and
  exceptions for expected failure; case classes and pattern matching;
  effect systems (cats-effect/ZIO) only as the codebase already uses.
- **AI traps:** `null` and `.get` on Option; blocking inside futures;
  implicit-resolution magic copied without understanding; mixing Scala 2
  and Scala 3 syntax; invented Maven artifacts.
- **Test:** ScalaTest/munit, ScalaCheck properties.
- **Verify:** `sbt test` (or mill equivalent) with the project's
  scalafmt check.

## Dart / Flutter

- **Idiom:** sound null safety used fully; `const` constructors;
  state management as the codebase chose (Riverpod/Bloc/provider) —
  never a second one; widgets composed, not inherited; `Future` errors
  always handled.
- **AI traps:** `!` null assertions on real paths; `setState` after
  dispose; building heavy work inside `build()`; unawaited futures;
  invented pub.dev packages.
- **Test:** `flutter test` unit/widget tests, golden tests where used,
  integration tests for critical flows.
- **Verify:** `dart analyze && dart format --set-exit-if-changed . && flutter test`
  (or `dart test` for pure Dart).

## R

- **Idiom:** vectorised operations over row loops; tidyverse or base R
  consistently with the codebase; explicit `NA` handling; reproducible
  scripts with pinned packages (renv).
- **AI traps:** silent recycling of mismatched vectors; `NA` propagating
  into results unnoticed; factor/character confusion; `attach()` state;
  invented CRAN packages or function arguments.
- **Test:** testthat, with known-answer fixtures for statistical code.
- **Verify:** `Rscript -e 'testthat::test_dir("tests")'` or the package's
  `R CMD check` for packages.

## Julia

- **Idiom:** multiple dispatch over class hierarchies; type stability in
  hot code; views over copies; `Project.toml` environments pinned;
  broadcasting instead of manual loops where clear.
- **AI traps:** global variables in performance code; abstract-typed
  struct fields; 1-based indexing slips when porting; invented package
  APIs — check the registry/docs.
- **Test:** Test stdlib, `@inferred` for type stability where it matters.
- **Verify:** `julia --project=. -e 'using Pkg; Pkg.test()'`.

## Lua

- **Idiom:** local everything; tables as the one data structure, used
  deliberately; metatables only with a clear contract; error values
  returned, not thrown, across module boundaries (host permitting).
- **AI traps:** accidental globals; 1-based array slips; `#` length on
  tables with holes; string concatenation in loops; host API invention
  (game engines, Neovim, OpenResty all differ) — check host docs.
- **Test:** busted or the host's test harness.
- **Verify:** `luacheck .` plus the project's test command; state the
  Lua version targeted (5.1/LuaJIT vs 5.4 semantics differ).

## Perl

- **Idiom:** `use strict; use warnings;` always; lexical variables;
  three-argument `open`; DBI placeholders; modern OO (Moose/Moo) only
  as the codebase uses.
- **AI traps:** two-argument open and shell injection through it;
  regexes without `/x` clarity on complex patterns; context bugs
  (scalar vs list); invented CPAN modules.
- **Test:** Test2/Test::More via `prove`.
- **Verify:** `prove -l t/` plus `perlcritic` at the project's severity.

## Shell / Bash

- **Idiom:** `set -euo pipefail` in scripts; quote every expansion;
  arrays over word-splitting; `mktemp` + trap cleanup; functions with
  `local`; POSIX sh when the shebang says sh.
- **AI traps:** unquoted variables; parsing `ls`; `cd` without failure
  check; `rm -rf` on a variable that may be empty; bashisms under
  `#!/bin/sh`; secrets in process lists; `curl | sh` patterns.
- **Test:** shellcheck clean; bats tests for non-trivial scripts;
  dry-run modes for destructive operations.
- **Verify:** `shellcheck script.sh && bash -n script.sh` plus the
  project's bats suite.

## SQL

- **Idiom:** parameterised queries always; set-based operations over
  row-by-row loops; explicit column lists; transactions around
  multi-statement invariants; migrations reversible or explicitly not.
- **AI traps:** string-built SQL (injection); `SELECT *` in production
  code; missing indexes proven by `EXPLAIN`, not vibes; N+1 from the
  application side; timezone-naive timestamps; dialect confusion
  (Postgres vs MySQL vs SQLite syntax) — name the dialect first.
- **Test:** migration up/down on a scratch database, query plans for
  hot paths, constraint tests (unique/FK/check actually enforced).
- **Verify:** apply migrations to a disposable database and run the
  app's integration tests against it; record `EXPLAIN` for new hot
  queries.

## Solidity

- **Idiom:** checks-effects-interactions; pull over push payments;
  access control explicit per function; events for every state change;
  OpenZeppelin contracts over hand-rolled crypto/token logic.
- **AI traps:** reentrancy; `tx.origin` auth; unchecked external call
  returns; oracle price taken from a single spot source; upgradeable
  proxy storage-layout collisions; invented OpenZeppelin APIs — check
  the version in `foundry.toml`/`package.json`.
- **Test:** Foundry unit + fuzz + invariant tests; fork tests against
  real state for integrations.
- **Verify:** `forge test` (and `forge build --sizes`); static analysis
  (Slither) when available. Never deploy or verify on-chain without the
  user's explicit instruction.

## Move

- **Idiom:** resources with explicit abilities; signer checks on every
  privileged entry; capability objects over address allowlists where
  the framework supports; module-level invariants tested.
- **AI traps:** missing signer/owner validation; ability annotations
  copied without understanding (`key`/`store`/`copy`/`drop`); arithmetic
  overflow assumptions differing by chain (Aptos vs Sui); invented
  framework functions — check the chain's official docs.
- **Test:** Move unit tests plus framework scenario tests.
- **Verify:** `aptos move test` or `sui move test` matching the chain;
  state which chain and framework version.

## Zig

- **Idiom:** explicit allocators everywhere; error unions handled, not
  swallowed; `defer`/`errdefer` for cleanup; comptime where it earns
  clarity; no hidden control flow.
- **AI traps:** allocator leaks on error paths; `catch unreachable` on
  real errors; pointer/alignment mistakes in `@ptrCast`; C interop
  lifetime bugs; invented stdlib APIs (Zig moves fast — check the
  version's docs).
- **Test:** `zig test` with the testing allocator catching leaks.
- **Verify:** `zig build test` and `zig fmt --check .`.

## Emerging — Nim / Crystal

- **Idiom:** Nim — compile-time evaluation and macros sparingly, ORC
  memory model understood; Crystal — Ruby-like syntax with static types,
  nil handled by the compiler, fibers/channels for concurrency.
- **AI traps:** macro magic copied without understanding; C FFI
  lifetime bugs; invented shard/nimble packages — verify in the
  registry; assuming Ruby/Python semantics where the language differs.
- **Test:** `nimble test` / `crystal spec`.
- **Verify:** the package manager's test command plus a release build;
  label results with the exact compiler version.

## HTML / CSS

- **Idiom:** semantic elements before divs; accessibility built in
  (labels, focus order, contrast, keyboard paths); CSS custom
  properties and modern layout (flex/grid) over float hacks; responsive
  by default.
- **AI traps:** div-soup with click handlers instead of buttons;
  missing alt/labels; `!important` escalation; fixed pixel layouts that
  break on mobile; invented CSS properties; framework class names from
  the wrong major version (Tailwind/Bootstrap).
- **Test:** real browser QA at mobile and desktop widths, keyboard-only
  pass, automated a11y check (axe) where available.
- **Verify:** open the page, exercise the flow, check console errors;
  screenshot evidence for visual changes.

## Rare or unknown language protocol

1. Say plainly that no lens exists yet and what will be researched.
2. Read the official documentation: language tour, stdlib reference,
   package registry, formatter/linter/test conventions.
3. Find two or three idiomatic open-source examples and match their
   shape.
4. Verify the toolchain exists; if not, static-only work is labelled
   static and installation is offered, never assumed.
5. Write the new lens into this file as part of the task when the user
   wants it kept — the pack grows by evidence, not by guessing.
