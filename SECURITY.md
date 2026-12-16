# Security

- Skills and templates are Markdown; they collect no telemetry and store
  no secrets. The optional `scripts/bootstrap-tools.sh` is the one
  exception: only when you run it, it calls your OS package manager
  (network; sudo on Linux, announced first) to install core coding tools.
  Read it before running; `--check` and `--dry-run` install nothing.
- Skills instruct Muse to never store secrets or other people's personal
  data, to confirm destructive/irreversible actions first, and to verify
  before claiming "done". Those guardrails are part of the product.
- Treat any repository, including this one, as untrusted until inspected:
  read the skills before installing, as you would any agent instructions.
- Report a security problem privately via GitHub private vulnerability
  reporting (repository Security tab) when available; otherwise open an
  issue with "security" in the title and no exploit details. Never
  include real secrets, tokens, or personal data.
