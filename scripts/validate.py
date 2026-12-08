"""Validate the repository's skill entrypoints and relative Markdown links."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def validate(skill: Path) -> list[str]:
    errors: list[str] = []
    entry = skill / "SKILL.md"
    if not entry.is_file():
        return [f"{skill.name}: missing SKILL.md"]

    content = entry.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, re.S)
    if not match:
        return [f"{skill.name}: missing YAML frontmatter"]
    metadata = match.group(1)
    name = re.search(r"(?m)^name:\s*[\"']?([^\"'\n]+)", metadata)
    description = re.search(r"(?m)^description:\s*(.+)", metadata)
    if not name or name.group(1).strip() != skill.name:
        errors.append(f"{skill.name}: frontmatter name must match directory")
    if not description or not description.group(1).strip().strip("\"'"):
        errors.append(f"{skill.name}: missing description")

    for source in skill.rglob("*.md"):
        text = source.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            target = target.split("#", 1)[0].strip()
            if not target or re.match(r"[a-z][a-z0-9+.-]*://", target, re.I):
                continue
            resolved = (source.parent / target).resolve()
            if not resolved.is_relative_to(skill.resolve()) or not resolved.exists():
                errors.append(f"{source.relative_to(ROOT)}: broken local link {target}")
    return errors


def main() -> int:
    entries = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    errors = [error for skill in entries for error in validate(skill)]
    if not entries:
        errors.append("skills/: no skills found")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(entries)} skills and their local references.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
