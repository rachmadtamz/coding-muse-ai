#!/usr/bin/env python3
"""Validate the Coding Muse AI pack: frontmatter, links, placeholders, size."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors, words = [], 0
skills = sorted((root / "skills").glob("*/SKILL.md"))
for p in skills:
    t = p.read_text(encoding="utf-8"); words += len(t.split())
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not m: errors.append(f"{p}: missing frontmatter"); continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    desc = re.search(r"^description:\s*(.+)", fm, re.M)
    if not name or name.group(1) != p.parent.name:
        errors.append(f"{p}: name != folder")
    if not desc or len(desc.group(1)) < 40:
        errors.append(f"{p}: description too short")
    # Frontmatter must be valid YAML: an unquoted ': ' inside a plain
    # scalar breaks strict parsers. Use PyYAML when available, else a
    # targeted heuristic for the common breakage.
    try:
        import yaml
        yaml.safe_load(fm)
    except ImportError:
        for line in fm.splitlines():
            m2 = re.match(r"^(name|description):\s*(.*)$", line)
            if m2 and not m2.group(2).startswith(('"', "'")):
                if ": " in m2.group(2) or " #" in m2.group(2) or m2.group(2).endswith(":"):
                    errors.append(f"{p}: frontmatter plain scalar contains unquoted ': '/' #' (invalid YAML)")
    except Exception as e:
        errors.append(f"{p}: frontmatter is not valid YAML ({e.__class__.__name__})")
for p in root.rglob("*.md"):
    if ".git" in p.parts: continue
    t = p.read_text(encoding="utf-8")
    for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", t):
        if not (p.parent / target.split("#")[0]).exists():
            errors.append(f"{p.relative_to(root)}: broken link {target}")
    if re.search(r"\b(TODO|FIXME|XXX)\b|<owner>|<username>", t):
        errors.append(f"{p.relative_to(root)}: placeholder left")
for rel in ["scripts/bootstrap-tools.sh", "scripts/check-tools.py",
            "scripts/eval-pack.py", "tests/test_scripts.py", "tests/run.sh",
            "docs/tools.md", "docs/README.md", "CODE_OF_CONDUCT.md",
            "BENCHMARK-PROTOCOL.md", "CLAUDE-AUDIT-REVIEW.md"]:
    if not (root / rel).exists():
        errors.append(f"missing {rel}")
print(f"skills: {len(skills)}")
print(f"skill words: {words}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("OK: frontmatter, links, placeholders clean")
