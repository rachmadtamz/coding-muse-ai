#!/usr/bin/env bash
# Coding Muse AI — one-command tool bootstrap.
#
# Installs the core coding tools so you do not install them one by one:
#   git, Node.js LTS + npm, Python 3 + pip, ripgrep, jq, curl, make/build tools.
#
# Usage:
#   bash scripts/bootstrap-tools.sh            # check, show plan, ask first
#   bash scripts/bootstrap-tools.sh --yes      # install missing tools, no prompt
#   bash scripts/bootstrap-tools.sh --check    # report only, install nothing
#   bash scripts/bootstrap-tools.sh --dry-run  # print the commands, run nothing
#
# Safety: this script is plain text — read it before running. It downloads
# nothing by itself; it only calls your OS package manager (Homebrew on
# macOS, apt on Debian/Ubuntu, winget instructions on Windows). On Linux it
# uses sudo for apt and says so before doing it. Already-installed tools are
# skipped (idempotent). One tool failing does not stop the rest.
set -u

MODE="ask"; MODE_SET=""
set_mode() {
  if [ -n "$MODE_SET" ] && [ "$MODE" != "$1" ]; then
    echo "Conflicting modes: --$MODE and --$1 (pick one)" >&2; exit 2
  fi
  MODE="$1"; MODE_SET=1
}
for arg in "$@"; do
  case "$arg" in
    --yes|-y) set_mode "yes" ;;
    --check) set_mode "check" ;;
    --dry-run) set_mode "dry-run" ;;
    --help|-h)
      sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    *) echo "Unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done

OS="$(uname -s 2>/dev/null || echo unknown)"
case "$OS" in
  Darwin) PLATFORM="macos" ;;
  Linux)
    if grep -qi microsoft /proc/version 2>/dev/null; then PLATFORM="wsl"
    elif command -v apt-get >/dev/null 2>&1; then PLATFORM="debian"
    else PLATFORM="linux-other"; fi ;;
  MINGW*|MSYS*|CYGWIN*) PLATFORM="windows" ;;
  *) PLATFORM="unknown" ;;
esac

# command -> version flag
TOOLS="git node npm python3 pip3 rg jq curl make"
version_of() {
  case "$1" in
    node) node --version 2>/dev/null ;;
    npm) npm --version 2>/dev/null ;;
    rg) rg --version 2>/dev/null | head -n1 ;;
    make) make --version 2>/dev/null | head -n1 ;;
    *) "$1" --version 2>/dev/null | head -n1 ;;
  esac
}

echo "Coding Muse AI tool bootstrap — platform: $PLATFORM, mode: $MODE"
echo
MISSING=""
for tool in $TOOLS; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '  [ok]      %-8s %s\n' "$tool" "$(version_of "$tool")"
  elif [ "$tool" = "pip3" ] && python3 -m pip --version >/dev/null 2>&1; then
    printf '  [ok]      %-8s %s\n' "pip3" "$(python3 -m pip --version 2>/dev/null)"
  else
    printf '  [missing] %-8s\n' "$tool"
    MISSING="$MISSING $tool"
  fi
done
echo

if [ -z "$MISSING" ]; then
  echo "All core tools are already installed. Nothing to do."
  exit 0
fi
echo "Missing:$MISSING"

if [ "$MODE" = "check" ]; then
  echo "Check only — nothing installed. Run without --check to install."
  exit 1
fi

# Map missing commands to packages per platform. npm ships with nodejs;
# pip3 ships with python3-pip (apt) / python@3.12 (brew).
packages_for() {
  pkgs=""
  for tool in $MISSING; do
    case "$PLATFORM:$tool" in
      macos:git) pkgs="$pkgs git" ;;
      macos:node|macos:npm) pkgs="$pkgs node" ;;
      macos:python3|macos:pip3) pkgs="$pkgs python@3.12" ;;
      macos:rg) pkgs="$pkgs ripgrep" ;;
      macos:jq) pkgs="$pkgs jq" ;;
      macos:curl) pkgs="$pkgs curl" ;;
      macos:make) pkgs="$pkgs make" ;;  # GNU make; or Xcode CLT below
      debian:git|wsl:git) pkgs="$pkgs git" ;;
      debian:node|debian:npm|wsl:node|wsl:npm) pkgs="$pkgs nodejs npm" ;;
      debian:python3|wsl:python3) pkgs="$pkgs python3" ;;
      debian:pip3|wsl:pip3) pkgs="$pkgs python3-pip" ;;
      debian:rg|wsl:rg) pkgs="$pkgs ripgrep" ;;
      debian:jq|wsl:jq) pkgs="$pkgs jq" ;;
      debian:curl|wsl:curl) pkgs="$pkgs curl" ;;
      debian:make|wsl:make) pkgs="$pkgs build-essential" ;;
    esac
  done
  # de-duplicate, keep order
  echo "$pkgs" | tr ' ' '\n' | awk 'NF && !seen[$0]++' | tr '\n' ' '
}

