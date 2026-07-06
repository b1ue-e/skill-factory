# Skill Factory

`skill-factory` helps agents turn repeated workflows, verification routines, and lessons learned into reviewable skills.

The repository includes one core skill, `derive-skill`, plus templates and helper scripts for creating project-local skills. It is designed to be useful in Codex and portable to Claude Code-style skill workflows.

## Why This Exists

Agent loops improve when the agent can verify more of its own work. Anthropic's "Getting started with loops" describes the idea of encoding manual verification steps as `SKILL.md` so an agent can run end-to-end checks instead of relying only on a successful edit.

`skill-factory` applies that idea to the agent's own work process: when a verification routine, project convention, or repeated fix is likely to recur, capture it as a skill.

Source inspiration: https://claude.com/blog/getting-started-with-loops

## Repository Contents

```text
skill-factory/
├── derive-skill/
│   └── SKILL.md
├── templates/
│   └── skill/
│       ├── SKILL.md.template
│       ├── README.md.template
│       └── evals.json.template
└── scripts/
    ├── create_skill.py
    └── validate_skill.py
```

## Use In Codex

Copy or install `derive-skill/` into the Codex skills location used by your environment, or keep this repository available in the project and ask the agent to use the skill path directly.

Use it when you want to say:

- "Turn this workflow into a skill."
- "Make this verification routine reusable."
- "Next time, always check this before calling the task done."

The skill also lets an agent propose a derived skill when it notices a repeated workflow, but it must wait for user approval before writing files.

## Use In Claude Code-Style Environments

`derive-skill/SKILL.md` is intentionally plain Markdown with standard skill frontmatter:

```yaml
---
name: derive-skill
description: ...
---
```

Place the `derive-skill/` directory wherever your Claude Code-style environment loads user skills. Keep the scripts and templates in the repository so the skill can create project-local skill packages.

## Create A Derived Skill

From the repository root:

```bash
python scripts/create_skill.py \
  --name verify-ui-change \
  --description "Use this skill whenever the user asks for a UI change or when frontend behavior must be verified end to end before completion."
```

This creates:

```text
skills/verify-ui-change/
├── SKILL.md
├── README.md
└── evals/
    └── evals.json
```

Edit the generated `SKILL.md` so it captures the real workflow and verification criteria.

## Validate A Skill

Validate the core skill:

```bash
python scripts/validate_skill.py derive-skill
```

Validate a generated skill:

```bash
python scripts/validate_skill.py skills/verify-ui-change
```

The validator checks for:

- `SKILL.md`
- YAML frontmatter with `name` and `description`
- trigger-oriented description language
- required sections: `When To Use`, `Workflow`, `Verification`, and `Safety Boundaries`
- unresolved placeholders

## Example Workflow

1. The agent completes a UI change.
2. During review, the user repeatedly asks for browser verification, console checks, screenshots, and responsive layout checks.
3. The agent proposes a `verify-ui-change` skill that captures those steps.
4. The user approves.
5. The agent generates `skills/verify-ui-change/`, fills in the concrete checks, and validates the skill.
6. Future UI work can use that skill to verify changes before handoff.

## Safety Model

Derived skills are written project-locally by default. This repository does not install skills globally, change agent configuration, deploy, publish, or commit generated skills unless the user explicitly asks for those actions.

Do not derive skills that steal secrets, bypass permissions, hide behavior, add persistence, or encode private one-off details into public reusable instructions.

