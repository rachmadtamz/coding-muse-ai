# Release v0.4.0 — paste-ready notes

GitHub App used by Muse cannot create releases, so the repository
owner pastes these once in the web UI (Releases -> Draft a new
release, tag `v0.4.0`). Everything below is ready to copy.

Title: Coding Muse AI v0.4.0 — tested scripts, measured eval

### English

Hardening release. No skill behaviour or trigger changed; everything
around the nine skills got provable.

- Script unit tests with deliberate-failure cases: validator, eval,
  tool doctor, bootstrap dry-run/check on an empty PATH. One command:
  `bash tests/run.sh`.
- Measured eval harness (`scripts/eval-pack.py`): trigger uniqueness
  across skills, description overlap, words per skill, link and
  version consistency — numbers, not claims.
- Code of conduct, pull request template, dependabot for GitHub
  Actions (CI never rots on a deprecated runtime again), and a
  documentation map (`docs/README.md`).
- Indonesian glossary of technical terms; FAQ and consistency fixes.

Install: tell Muse "Install this skill pack:
https://github.com/rachmadtamz/coding-muse-ai then verify all 9 skills
are active."

### Bahasa Indonesia

Rilis pengerasan. Perilaku dan trigger skill tidak berubah; semua di
sekeliling sembilan skill jadi bisa dibuktikan.

- Unit test skrip dengan kasus gagal disengaja: validator, eval,
  doctor tools, bootstrap dry-run/check di PATH kosong. Satu perintah:
  `bash tests/run.sh`.
- Eval harness terukur (`scripts/eval-pack.py`): keunikan trigger,
  overlap description, kata per skill, konsistensi link dan versi.
- Code of conduct, template pull request, dependabot untuk GitHub
  Actions, dan peta dokumentasi (`docs/README.md`).
- Glosarium istilah teknis bahasa Indonesia; perbaikan FAQ dan
  konsistensi.

Instal: katakan ke Muse "Instal paket skill ini:
https://github.com/rachmadtamz/coding-muse-ai lalu verifikasi 9 skill
aktif."
