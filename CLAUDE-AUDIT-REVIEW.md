# External audit review (Claude) — 2026-12-16

An external audit by Claude proposed fixes to this pack. Each claim was
verified against the repo before anything was applied. The audit was
based on the pre-0.4.1 tree, so its version label collided with our
0.4.1 (benchmark protocol); accepted items land here as 0.4.2.

| # | Claim | Verdict | Evidence / decision |
|---|---|---|---|
| 1 | `coding-plan` frontmatter is invalid YAML; skill risks failing to load; validator still said OK | **True — real bug, accepted** | `yaml.safe_load` failed on `Issue triage states: needs-info…` (colon+space in a plain scalar); the other 8 skills parsed. Fixed to parentheses. Validator now parses frontmatter as YAML (PyYAML when available, targeted heuristic otherwise) and a deliberate-failure test covers it. All 15 skills across both packs re-checked with a real YAML parser. |
| 2 | `muse-engineering` competes with `coding-*` for coding work | **True, accepted adapted** | Overlap was real and no precedence rule existed. Router now states `muse-engineering` is the coding fallback when this pack is absent; explicit user request and non-coding research/audit stay its territory. Mirrored in Efisiensi Muse AI. |
| 3 | Depth principle (100–1000x beyond the ask) conflicts with not adding features; extra features need user approval | **Rejected as written; narrow guard accepted** | The no-limit principle is the pack owner's explicit instruction: depth and breadth maximal in service of the user's goal, no artificial caps. Replacing it with approval-gated expansion would reverse that instruction. Accepted narrow form: breadth serving the goal needs no permission; a genuinely new feature outside the goal (or risky/costly) is proposed first. |
| 4 | "mode normal" should switch max off in the router | **True, accepted** | Already in CHEATSHEET; router now says it too. |
| 5 | Target platform statement + Muse Code install line | **Partly accepted** | Platform statement accepted (Meta's Muse, muse.ai). The Muse Code command is documented by Meta but **unverified against this repo**; README labels it untested, with clone requirement and `--force` on reinstall. Not presented as a supported route. |
| 6 | Remove BENCHMARK-PROTOCOL.md from README/validator | **Rejected — stale base** | The audit predated 0.4.1. The protocol stays. |

Verdict: the audit found one real bug we had missed (invalid YAML
frontmatter that our own validator could not see) and two genuine
clarity gaps (precedence, mode-off wording). Its scope restriction was
rejected because it contradicts the owner's explicit no-limit
instruction; the narrow outside-the-goal guard was kept.
