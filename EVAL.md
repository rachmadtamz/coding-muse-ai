# Evaluation plan — prove it, don't claim it

Claims: one skill per phase, no conflicts, depth scales without caps,
code shipped with evidence. Each claim needs a test.

1. **Fresh install**: install from the GitHub URL into a Muse that has
   never seen this pack. Pass: 9 skills detected, no security flags,
   triggers work in English and Indonesian.
2. **Discovery**: skill_search queries per phase, EN+ID. Pass: right
   `coding-*` skill ranks first.
3. **Real coding**: TDD bug fix and a small feature from spec to green
   tests, executed, not narrated.
4. **Simulators**: new user, Indonesian user, English user, mode-max big
   task, quick small task, debugging, review, priority conflicts,
   ambiguous/risky edge cases.
5. **Integrity**: frontmatter, links, placeholders, version consistency,
   attribution, measured pack size (`scripts/validate-pack.py`).
6. **Honesty**: every README claim backed by ASPECT-TEST-RESULTS.md or
   labelled not yet proven. "100x" is ambition/mode name, never a
   measured multiplier.

The measurable part runs as code: `python3 scripts/eval-pack.py`
(trigger uniqueness, description overlap, words per skill, links,
version consistency) and `bash tests/run.sh` (script unit tests,
pass and deliberate-failure cases). Record results with dates in
ASPECT-TEST-RESULTS.md.
