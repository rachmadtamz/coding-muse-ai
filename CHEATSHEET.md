# Cheat Sheet — Coding Muse AI

One page. Main triggers, modes, and phase owners. English and Indonesian work.

## Install (copy, paste to Muse)

> Install this skill pack: https://github.com/rachmadtamz/coding-muse-ai
> Then verify all 9 skills are active: coding-muse-ai, coding-align,
> coding-plan, coding-architecture, coding-build, coding-simple,
> coding-debug, coding-review, coding-ship.

> Instal paket skill ini: https://github.com/rachmadtamz/coding-muse-ai
> Lalu verifikasi 9 skill aktif: coding-muse-ai, coding-align,
> coding-plan, coding-architecture, coding-build, coding-simple,
> coding-debug, coding-review, coding-ship.

## Activate (copy, paste to Muse after installing)

> Activate this pack: run its validator + eval and report the results
> as they are. Verify all 9 skills are active and list them. Pick
> coding depth automatically: quick for small tasks, standard/deep for
> larger ones, max only for large/risky work or when I say "mode max"
> / "gas penuh". Do not run any other script (including tool
> bootstrap) without my permission.

Both packs installed? Use the combined activation prompt in
[README.md](README.md) instead — same text in both repos.

## Depth modes

| Say | Mode | What happens |
|---|---|---|
| (nothing) | auto | Depth picked from complexity × stakes |
| "quick", "cepat saja" | quick | Act, verify, one-line report |
| "standard", "biasa saja" | standard | Brief align, plan, TDD, self-review |
| "deep", "mendalam" | deep | Research, spec, architecture + adversarial review |
| "mode max", "gas penuh", "100x", "1000x", "maksimalkan" | max | Parallel subagents, hypothesis tournament, review panel, eval, iterate until proven |
| "stop max", "normal mode", "mode normal" | off | Back to auto depth |

## Phase → skill → trigger words

| Phase | Skill | Say (EN / ID) |
|---|---|---|
| Brainstorm, align, research | `coding-align` | "grill me", "brainstorm", "uji ide ini", "tanya saya dulu", "riset dulu" |
| Spec, tickets, plan, setup | `coding-plan` | "write a spec", "buat spec", "pecah jadi tiket", "setup proyek", "mulai proyek baru" |
| Architecture, refactor, migration | `coding-architecture` | "architecture", "arsitektur", "desain sistem", "refactor", "rapikan codebase", "migrasi" |
| Build, TDD, git, docs | `coding-build` | "implement", "bangun", "kerjakan", "TDD", "implementasikan spec", "dokumentasi" |
| Simplify, tech debt | `coding-simple` | "keep it simple", "sederhana saja", "jangan over-engineering", "utang teknis" |
| Debug | `coding-debug` | "debug", "perbaiki bug", "kenapa error", "flaky", "regression" |
| Review, QA, security, performance | `coding-review` | "review", "audit kode", "cek keamanan", "QA", "performa", "CI" |
| Ship, release, incident, retro | `coding-ship` | "ship", "rilis", "buat PR", "selesai, kirim", "insiden", "hotfix", "rollback", "retro" |
| Router / which skill | `coding-muse-ai` | "coding mode", "mode coding", "turnamen hipotesis", "benchmark" |

## First commands to try

1. "Mode max, bangun fitur [X] sampai terbukti jalan." → full depth pipeline.
2. "Uji ide ini dulu sebelum coding: [ide]." → align grills the framing.
3. "Kenapa error ini? [tempel error]" → debug loop: reproduce first.
4. "Review diff ini secara adversarial." → multi-lens panel with evidence.
5. "Sederhana saja: [tugas kecil]." → quick mode, smallest complete fix.

## Languages

Name any language ("pakai Rust", "in Go", "lensa bahasa") and the
matching lens from docs/languages.md loads before work starts: idiom,
AI traps, test strategy, exact verify commands. Full lenses: Rust, Go,
TypeScript/JavaScript, Python, Java, Kotlin, Swift, C, C++, C#, PHP,
Ruby, Elixir/Erlang, Haskell/OCaml/F#, Scala, Dart/Flutter, R, Julia,
Lua, Perl, shell, SQL, Solidity, Move, Zig, Nim/Crystal, HTML/CSS.
Rare language: official docs researched first, APIs never invented.

## Tools — one command

```bash
bash scripts/bootstrap-tools.sh --yes   # git, Node LTS, Python 3, rg, jq, curl, make
python3 scripts/check-tools.py          # doctor: versions or MISSING
```

Or tell Muse: "instal tools coding yang dibutuhkan". Guide: docs/tools.md.

## Rules that never bend

- "Done" means verified with evidence, never just written.
- Secrets and other people's personal data are never stored.
- Destructive or irreversible actions are confirmed first, in full sentences.
- No artificial caps: output scales to the task, not to a word/step limit.
