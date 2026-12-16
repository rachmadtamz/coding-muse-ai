# Tools — install everything in one command

Coding Muse AI is skills plus workflow; the actual coding runs on the
standard tools of your machine. This page installs them all at once so
you never install them one by one.

## One command

```bash
git clone https://github.com/rachmadtamz/coding-muse-ai
cd coding-muse-ai
bash scripts/bootstrap-tools.sh          # check, show plan, ask first
bash scripts/bootstrap-tools.sh --yes    # install missing, no prompt
bash scripts/bootstrap-tools.sh --check  # report only
bash scripts/bootstrap-tools.sh --dry-run
python3 scripts/check-tools.py           # doctor: versions or MISSING
```

No clone handy? Ask Muse: "instal tools coding yang dibutuhkan"
(install the needed coding tools) and it runs the same bootstrap.

## What gets installed

| Tool | Tier | Why, per phase |
|---|---|---|
| git | required | build/ship: branches, diffs, PRs, history, bisect in debug |
| Node.js LTS + npm | required | build/test JS/TS projects, many CLIs |
| Python 3 + pip | required | scripts, tests, data work, this pack's validator/doctor |
| ripgrep (`rg`) | required | align/debug/review: fast code search |
| jq | required | review/ship: JSON APIs, configs, logs |
| curl | required | debug/ship: HTTP checks, health endpoints |
| make / build-essential / Xcode CLT | recommended | native builds, Makefiles, compiling dependencies |

Optional, install only when a project needs them: Docker, a database
client, language toolchains (Rust, Go, Java, …), GitHub CLI (`gh`).
The pack does not force them on you.

## Per operating system

- **macOS** — Homebrew (`brew install …`), no sudo. If Homebrew is
  missing the script prints the official install one-liner and stops.
  `make`/clang can also come from Xcode Command Line Tools:
  `xcode-select --install`.
- **Linux Debian/Ubuntu, incl. WSL** — `apt-get`. The script explains
  before using `sudo`; sudo is used only for apt. Note: apt's Node.js
  can be older than LTS on some releases — if `node --version` is below
  18 afterwards, install Node LTS from <https://nodejs.org> or via
  your version manager (nvm/fnm), then re-run the doctor.
- **Windows** — the script prints the `winget install` commands to
  paste into PowerShell (Git, Node LTS, Python 3.12, ripgrep, jq).
  curl ships with modern Windows. For make/build tools, WSL
  (`wsl --install`, then run this script inside Ubuntu) is the smooth
  path; Visual Studio Build Tools only if you compile native code.

## Inside Muse

Inside [Muse](https://muse.ai) many tools are already built in,
so you usually need none of this there. The bootstrap is for your own
machine and for CI, where the same workflow runs outside Muse.

## Safety

- Both scripts are plain text in this repo — read them before running.
- No hidden downloads: the bootstrap only calls your OS package
  manager (Homebrew/apt) or prints winget commands. It fetches nothing
  itself and sends nothing anywhere.
- Idempotent: installed tools are skipped, versions are shown, one
  failure does not stop the rest, and the final summary says exactly
  what is still missing.
- Default mode asks before installing; `--check` and `--dry-run`
  install nothing.

## Verify

```bash
python3 scripts/check-tools.py     # exit 0 = all required tools present
python3 scripts/check-tools.py --json
```
