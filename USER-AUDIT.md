# User-side audit — 2026-12-16 (v0.3.1)

Audited as a new user, not as the author. Findings and fixes:

| # | User side | Found | Fixed |
|---|---|---|---|
| 1 | First 60 seconds | Install prompt buried below the skill table; no who/why/difference up top | Badges, 60-seconds section, copy-paste install EN+ID at the very top |
| 2 | Quickstart | Only "try mode max" | Quickstart table: say this -> mode/phase -> expected behaviour, 8 rows |
| 3 | Cheat sheet | Triggers scattered across 9 descriptions | CHEATSHEET.md: modes, phase owners, EN+ID triggers, first commands |
| 4 | Indonesian users | Summary paragraph only | Full Bahasa Indonesia section: install, modes, first try, languages, honest claims |
| 5 | FAQ/troubleshooting | Absent | FAQ.md EN+ID: install failure, no-trigger, conflicts, update, uninstall, languages, claims, privacy |
| 6 | End-to-end example | Per-phase snippets only | WALKTHROUGH.md: one short request through all phases to verified ship report |
| 7 | Trust | Evidence existed but scattered; no security note | SECURITY.md; README links evidence, attribution, honest limits up front |
| 8 | GitHub polish | No CI, no issue templates, no badges | validate-pack CI workflow, bug/feature issue templates, static accurate badges |
| 9 | Accuracy | Version/claims checked against repo | 0.3.1 consistent; 9 skills; no measured-1000x claim anywhere |
| 10 | Sharpness/overlap | Router owns phases; efisiensi-muse-ai owns output/memory | No duplicate function found; boundary stated in README and FAQ |

Still not proven from here: first-run experience in another person's Muse,
real-user feedback, controlled blind benchmarks. CI workflow file is prepared locally (.github/workflows/validate.yml,
YAML-validated) but the GitHub App used for pushing lacks the workflows
permission (403 on that path, verified 2026-12-16), so it is not on
GitHub yet; the repo owner can add it via the GitHub web UI in one paste,
after which CI runs the validator on every push/PR.
