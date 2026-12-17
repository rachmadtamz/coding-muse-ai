![Coding Muse AI](assets/banner.svg)

# Coding Muse AI

![version](https://img.shields.io/badge/version-0.5.1-blue)
![skills](https://img.shields.io/badge/skills-9-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)
![for Muse](https://img.shields.io/badge/for-muse.ai-purple)
[![validate-pack](https://github.com/rachmadtamz/coding-muse-ai/actions/workflows/validate.yml/badge.svg)](https://github.com/rachmadtamz/coding-muse-ai/actions/workflows/validate.yml)

*One install, nine coding skills, no artificial caps. "1000x" names the ambition and the max mode, not a measured multiplier.*

Version 0.5.1 — see [CHANGELOG.md](CHANGELOG.md).

## 60 seconds

**What:** the complete coding lifecycle for [Muse](https://muse.ai) —
brainstorm, align, spec, plan, architecture, build, debug, review, ship,
incident — as nine skills with one owner per phase distilled from six popular
agent-coding projects. **For whom:** anyone who codes with Muse and wants
maximum depth without installing hundreds of overlapping skills.
**Difference:** one owner per phase, depth modes that scale instead of
caps that shrink, hypothesis tournaments and adversarial review in max
mode, evidence before "done".

**Install — copy this to Muse:**

> Install this skill pack: https://github.com/rachmadtamz/coding-muse-ai
> Then verify all 9 skills are active: coding-muse-ai, coding-align,
> coding-plan, coding-architecture, coding-build, coding-simple,
> coding-debug, coding-review, coding-ship.

> Instal paket skill ini: https://github.com/rachmadtamz/coding-muse-ai
> Lalu verifikasi 9 skill aktif: coding-muse-ai, coding-align,
> coding-plan, coding-architecture, coding-build, coding-simple,
> coding-debug, coding-review, coding-ship.

**After installing, say this (standard activation)** — installing only
puts the skills in place; this prompt verifies them first, then sets
how depth is picked:

> Activate this pack: run its validator + eval and report the results
> as they are. Verify all 9 skills are active and list them. Pick
> coding depth automatically: quick for small tasks, standard/deep for
> larger ones, max only for large/risky work or when I say "mode max"
> / "gas penuh". Do not run any other script (including tool
> bootstrap) without my permission.

**Subset only — installing just these two packs (coding +
efisiensi, 2 of the 4 family packs)? Use this one instead:**

> Activate both packs: run the efisiensi-muse-ai validator and the
> coding-muse-ai validator + eval, and report the results as they are.
> Then turn on lean mode + focus mode and save them as my standing
> preference. Verify all 6 efisiensi skills and 9 coding skills are
> active and list them. For coding, pick depth automatically: quick
> for small tasks, standard/deep for larger ones, max only for
> large/risky work or when I say "mode max" / "gas penuh". Do not run
> any other script without my permission.

**All four packs — install + activate in one prompt:**

> "Install and activate all four Muse skill packs: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Run each pack's validator and eval where provided and report the results as they are. Turn on lean mode + focus mode and save them as my standing preference. Verify all 33 skills are active (6 efisiensi + 9 coding + 9 video + 9 hunter) and list them. Pick depth automatically; max only for large or high-value work or when I say "mode max" / "gas penuh". For bug hunting, always start from the scope gate. Do not offer choices and do not run any other script without my permission. Report each pack's version, validator/eval results, and the full skill list."

Target platform: Meta's [Muse](https://muse.ai) personal agent.
Using Muse Code instead? Clone this repo, then from its root run
`muse skills validate .` and `muse skills install . --scope user`
(add `--force` when reinstalling/updating). That path is documented by
Meta but not yet tested against this repo.

**First try:** "Mode max, bangun fitur X sampai terbukti jalan." ·
[Cheat sheet](CHEATSHEET.md) · [Walkthrough](WALKTHROUGH.md) ·
[Language lenses](docs/languages.md) ·
[Examples by language](EXAMPLES-LANGUAGES.md) ·
[FAQ](FAQ.md) · [Bahasa Indonesia](#bahasa-indonesia)

A coding skill pack for [Muse](https://muse.ai) that distils the best
side of six popular agent-coding projects into nine skills with one owner per phase:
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

## Quickstart — say this, expect that

| You say | Mode/phase | Muse does |
|---|---|---|
| "Ganti label tombol jadi Simpan." | quick | Changes it, runs the test, one-line report |
| "Bangun fitur ekspor CSV." | standard | Brief align, plan, TDD vertical slice, self-review |
| "Desain ulang arsitektur pembayaran." | deep | Research, spec, architecture review, adversarial panel |
| "Mode max: bangun platform X." | max | Parallel subagents, hypothesis tournament, eval, iterate until proven |
| "Uji ide ini dulu: ..." | align | Grills framing, fixes shared language before code |
| "Kenapa error ini?" + stack trace | debug | Reproduces first, root cause with evidence, regression test |
| "Review diff ini secara adversarial." | review | Multi-lens panel, concrete attack scenarios, QA |
| "Selesai, kirim." | ship | Verifies against spec, PR with evidence, rollback noted |

Full trigger list: [CHEATSHEET.md](CHEATSHEET.md). End-to-end example:
[WALKTHROUGH.md](WALKTHROUGH.md).

## Language lenses (v0.5.0)

Any language you name gets a dedicated lens from
[docs/languages.md](docs/languages.md): detection from the repo
manifest, idiomatic patterns, the traps AI-written code falls into in
that language, test strategy, and the exact verify commands that gate
shipping. Full lenses for Rust, Go, TypeScript/JavaScript, Python,
Java, Kotlin, Swift, C, C++, C#, PHP, Ruby, Elixir/Erlang,
Haskell/OCaml/F#, Scala, Dart/Flutter, R, Julia, Lua, Perl, shell,
SQL, Solidity, Move, Zig, Nim/Crystal, and HTML/CSS. A rare or unknown
language triggers research into its official documentation first —
APIs are never invented. Honest scope: a lens is principles plus
tooling, not a bundled compiler; the toolchain must exist (or be
installed with your permission) before anything is claimed verified.
Measured exercise: [LANGUAGE-TESTS.md](LANGUAGE-TESTS.md).

## Modes

- `quick` small and clear: act, verify, report.
- `standard` normal feature/bugfix: align briefly, plan, TDD, self-review.
- `deep` large or risky: research, spec, architecture review, adversarial review.
- `max` ("mode max", "gas penuh", "100x", "maksimalkan"): parallel
  subagents, review panel, eval before/after, iterate until proven.

## Tools — one command, not one by one

Core coding tools (git, Node.js LTS + npm, Python 3 + pip, ripgrep, jq,
curl, make/build tools) install together:

```bash
bash scripts/bootstrap-tools.sh          # check, show plan, ask first
bash scripts/bootstrap-tools.sh --yes    # install missing, no prompt
python3 scripts/check-tools.py           # doctor: versions or MISSING
```

macOS via Homebrew, Debian/Ubuntu/WSL via apt, Windows via printed
winget commands. Idempotent, asks before installing, no hidden
downloads. Inside Muse most tools are already built in; this is for
your machine and CI. Full guide: [docs/tools.md](docs/tools.md).

## Included tools and templates

- `scripts/bootstrap-tools.sh` — one-command tool bootstrap (above).
- `scripts/check-tools.py` — tool doctor, stdlib only, meaningful exit code.
- `scripts/validate-pack.py` — validates frontmatter, internal links,
  placeholders, and measures pack size. Run: `python3 scripts/validate-pack.py`
- `scripts/eval-pack.py` — measured eval: trigger uniqueness, description
  overlap, words per skill, version consistency. Numbers, not claims.
- `tests/` — unit tests for every script, pass and deliberate-failure
  cases. Run everything: `bash tests/run.sh`
- [docs/README.md](docs/README.md) — map of every document by question.
- `templates/` — spec, plan/STATE, ADR, glossary, review, ship report, incident, migration,
  hypothesis tournament, threat model, benchmark report.
- [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md) — one-by-one audit of all six
  source projects: what essence is in, what was added in v0.3.3, what was
  deliberately not taken and why.
- [WORKFLOW-COVERAGE.md](WORKFLOW-COVERAGE.md) — every coding phase mapped to its owner skill: brainstorm to incident.
- `docs/muse-tools.md` — how each phase maps to Muse tools.
- [EXAMPLES.md](EXAMPLES.md) — worked examples per phase and mode.
- [docs/languages.md](docs/languages.md) — language lenses: detection,
  idiom, AI traps, test strategy, verify commands per language.
- [LANGUAGE-TESTS.md](LANGUAGE-TESTS.md) — measured language-lens
  exercises (Python/JS run, Rust/Go static review).
- [EXAMPLES-LANGUAGES.md](EXAMPLES-LANGUAGES.md) — JavaScript/TypeScript,
  Python, Rust/Go, and web project examples.
- [RELEASE-v0.5.1.md](RELEASE-v0.5.1.md) — paste-ready release notes
  (tag, title, body) for the owner; earlier:
  [RELEASE-v0.4.0.md](RELEASE-v0.4.0.md).
- `assets/banner.svg` — README banner (name, 9 skills, phase flow).
- [CHEATSHEET.md](CHEATSHEET.md) — main triggers and modes on one page.
- [WALKTHROUGH.md](WALKTHROUGH.md) — one request, end to end.
- [FAQ.md](FAQ.md) — install help, conflicts, update, uninstall.
- [SECURITY.md](SECURITY.md) — no telemetry, no secrets, how to report.
- [EVAL.md](EVAL.md) — evaluation plan; [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) — measured results.
- [BENCHMARK-PROTOCOL.md](BENCHMARK-PROTOCOL.md) — blind A/B protocol: clean Muse vs both packs, judged by someone who does not know which is which. The pack author is forbidden from judging. Internal run: [BENCHMARK-RESULTS.md](BENCHMARK-RESULTS.md) — packs 6 wins, control 2, ties 2; verdict by pre-decided thresholds: no clear effect yet.

## The four-pack family

Four packs, one owner per territory, no overlap. Install one or all
four (33 skills total):

| You need | Pack |
|---|---|
| Output style, focus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) |
| Building software | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) (this pack) |
| Any kind of video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) |
| Bug hunting / bug bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) |

## Update

> "Update this pack to the latest version from https://github.com/rachmadtamz/coding-muse-ai, run its validator/eval, and report the version before and after."

## Honest limits

This is a distillation of principles, not a replacement for the full
source projects (their CLIs, hooks, browser QA, and hundreds of skills are
not included). Claims here are limited to what [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md)
measures locally; real-world proof needs other users and controlled
benchmarks. Attribution and licenses: [ATTRIBUTION.md](ATTRIBUTION.md).

---

## Bahasa Indonesia

Coding Muse AI adalah paket skill coding khusus [Muse](https://muse.ai):
gabungan intisari terbaik enam proyek coding agent — mattpocock/skills,
superpowers, ponytail, gstack, BMAD, dan GSD — menjadi 9 skill tanpa
tabrakan dan tanpa batas buatan. Satu skill pemilik tiap fase: brainstorm
dan align, spec dan perencanaan, arsitektur, build dengan TDD,
kesederhanaan, debugging, review adversarial, ship dan incident.

**Instalasi satu langkah** — kirim ke Muse:

> Instal paket skill ini: https://github.com/rachmadtamz/coding-muse-ai
> Lalu verifikasi 9 skill aktif: coding-muse-ai, coding-align,
> coding-plan, coding-architecture, coding-build, coding-simple,
> coding-debug, coding-review, coding-ship.

**Setelah instalasi, katakan ini (aktivasi baku)** — instalasi hanya
memasang skill; prompt ini memverifikasi dulu, lalu mengatur cara
kedalaman dipilih:

> Aktifkan paket ini: jalankan validator dan eval-nya, laporkan
> hasilnya apa adanya. Verifikasi 9 skill aktif, sebutkan daftarnya.
> Pakai kedalaman coding otomatis: quick untuk tugas kecil,
> standard/deep untuk tugas besar, mode max hanya untuk tugas
> besar/berisiko atau saat saya bilang "mode max" / "gas penuh".
> Jangan jalankan script lain (termasuk bootstrap tools) tanpa izin
> saya.

**Subset saja — instal dua paket ini saja (coding + efisiensi,
2 dari 4 paket keluarga)? Pakai yang ini:**

> Aktifkan kedua paket: jalankan validator efisiensi-muse-ai serta
> validator dan eval coding-muse-ai, laporkan hasilnya apa adanya.
> Setelah itu nyalakan mode hemat + mode fokus dan simpan sebagai
> preferensi tetap saya. Verifikasi 6 skill efisiensi dan 9 skill
> coding aktif, sebutkan daftarnya. Untuk coding pakai kedalaman
> otomatis: quick untuk tugas kecil, standard/deep untuk tugas besar,
> mode max hanya untuk tugas besar/berisiko atau saat saya bilang
> "mode max" / "gas penuh". Jangan jalankan script lain tanpa izin saya.

**Keempat paket — instal + aktifkan dalam satu prompt:**

> "Instal dan aktifkan keempat paket skill Muse: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Jalankan validator dan eval tiap paket bila tersedia, laporkan hasilnya apa adanya. Nyalakan mode hemat + mode fokus dan simpan sebagai preferensi tetap saya. Verifikasi 33 skill aktif (6 efisiensi + 9 coding + 9 video + 9 hunter) dan sebutkan daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas besar/bernilai tinggi atau saat saya bilang "mode max" / "gas penuh". Untuk berburu bug, selalu mulai dari gerbang scope. Jangan beri pilihan dan jangan jalankan script lain tanpa izin saya. Laporkan versi tiap paket, hasil validator/eval, dan daftar lengkap skill."

**Mode kedalaman** menyesuaikan besar tugas, bukan membatasinya:
`quick` untuk tugas kecil, `standard` untuk fitur/bug biasa, `deep` untuk
yang besar/berisiko, dan `max` ("mode max", "gas penuh", "1000x",
"maksimalkan") untuk kedalaman penuh: subagent paralel, turnamen
hipotesis, panel review adversarial, dan iterasi sampai kriteria sukses
terbukti. Permintaan singkat bukan plafon: Muse bekerja sedalam dan
seluas yang tujuanmu layak dapatkan, tetap terarah dan jelas.

**Coba pertama kali:** "Mode max, bangun fitur X sampai terbukti jalan."
Daftar pemicu lengkap ada di [CHEATSHEET.md](CHEATSHEET.md), contoh utuh
di [WALKTHROUGH.md](WALKTHROUGH.md), tanya jawab di [FAQ.md](FAQ.md).

**Bahasa pemrograman:** semua, dengan lensa khusus per bahasa di
[docs/languages.md](docs/languages.md): Rust, Go, TypeScript/JavaScript,
Python, Java, Kotlin, Swift, C, C++, C#, PHP, Ruby, Elixir/Erlang,
Haskell/OCaml/F#, Scala, Dart/Flutter, R, Julia, Lua, Perl, shell, SQL,
Solidity, Move, Zig, Nim/Crystal, HTML/CSS. Tiap lensa berisi idiom yang
benar, jebakan khas kode buatan AI, strategi tes, dan perintah verifikasi
persis yang jadi gerbang ship. Bahasa langka/tak dikenal: Muse riset
dokumentasi resminya dulu, tidak mengarang API. Jujur: lensa adalah
prinsip + tooling, bukan compiler bawaan; toolchain harus benar-benar ada
(atau dipasang atas izinmu) sebelum klaim terverifikasi.

**Tools satu perintah** — tidak instal satu per satu (git, Node.js LTS,
Python 3, ripgrep, jq, curl, make):

```bash
bash scripts/bootstrap-tools.sh --yes
python3 scripts/check-tools.py
```

Panduan lengkap: [docs/tools.md](docs/tools.md).

**Istilah singkat:** TDD = tes ditulis dulu, gagal, baru kode dibuat
sampai tes lulus. ADR = catatan keputusan arsitektur dan alasannya.
PR = pull request, usulan perubahan kode untuk direview. CI =
pemeriksaan otomatis di GitHub setiap ada perubahan. Review
adversarial = review yang sengaja menyerang kode sendiri mencari
celah. Turnamen hipotesis = beberapa pendekatan bersaing dinilai,
yang menang dibuktikan dengan eksperimen.

**Jujur soal klaim:** "1000x" adalah nama ambisi dan mode, bukan pengali
terukur. Angka terukur ada di
[ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) dan
[AUDIT-RESULTS.md](AUDIT-RESULTS.md). Paket ini tidak bisa dan tidak
mengklaim bisa melewati batas platform/keamanan Muse. Pagar yang tetap:
secret tidak disimpan, tindakan destruktif dikonfirmasi, "selesai" wajib
terverifikasi.

**Keluarga empat paket** — satu pemilik tiap wilayah, tanpa tumpang
tindih; instal satu atau keempatnya (total 33 skill):

| Butuh apa | Paket mana |
|---|---|
| Gaya output, fokus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) |
| Membangun software | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) (paket ini) |
| Semua jenis video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) |
| Berburu bug / bug bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) |

**Update:**

> "Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/coding-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah."