case "$PLATFORM" in
  macos)
    if ! command -v brew >/dev/null 2>&1; then
      echo
      echo "Homebrew is not installed. Install it from the official site"
      echo "https://brew.sh after reading what it does (never pipe a"
      echo "download straight into a shell unread), then re-run this script."
      echo "For make/clang, Xcode Command Line Tools also work:"
      echo "  xcode-select --install"
      exit 1
    fi
    PKGS="$(packages_for)"
    echo
    echo "Plan (Homebrew, no sudo):"
    for p in $PKGS; do echo "  brew install $p"; done
    ;;
  debian|wsl)
    PKGS="$(packages_for)"
    echo
    echo "Plan (apt — sudo will ask for your password; it is only used for apt):"
    echo "  sudo apt-get update"
    for p in $PKGS; do echo "  sudo apt-get install -y $p"; done
    echo "Note: apt's Node.js can be older than LTS on some releases;"
    echo "if 'node --version' is below 18 after install, see docs/tools.md."
    ;;
  windows)
    echo
    echo "Windows detected. Run these in PowerShell (winget, one paste):"
    echo "  winget install --id Git.Git -e"
    echo "  winget install --id OpenJS.NodeJS.LTS -e"
    echo "  winget install --id Python.Python.3.12 -e"
    echo "  winget install --id BurntSushi.ripgrep.MSVC -e"
    echo "  winget install --id jqlang.jq -e"
    echo "curl ships with modern Windows. For make/build tools, use WSL"
    echo "(wsl --install) and re-run this script inside Ubuntu, or install"
    echo "Visual Studio Build Tools if you compile native code."
    if [ "$MODE" = "dry-run" ]; then echo "Dry run — nothing was executed."; exit 0; fi
    exit 1
    ;;
  *)
    echo
    echo "Unsupported platform for automatic install ($OS)."
    echo "Install manually: git, Node.js LTS, Python 3, ripgrep, jq, curl, make."
    echo "See docs/tools.md for per-OS commands."
    exit 1
    ;;
esac

if [ "$MODE" = "dry-run" ]; then
  echo
  echo "Dry run — nothing was executed."
  exit 0
fi

if [ "$MODE" = "ask" ]; then
  printf '\nInstall the missing tools now? [y/N] '
  read -r answer </dev/tty 2>/dev/null || read -r answer
  case "$answer" in
    y|Y|yes|YES) ;;
    *) echo "Cancelled. Nothing installed."; exit 0 ;;
  esac
fi

FAILED=""
if [ "$PLATFORM" = "debian" ] || [ "$PLATFORM" = "wsl" ]; then
  echo "Running: sudo apt-get update"
  if ! sudo DEBIAN_FRONTEND=noninteractive apt-get update; then
    echo "apt-get update failed; stopping instead of installing from a stale index." >&2
    exit 1
  fi
fi
for p in $PKGS; do
  echo "Installing $p ..."
  if [ "$PLATFORM" = "macos" ]; then
    brew install "$p" || FAILED="$FAILED $p"
  else
    sudo DEBIAN_FRONTEND=noninteractive apt-get install -y "$p" || FAILED="$FAILED $p"
  fi
done

echo
echo "Result:"
STILL=""
for tool in $TOOLS; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '  [ok]      %-8s %s\n' "$tool" "$(version_of "$tool")"
  elif [ "$tool" = "pip3" ] && python3 -m pip --version >/dev/null 2>&1; then
    printf '  [ok]      %-8s %s\n' "pip3" "$(python3 -m pip --version 2>/dev/null)"
  else
    printf '  [missing] %-8s\n' "$tool"
    STILL="$STILL $tool"
  fi
done
if [ -n "$FAILED" ]; then echo "Packages that failed:$FAILED"; fi
if [ -n "$STILL" ]; then
  echo "Still missing:$STILL — see docs/tools.md for manual options."
  exit 1
fi
echo "All core tools installed."
