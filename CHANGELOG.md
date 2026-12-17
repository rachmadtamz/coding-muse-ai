# Changelog
## 0.5.1 — 2026-12-17
- Four-pack family guide in README (EN + ID): need -> pack table for
  efisiensi (output style/focus/memory), coding (building software),
  video (any kind of video), bug hunter (bug hunting / bug bounty),
  with links to all four repos; one identical install-and-activate
  prompt for all four packs (33 skills) in EN + ID; the older
  two-pack prompt is now labelled subset-only.
- assets/banner.svg (name, 9 skills, align -> plan -> build ->
  review -> ship) shown at the top of the README; registered in the
  validator inventory together with RELEASE-v0.5.1.md.
- Copy-paste update prompt (EN + ID) in README and FAQ.
- RELEASE-v0.5.1.md paste-ready notes (tag, title, body) covering
  the v0.5.0 language lenses plus this release. Docs only; no skill
  behaviour or trigger changed.
## 0.5.0 — 2026-12-17
- Language lenses: docs/languages.md with detection map, idiom, AI
  traps, test strategy, and exact verify commands for Rust, Go,
  TypeScript/JavaScript, Python, Java, Kotlin, Swift, C, C++, C#, PHP,
  Ruby, Elixir/Erlang, Haskell/OCaml/F#, Scala, Dart/Flutter, R, Julia,
  Lua, Perl, shell, SQL, Solidity, Move, Zig, Nim/Crystal, HTML/CSS,
  plus a rare/unknown-language protocol (official docs first, never
  invent APIs). Router loads the lens before align/plan/build and
  verifies the toolchain exists; coding-build/review/debug use the trap
  list as checklist; coding-ship gates on the lens verify line.
  Principles distilled from installed ECC language/framework skills
  (rust/golang/python/typescript/java/kotlin/swift/cpp/csharp/dart/
  perl patterns, django/laravel/rails/spring/quarkus), rewritten
  originally; see SOURCE-COVERAGE.md. Measured exercise in
  LANGUAGE-TESTS.md: Python and JavaScript tasks run green, Rust/Go
  static review against the lens (no Rust/Go toolchain on the test
  machine, labelled static). Validator/eval now require
  docs/languages.md and LANGUAGE-TESTS.md.
## 0.4.6 — 2026-12-17
- Standard activation prompt added to README (EN + ID), CHEATSHEET, and
  FAQ, from a real two-Muse install report: post-install offers varied
  by agent (validator + eval / max / OFF in one, first-try suggestion
  only in the other) and nothing was activated when the user picked
  none. One copy-paste prompt now fixes the order — validator + eval
  first, skills listed, automatic depth with max reserved for
  large/risky work, no other scripts (including bootstrap) without
  permission — plus an identical combined prompt for installing both
  packs, mirrored in efisiensi-muse-ai. No skill behaviour changed.
## 0.4.5 — 2026-12-16
- Benchmark failure fixes: hard align gate for ambiguous requests
  (router + coding-align, ambiguous-app triggers in descriptions),
  visible spec/plan + Changed/Verified/Unverified ship-summary gates
  (router, coding-plan, coding-ship). Blind mini re-test recorded in
  BENCHMARK-RESULTS.md follow-up.
## 0.4.4 — 2026-12-16
- BENCHMARK-RESULTS.md: internal blind benchmark run (10 tasks, 1 run
  per condition, anonymised A/B, separate judge). Packs 6 wins,
  control 2, ties 2; rubric 155 vs 152; criteria 27/35 vs 28/35.
  Verdict by pre-decided thresholds: no clear effect yet. Shared
  failures recorded (T6 align-first, T10 spec/ship summary).
## 0.4.3 — 2026-12-16
- Gap hunt with installed skills (security-audit, security-review,
  requesting-code-review, verification-before-completion,
  systematic-debugging, ponytail, karpathy-guidelines, humanizer);
  see GAP-HUNT.md. Fixed: prompt-injection trust boundary + secret
  redaction guards, validator exact skill set/templates/extra keys/
  secret scan/anchors, eval YAML check, bootstrap conflicting flags
  and exit codes, doctor broken/ancient tool detection, depth-mode
  triggers in router description, honest SECURITY/FAQ bootstrap
  wording, tie-breaks. Owner action: point CI at tests/run.sh.
