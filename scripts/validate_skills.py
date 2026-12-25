#!/usr/bin/env python3
"""Check the portable skill catalog without third-party dependencies."""
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
errors = []
names = set()
for folder in sorted(SKILLS.iterdir()):
    if not folder.is_dir():
        continue
    path = folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"{folder.name}: missing SKILL.md")
        continue
    data = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", data, re.S)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        continue
    fields = {}
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        item = re.fullmatch(r"([a-z_]+):\s+(.+)", line)
        if not item:
            errors.append(f"{folder.name}: unsupported frontmatter line")
            continue
        fields[item[1]] = item[2].strip()
    if set(fields) != {"name", "description"}:
        errors.append(f"{folder.name}: expected only name and description")
    name = fields.get("name", "")
    if name != folder.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{folder.name}: invalid or mismatched skill name")
    if name in names:
        errors.append(f"{folder.name}: duplicate skill name")
    names.add(name)
    if not fields.get("description"):
        errors.append(f"{folder.name}: empty description")
    if len(data.splitlines()) > 500:
        errors.append(f"{folder.name}: main Skill exceeds 500 lines")
    for markdown in sorted(folder.rglob("*.md")):
        text = markdown.read_text(encoding="utf-8")
        if re.search(r"\[TODO\]|\bTODO:", text):
            errors.append(f"{markdown.relative_to(ROOT)}: unfinished placeholder")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            target = link.split("#", 1)[0]
            if not target or re.match(r"^[a-z]+:", target):
                continue
            resolved = (markdown.parent / target).resolve()
            if not resolved.is_relative_to(folder.resolve()) or not resolved.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: invalid local link {target}")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
catalog_names = set(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", readme))
if catalog_names != names:
    errors.append(f"README catalog mismatch: missing {sorted(names-catalog_names)}, extra {sorted(catalog_names-names)}")
if not names:
    errors.append("No skills found")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Validated {len(names)} skills, reference links, and README catalog.")
