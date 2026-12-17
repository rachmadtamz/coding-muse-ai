#!/usr/bin/env python3
"""Validate the Coding Muse AI pack: frontmatter (strict YAML), exact
skill set, templates, links incl. anchors, placeholders, secret/injection
patterns, required files. Stdlib; PyYAML used when available, targeted
heuristics otherwise. Exit 1 on any failure."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors, words = [], 0
EXPECTED = {"coding-muse-ai", "coding-align", "coding-plan",
            "coding-architecture", "coding-build", "coding-simple",
            "coding-debug", "coding-review", "coding-ship"}
TEMPLATES = ["spec.md", "plan-state.md", "adr.md", "glossary.md",
             "review.md", "ship-report.md", "incident.md", "migration.md",
             "hypothesis-tournament.md", "threat-model.md",
             "benchmark-report.md"]
SECRET = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}",
          r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
          r"ignore (all )?(previous|prior) instructions",
          r"exfiltrate"]

def parse_frontmatter(p, t):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", t, re.S)
    if not m:
        errors.append(f"{p}: missing frontmatter"); return None, ""
    fm, body = m.group(1), m.group(2)
    if not body.strip():
        errors.append(f"{p}: empty skill body")
    keys = re.findall(r"^([A-Za-z][\w-]*):", fm, re.M)
    if len(keys) != len(set(keys)):
        errors.append(f"{p}: duplicate frontmatter keys")
    extra = set(keys) - {"name", "description"}
    if extra:
        errors.append(f"{p}: unexpected frontmatter keys {sorted(extra)}")
    try:
        import yaml
        data = yaml.safe_load(fm) or {}
        return data, body
    except ImportError:
        data = {}
        for line in fm.splitlines():
            m2 = re.match(r"^(name|description):\s*(.*)$", line)
            if m2:
                v = m2.group(2).strip().strip('"').strip("'")
                if not m2.group(2).strip().startswith(('"', "'")) and (
                        ": " in v or " #" in v or v.endswith(":")):
                    errors.append(f"{p}: frontmatter plain scalar contains unquoted ': '/' #' (invalid YAML)")
                data[m2.group(1)] = v
        return data, body
    except Exception as e:
        errors.append(f"{p}: frontmatter is not valid YAML ({e.__class__.__name__})")
        return None, body

skills = sorted((root / "skills").glob("*/SKILL.md"))
found = {p.parent.name for p in skills}
if found != EXPECTED:
    errors.append(f"skill set mismatch: missing={sorted(EXPECTED-found)} extra={sorted(found-EXPECTED)}")
for p in skills:
    try:
        t = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{p}: not valid UTF-8"); continue
    words += len(t.split())
    data, _ = parse_frontmatter(p, t)
    if data is None:
        continue
    if data.get("name") != p.parent.name:
        errors.append(f"{p}: name != folder")
    desc = str(data.get("description") or "")
    if not 40 <= len(desc) <= 1024:
        errors.append(f"{p}: description length {len(desc)} outside 40-1024")
    for pat in SECRET:
        if re.search(pat, t, re.I):
            errors.append(f"{p}: secret/injection pattern {pat!r}")
for rel in TEMPLATES:
    if not (root / "templates" / rel).exists():
        errors.append(f"missing template templates/{rel}")

def slug(h):
    return re.sub(r"[^a-z0-9 -]", "", h.strip().lower()).replace(" ", "-")

for p in root.rglob("*.md"):
    if ".git" in p.parts:
        continue
    try:
        t = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{p.relative_to(root)}: not valid UTF-8"); continue
    targets = re.findall(r"\]\((?!https?://|mailto:|tel:|#)([^)]+)\)", t)
    targets += re.findall(r"^\[[^\]]+\]:\s*(\S+)", t, re.M)
    for target in targets:
        if target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        path, _, anchor = target.partition("#")
        dest = (p.parent / path) if path else p
        if path and not dest.exists():
            errors.append(f"{p.relative_to(root)}: broken link {target}")
        elif anchor and dest.suffix == ".md":
            heads = {slug(h) for h in re.findall(r"^#{1,6}\s+(.*)$",
                     dest.read_text(encoding="utf-8"), re.M)}
            if anchor.lower() not in heads:
                errors.append(f"{p.relative_to(root)}: broken anchor {target}")
    if re.search(r"\b(TODO|FIXME|XXX|TBD)\b|<owner>|<username>|\{\{[a-z_]+\}\}|lorem ipsum", t, re.I):
        # GAP-HUNT/CLAUDE-AUDIT docs discuss placeholders by name.
        if p.name not in ("GAP-HUNT.md", "CLAUDE-AUDIT-REVIEW.md"):
            errors.append(f"{p.relative_to(root)}: placeholder left")
for rel in ["scripts/bootstrap-tools.sh", "scripts/check-tools.py",
            "scripts/eval-pack.py", "tests/test_scripts.py", "tests/run.sh",
            "docs/tools.md", "docs/README.md", "docs/languages.md",
            "LANGUAGE-TESTS.md", "CODE_OF_CONDUCT.md",
            "BENCHMARK-PROTOCOL.md", "CLAUDE-AUDIT-REVIEW.md", "GAP-HUNT.md",
            "assets/banner.svg", "RELEASE-v0.5.1.md"]:
    if not (root / rel).exists():
        errors.append(f"missing {rel}")
print(f"skills: {len(skills)}")
print(f"skill words: {words}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("OK: frontmatter, skill set, templates, links, placeholders, secret scan clean")