## 0.4.2 — 2026-12-16
- External audit (Claude) reviewed claim by claim; see
  CLAUDE-AUDIT-REVIEW.md. Accepted: fix invalid YAML frontmatter in
  coding-plan (real bug), validator now parses frontmatter as YAML with
  a deliberate-failure test, "mode normal" switches max off in the
  router, muse-engineering precedence (coding fallback), platform
  statement with Muse Code path labelled unverified. Rejected:
  approval-gating breadth (owner's explicit no-limit instruction stands;
  only features outside the goal are proposed first) and stale-base
  removal of BENCHMARK-PROTOCOL.md.
## 0.4.1 — 2026-12-16
- BENCHMARK-PROTOCOL.md: ready-to-run blind A/B protocol for both packs
  (clean Muse vs both packs installed, 10 copy-paste tasks with
  objective criteria, blinding roles — pack author forbidden from
  judging — rubric, recording sheet, pre-decided conclusion thresholds,
  honest-reporting rules). Linked from README and docs map; validator
  now requires it. No skill behaviour changed.
## 0.4.0 — 2026-12-16
- Hardening to the ceiling: script unit tests with deliberate-failure
  cases (tests/test_scripts.py, tests/run.sh), measured eval harness
  (scripts/eval-pack.py: trigger uniqueness, description overlap,
  words per skill, version consistency), CODE_OF_CONDUCT.md, pull
  request template, dependabot for GitHub Actions, docs/README.md
  documentation map, Indonesian glossary of technical terms, FAQ and
  consistency fixes. No skill behaviour or trigger changed.
## 0.3.3 — 2026-12-16
- Source-coverage audit: all six source projects inventoried item by
  item (246 items) against the nine skills; missing essence added
  originally across every skill (decision ladder, shortcut markers,
  triage, handoff, forcing questions, package legitimacy gate, honest
  verifier, human-only wizard, whole-repo audit, freeze/hard-deny,
  skill eval, and more). SOURCE-COVERAGE.md records per-source status,
  coverage, and what was deliberately not taken. See that file.
## 0.3.2 — 2026-12-16
- One-command tool bootstrap: scripts/bootstrap-tools.sh installs git,
  Node.js LTS + npm, Python 3 + pip, ripgrep, jq, curl, make/build tools
  (Homebrew on macOS, apt on Debian/Ubuntu/WSL, winget commands on
  Windows; --check/--dry-run/--yes, idempotent, asks first).
  scripts/check-tools.py doctor (stdlib, exit code). docs/tools.md.
  README/CHEATSHEET/FAQ tools sections. CI actions bumped locally to
  checkout@v7 + setup-python@v7 (Node 24 native; owner re-pastes the
  workflow file via web UI — GitHub App cannot push workflow paths).
## 0.3.1 — 2026-12-16
- User-side audit release: 60-seconds README with install prompt at top,
  quickstart table, CHEATSHEET.md, WALKTHROUGH.md, FAQ.md (EN+ID),
  SECURITY.md, full Bahasa Indonesia README section, CI workflow running
  validate-pack, issue templates, badges. No skill behaviour changed;
  triggers unchanged. See USER-AUDIT.md.
## 0.3.0 — 2026-12-16
- Intelligence upgrade: hypothesis tournaments, effort allocation and
  stopping rules, parallel synthesis with cross-verification (router);
  first-principles decomposition and riskiest-assumption mapping (align);
  critical path, risk/mitigation, spikes, fastest proof (plan);
  complexity-aware architecture, evolvability, reversibility, threat
  modeling (architecture); layered test strategy, invariants, idempotency,
  concurrency (build); measured simplicity (simple); competing hypotheses
  and cheapest discriminator (debug); adversarial multi-lens panel with
  benchmark-gated performance claims (review); layered verification, safe
  rollout/rollback, learning loop (ship). New templates:
  hypothesis-tournament, threat-model, benchmark-report. "1000x" names the
  ambition, not a measured multiplier.
## 0.2.0 — 2026-12-16
- Workflow coverage audit: added brainstorm, research/discovery, project
  setup, refactor/code health, QA matrix, security pass, performance pass,
  documentation, git workflow, CI/CD gates, observability, migration/
  deprecation, incident/hotfix. New templates: incident, migration.
  WORKFLOW-COVERAGE.md maps every phase to its owner skill.
## 0.1.0 — 2026-12-16
- First release: 9 skills distilled from mattpocock/skills, superpowers,
  ponytail, gstack, BMAD, GSD. Depth modes quick/standard/deep/max,
  no artificial caps, templates, validate-pack script, aspect tests.
