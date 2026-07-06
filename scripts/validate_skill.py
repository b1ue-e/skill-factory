#!/usr/bin/env python3
"""Validate the basic structure of a skill package."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "When To Use",
    "Workflow",
    "Verification",
    "Safety Boundaries",
]

PLACEHOLDERS = [
    "TODO",
    "TBD",
    "[fill in]",
    "{{",
    "}}",
]

TRIGGER_WORDS = [
    "use this skill",
    "whenever",
    "when ",
    "trigger",
    "asks",
    "request",
    "workflow",
    "verification",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter delimited by ---")

    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter must end with ---")

    raw = text[4:end]
    body = text[end + 5 :]
    metadata: dict[str, str] = {}

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            raise ValueError(f"Invalid frontmatter line: {line}")
        key, value = stripped.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")

    return metadata, body


def has_section(body: str, section: str) -> bool:
    pattern = rf"^##\s+{re.escape(section)}\s*$"
    return re.search(pattern, body, flags=re.MULTILINE) is not None


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    skill_file = path / "SKILL.md" if path.is_dir() else path

    if not skill_file.exists():
        return [f"{skill_file} does not exist"]

    text = skill_file.read_text(encoding="utf-8")

    try:
        metadata, body = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    for field in ("name", "description"):
        if not metadata.get(field):
            errors.append(f"frontmatter is missing required field: {field}")

    description = metadata.get("description", "").lower()
    if description and not any(word in description for word in TRIGGER_WORDS):
        errors.append("description should include trigger context, not only a functional summary")

    for section in REQUIRED_SECTIONS:
        if not has_section(body, section):
            errors.append(f"missing required section: ## {section}")

    for placeholder in PLACEHOLDERS:
        if placeholder in text:
            errors.append(f"unresolved placeholder found: {placeholder}")

    return errors


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a skill package or SKILL.md file.")
    parser.add_argument("path", type=Path, help="Path to a skill directory or SKILL.md file.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    errors = validate_skill(args.path)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    print(f"valid skill: {args.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

