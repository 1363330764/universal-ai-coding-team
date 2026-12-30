#!/usr/bin/env python3
from pathlib import Path
import re, sys

root = Path(__file__).resolve().parents[1]
skills = sorted((root / "skills").glob("*/SKILL.md"))
errors = []
if not skills:
    errors.append("No skills found")
for p in skills:
    text = p.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{p}: missing YAML frontmatter")
        continue
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{p}: malformed frontmatter")
        continue
    fm = parts[1]
    if not re.search(r"(?m)^name:\s*\S+", fm):
        errors.append(f"{p}: missing name")
    if not re.search(r"(?m)^description:\s*\S+", fm):
        errors.append(f"{p}: missing description")
    if len(re.findall(r"(?m)^name:", fm)) != 1:
        errors.append(f"{p}: name must occur once")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Validated {len(skills)} skills.")
