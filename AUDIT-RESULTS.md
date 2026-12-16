# Audit total + uji coding nyata — 2026-12-16

## Audit kedua paket (coding-muse-ai + efisiensi-muse-ai)
- Validator coding: OK (9 skill, 0,16 dtk). Frontmatter 15/15, link internal 0 rusak,
  placeholder 0, plafon kaku 0, instruksi simpan secret 0, versi 0.2.0 konsisten.
- Discovery 10 query EN+ID: awal 9/10 peringkat 1; description coding-ship ditajamkan
  ("Ship, release, changelog, verify" di depan) -> 10/10 peringkat 1.
- Ukuran: coding 3.847 kata/9 skill (router terberat 612), efisiensi 2.560 kata/6 skill
  (router 603). Overlap yang disengaja: muse-engineering (umum) vs coding-* (lifecycle
  coding dalam); router masing-masing menentukan pemilik fase, bukan duplikat.
- Registry 535 skill valid, 0 duplikat id, aktivasi native 15/15 ada.
- GitHub = lokal sebelum audit ini; inspect URL publik kedua repo bersih (flag kosong).

## Uji coding end-to-end: TaskQueue prioritas + retry + persistensi JSON (/tmp)
Fase: align/spec + plan tiket + arsitektur mini tertulis -> TDD -> review adversarial
-> benchmark -> optimasi -> ship report.
- Red: tes ditulis dulu, gagal ModuleNotFoundError exit=1.
- Green v1: 3/3 tes lulus (prioritas+FIFO, retry/dead-letter, persistensi).
- Review adversarial menemukan: (1) pop sort ulang O(n log n) tiap ambil — bottleneck;
  (2) save tidak atomik; (3) seq tidak dipulihkan setelah load; (4) prioritas invalid lolos.
- Tes regresi ditambah: 1 gagal nyata (prioritas invalid), lalu akar diperbaiki:
  heapq, save atomik tmp+replace, seq dipulihkan, validasi tipe, error file korup jelas.
- Green final: 6/6 tes lulus exit=0.
- Benchmark pop 10.000 tugas: 9,43 dtk -> 0,009 dtk (sekitar 1000x lebih cepat).

## Ship report
Changed: description coding-ship; AUDIT-RESULTS.md ini.
Verified: validator, discovery 10/10, registry, inspect publik, 6/6 tes, benchmark.
Unverified: instalasi di Muse orang lain, umpan balik pengguna nyata, benchmark buta.

## v0.3.0 intelligence upgrade — hard test (2026-12-16)

Discovery: 10/10 EN+ID queries rank 1 after adding hypothesis-tournament
triggers to the router. Validator OK, pack 4,838 skill words, no hard caps,
no secret-storage instruction. Registry valid 535 after reinstall.

Hard coding project (real execution, /tmp): thread-safe per-key rate
limiter with persistence.
- TDD red: ModuleNotFoundError, exit 1.
- Naive sliding-window v1 failed the refill-semantics test (adversarial
  finding: window expiry != token refill).
- Token-bucket v2 (O(1), invariants stated, atomic persistence, corrupt
  state raises): 4/4 tests pass exit 0, including concurrent exactness
  (100 allowed of 500 racing checks) and persistence round-trip.
- Benchmark, 20,000 checks: naive timestamp scan 12.536s vs token bucket
  0.019s = ~656x faster. At 200,000 checks the naive scan did not finish
  within 122s. Correctness held by the same test suite.

Simulators (same-model, marked as such): ambiguous large task -> align
asks highest-information question, tournament before architecture; risky
task -> threat model + verification floor; max vs quick -> depth scales,
quick stays one line; priority conflict -> safety/truth and verification
floor win over brevity and over "just code it" instructions.
