#!/usr/bin/env python3
"""Coding Muse AI tool doctor: are the core coding tools installed?

Standard library only. Checks git, node, npm, python3, pip, ripgrep (rg),
jq, curl, make; prints version or MISSING with the install command for
your OS. Exit code: 0 = all required tools present, 1 = something
required is missing, 2 = usage error.

Usage:
    python3 scripts/check-tools.py          # human report
    python3 scripts/check-tools.py --json   # machine-readable
    python3 scripts/check-tools.py --strict # optional tools also required
"""
import json
import platform
import shutil
import subprocess
import sys

# name, command candidates, version args, required, why
TOOLS = [
    ("git", ["git"], ["--version"], True, "version control, PRs, history"),
    ("node", ["node"], ["--version"], True, "JavaScript/TypeScript runtime"),
    ("npm", ["npm"], ["--version"], True, "Node package manager"),
    ("python3", ["python3", "python"], ["--version"], True, "Python runtime, scripts, tests"),
    ("pip", ["pip3", "pip"], ["--version"], True, "Python package manager"),
    ("ripgrep", ["rg"], ["--version"], True, "fast code search"),
    ("jq", ["jq"], ["--version"], True, "JSON on the command line"),
    ("curl", ["curl"], ["--version"], True, "HTTP checks and downloads"),
    ("make", ["make"], ["--version"], False, "build automation (native builds)"),
]

HINTS = {
    "Darwin": {
        "git": "brew install git", "node": "brew install node",
        "npm": "brew install node", "python3": "brew install python@3.12",
        "pip": "brew install python@3.12", "ripgrep": "brew install ripgrep",
        "jq": "brew install jq", "curl": "brew install curl",
        "make": "xcode-select --install  (or: brew install make)",
    },
    "Linux": {
        "git": "sudo apt-get install -y git",
        "node": "sudo apt-get install -y nodejs npm",
        "npm": "sudo apt-get install -y npm",
        "python3": "sudo apt-get install -y python3",
        "pip": "sudo apt-get install -y python3-pip",
        "ripgrep": "sudo apt-get install -y ripgrep",
        "jq": "sudo apt-get install -y jq",
        "curl": "sudo apt-get install -y curl",
        "make": "sudo apt-get install -y build-essential",
    },
    "Windows": {
        "git": "winget install --id Git.Git -e",
        "node": "winget install --id OpenJS.NodeJS.LTS -e",
        "npm": "winget install --id OpenJS.NodeJS.LTS -e",
        "python3": "winget install --id Python.Python.3.12 -e",
        "pip": "winget install --id Python.Python.3.12 -e",
        "ripgrep": "winget install --id BurntSushi.ripgrep.MSVC -e",
        "jq": "winget install --id jqlang.jq -e",
        "curl": "ships with modern Windows; otherwise winget install --id cURL.cURL -e",
        "make": "use WSL (wsl --install) or Visual Studio Build Tools",
    },
}


def version_of(cmd, args):
    try:
        out = subprocess.run([cmd, *args], capture_output=True, text=True, timeout=10)
        if out.returncode != 0:
            return ""
        text = (out.stdout or out.stderr).strip().splitlines()
        return text[0].strip() if text else ""
    except Exception:
        return ""


def check():
    system = platform.system() or "Linux"
    hints = HINTS.get(system, HINTS["Linux"])
    rows = []
    for name, candidates, args, required, why in TOOLS:
        found, version = None, ""
        for cand in candidates:
            path = shutil.which(cand)
            if path:
                found, version = path, version_of(cand, args)
                break
        if not found and name == "pip":
            py = shutil.which("python3") or shutil.which("python")
            if py:
                v = version_of(py, ["-m", "pip", "--version"])
                if v:
                    found, version = f"{py} -m pip", v
        # A present-but-broken or ancient tool is not healthy.
        if found and not version:
            found = None
        if found and name in ("node", "python3"):
            import re as _re
            m = _re.search(r"(\d+)\.(\d+)", version)
            minimum = (18, 0) if name == "node" else (3, 9)
            if not m or (int(m.group(1)), int(m.group(2))) < minimum:
                found, version = None, version + f" (below minimum {minimum[0]}.{minimum[1]})"
        rows.append({
            "tool": name, "installed": bool(found), "version": version,
            "path": found or "", "required": required, "why": why,
            "install": "" if found else hints.get(name, ""),
        })
    return system, rows


def main(argv):
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    unknown = [a for a in argv if a not in ("--json", "--strict")]
    if unknown:
        print(f"Unknown option: {unknown[0]} (try --help)", file=sys.stderr)
        return 2
    strict = "--strict" in argv
    system, rows = check()
    missing_required = [r for r in rows if not r["installed"] and (r["required"] or strict)]

    if "--json" in argv:
        print(json.dumps({"os": system, "tools": rows,
                          "ok": not missing_required}, indent=2))
    else:
        print(f"Coding Muse AI tool doctor — {system} {platform.release()}")
        for r in rows:
            tag = "required" if r["required"] else "optional"
            if r["installed"]:
                print(f"  [ok]      {r['tool']:<9} {r['version']}")
            else:
                print(f"  [missing] {r['tool']:<9} ({tag}) {r['why']}")
                print(f"            install: {r['install']}")
        if missing_required:
            print("\nFix everything at once: bash scripts/bootstrap-tools.sh")
        else:
            print("\nAll required tools present.")
    return 1 if missing_required else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
