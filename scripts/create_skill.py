#!/usr/bin/env python3
"""Create a reviewable project-local skill package from templates."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates" / "skill"


def slugify_name(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip().lower())
    slug = re.sub(r"-{2,}", "-", slug).strip("-_")
    if not slug:
        raise ValueError("Skill name must contain at least one letter or number.")
    return slug


def titleize_name(value: str) -> str:
    return " ".join(part.capitalize() for part in re.split(r"[-_]+", value) if part)


def render_template(path: Path, variables: dict[str, str]) -> str:
    text = path.read_text(encoding="utf-8")
    for key, value in variables.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def write_file(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        raise FileExistsError(f"{path} already exists. Use --force to overwrite it.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def create_skill(name: str, description: str, output_dir: Path, force: bool) -> Path:
    skill_name = slugify_name(name)
    skill_dir = output_dir / skill_name

    if skill_dir.exists() and not force:
        raise FileExistsError(f"{skill_dir} already exists. Use --force to overwrite it.")

    if force and skill_dir.exists():
        shutil.rmtree(skill_dir)

    variables = {
        "name": skill_name,
        "title": titleize_name(skill_name),
        "description": description.strip(),
    }

    write_file(skill_dir / "SKILL.md", render_template(TEMPLATE_DIR / "SKILL.md.template", variables), force)
    write_file(skill_dir / "README.md", render_template(TEMPLATE_DIR / "README.md.template", variables), force)
    write_file(skill_dir / "evals" / "evals.json", render_template(TEMPLATE_DIR / "evals.json.template", variables), force)

    return skill_dir


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a project-local skill package.")
    parser.add_argument("--name", required=True, help="Skill name. It will be normalized to a slug.")
    parser.add_argument(
        "--description",
        required=True,
        help="Trigger-focused skill description for SKILL.md frontmatter.",
    )
    parser.add_argument(
        "--output-dir",
        default="skills",
        type=Path,
        help="Directory where the skill package should be created. Defaults to ./skills.",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite an existing skill directory.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        skill_dir = create_skill(args.name, args.description, args.output_dir, args.force)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"created {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

