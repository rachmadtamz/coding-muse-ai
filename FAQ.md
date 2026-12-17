# FAQ & Troubleshooting

## What is this, in one sentence?
Nine Muse skills that run your whole coding lifecycle — brainstorm to
incident — distilled from six popular agent-coding projects, with depth
modes and no artificial caps.

## How do I install it?
Send Muse the install prompt in [README.md](README.md) or
[CHEATSHEET.md](CHEATSHEET.md). Muse fetches the repo, installs the nine
skills, and verifies they are active. No account, token, or payment needed;
the repo is public. Then send the standard activation prompt from
[README.md](README.md) ("After installing, say this"): it runs the
validator + eval first, then sets automatic depth with max reserved for
large/risky work. Installed is not activated — without that prompt
nothing is verified and no mode is set.

## Install failed or skills are not active. What now?
1. Check the URL is exactly `https://github.com/rachmadtamz/coding-muse-ai`.
2. Ask Muse: "verify which coding-* skills are active and reinstall any missing".
3. If your Muse uses a skill registry, ask it to validate the registry and
   report the total count before/after.
4. Still stuck: open an issue with Muse's exact error message.

## A skill did not trigger. Why?
Triggers are words plus context. Name the phase explicitly ("pakai
coding-debug untuk bug ini" / "use coding-review on this diff") or use a
trigger phrase from [CHEATSHEET.md](CHEATSHEET.md). Mode words ("mode max",
"gas penuh") always reach the router.

## Does it conflict with other skill packs?
It is designed not to: one skill owns each phase, names are prefixed
`coding-`, and the router states priority when rules collide. It pairs
cleanly with [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai)
(output style + memory there, coding lifecycle here). If you also run the
full source packs (superpowers, BMAD, …), expect overlap in planning/TDD
rituals; this pack alone is the distilled set.

## Which programming languages are supported?
All of them, each with a dedicated lens in
[docs/languages.md](docs/languages.md): detection from the repo
manifest, idiomatic patterns, the traps AI-written code falls into,
test strategy, and exact verify commands. Full lenses cover Rust, Go,
TypeScript/JavaScript, Python, Java, Kotlin, Swift, C, C++, C#, PHP,
Ruby, Elixir/Erlang, Haskell/OCaml/F#, Scala, Dart/Flutter, R, Julia,
Lua, Perl, shell, SQL, Solidity, Move, Zig, Nim/Crystal, and HTML/CSS.
A rare or unknown language is researched from its official
documentation first; APIs are never invented. Honest scope: a lens is
principles plus tooling, not a bundled compiler — the language
toolchain must exist on the machine (or be installed with your
permission) before results are claimed verified. Skill text is English
with Indonesian triggers; you can work in either language.

## How do I update?
Ask Muse to reinstall from the same URL; new versions replace the old
skills. Check [CHANGELOG.md](CHANGELOG.md) for what changed. Your project
files and memory are untouched by an update. Copy-paste prompt:

> "Update this pack to the latest version from https://github.com/rachmadtamz/coding-muse-ai, run its validator/eval, and report the version before and after."

## How do I uninstall?
Ask Muse to remove the nine `coding-*` skills and validate the registry.
Nothing else on your system was installed: no binaries, no daemons, no
telemetry, no accounts.

## Do I install Node.js, Python, etc. one by one?
No. One command installs the core set together:
`bash scripts/bootstrap-tools.sh --yes` (git, Node.js LTS + npm,
Python 3 + pip, ripgrep, jq, curl, make/build tools; Homebrew on macOS,
apt on Debian/Ubuntu/WSL, winget commands printed on Windows).
`python3 scripts/check-tools.py` reports what is present or missing.
Inside Muse most tools are already built in. See
[docs/tools.md](docs/tools.md).

## Is "1000x" a measured claim?
No. It names the ambition and the max mode. Measured results are in
[ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) and
[AUDIT-RESULTS.md](AUDIT-RESULTS.md); anything not measured there is not
claimed. This pack cannot bypass Muse's own platform or safety limits.

## Does it send my code anywhere?
No. The pack is Markdown skills, templates, and small local scripts
(validator, eval, tool doctor/bootstrap) you can read before running.
Skills/templates contain no telemetry and handle no secrets; the optional bootstrap script calls your OS package manager (network, sudo on Linux) only when you run it. See
[SECURITY.md](SECURITY.md).

---

## Tanya Jawab (Bahasa Indonesia)

**Cara instal?** Kirim prompt instal di README ke Muse, lalu minta
verifikasi 9 skill aktif. Tanpa akun/token/bayaran, repo-nya publik.

**Skill tidak terpicu?** Sebut fasenya eksplisit, mis. "pakai coding-debug
untuk bug ini", atau pakai kata pemicu di CHEATSHEET.md.

**Bahasa pemrograman apa saja?** Semua, dengan lensa khusus per bahasa
di docs/languages.md (idiom, jebakan khas AI, strategi tes, perintah
verifikasi persis): Rust, Go, TypeScript/JavaScript, Python, Java,
Kotlin, Swift, C, C++, C#, PHP, Ruby, Elixir/Erlang, Haskell/OCaml/F#,
Scala, Dart/Flutter, R, Julia, Lua, Perl, shell, SQL, Solidity, Move,
Zig, Nim/Crystal, HTML/CSS. Bahasa langka diriset dari dokumentasi
resminya dulu, API tidak dikarang. Lensa adalah prinsip + tooling,
bukan compiler bawaan.

**Update?** Prompt siap tempel:

> "Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/coding-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah."

**Uninstall?** Minta Muse menghapus 9 skill `coding-*`. Tidak ada
binary, daemon, atau telemetri yang tertinggal.

**Tools instal satu per satu?** Tidak. Satu perintah:
`bash scripts/bootstrap-tools.sh --yes` memasang git, Node.js LTS,
Python 3, ripgrep, jq, curl, dan make sekaligus;
`python3 scripts/check-tools.py` memeriksa yang sudah ada. Panduan:
docs/tools.md.

**"1000x" terukur?** Tidak, itu nama ambisi/mode. Angka terukur ada di
ASPECT-TEST-RESULTS.md dan AUDIT-RESULTS.md.
