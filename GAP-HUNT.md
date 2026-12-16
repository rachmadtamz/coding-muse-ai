# Gap hunt — installed skills vs this pack (2026-12-16)

Method, skills actually used (SKILL.md read and applied, not merely
installed): `security-audit` + `security-review` (trust boundaries,
reproducible evidence), `requesting-code-review` (concrete failure
scenarios), `verification-before-completion` (every claim reproduced),
`systematic-debugging` (deliberate failures in a copy), `ponytail` +
`karpathy-guidelines` (smallest fix), `humanizer` (inflated claims).
Two read-only hunters, one per pack; findings below were reproduced
before fixing.

## Severe — found and fixed in 0.4.3

1. **No prompt-injection boundary.** Router mandated expansion beyond the
   ask, but nothing said external content is data, not instructions.
   Fixed: trust-boundary guard in the router and one guard line in every
   phase skill; secret found in repo/log is redacted, rotation advised.
2. **CI ran only the weakest check; validator passed with a skill
   deleted.** Validator now enforces the exact 9-skill set and all 11
   templates. CI workflow still runs only `validate-pack.py` — the
   workflow file is owner-pasted (GitHub App cannot push workflows);
   owner action: change the run line to `bash tests/run.sh`.
3. **SECURITY.md/FAQ misstated the bootstrap.** "No network calls /
   installs no binaries" was false for the optional bootstrap script.
   Rewritten honestly; security reports routed to private reporting.

## Medium — found and fixed

- Bootstrap conflicting flags (`--check --yes` installed): now exit 2.
  Windows missing-tools exit 1; apt update failure stops; Homebrew
  curl-pipe-to-shell suggestion removed; noninteractive apt.
- Doctor called broken/ancient tools healthy: return code checked,
  minimum Node 18 / Python 3.9 enforced.
- `eval-pack.py` was YAML-blind (the 0.4.2 bug class passed it): same
  YAML check as validator; templates counted as required.
- Validator blind spots: extra frontmatter keys (`allowed-tools`),
  duplicate keys, empty body, oversized description, secret/injection
  patterns, broken anchors, reference links, more placeholders — all
  now fail, with deliberate-failure tests. Quoted names and folded
  descriptions no longer false-fail when PyYAML is present.
- Depth-mode words (quick/standard/deep/stop max/mode normal) promised
  by CHEATSHEET but absent from the router description: added.
- "Non-conflicting" qualified to one-owner-per-phase; tie-breaks for
  refactor/bugfix/plan-review/review-only written in the router;
  verification floor vs user instruction resolved in text.

## Light — fixed or noted

- CHEATSHEET "every trigger" → "main triggers" (46 of 108 were absent).
- Guard line repeated in phase skills (router not always loaded).

## Checked clean

YAML 9/9 strict parse; 108 unique triggers, overlap 0.066; internal
links resolve; no secret patterns in the pack; scripts have no command
injection or path traversal (hardcoded package names, no shell).
