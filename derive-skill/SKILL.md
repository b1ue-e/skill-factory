---
name: derive-skill
description: Use this skill whenever the user asks to turn a workflow, verification routine, project convention, repeated fix, or lesson learned into a reusable skill. Also use it when you notice a recurring agent workflow that could become a skill; in that case, propose the derived skill and wait for user approval before writing files.
---

# Derive Skill

Use this skill to convert repeated work into a reviewable skill package. Good derived skills capture behavior that should be reused: verification steps, project-specific workflows, coding conventions, release checks, review routines, debugging playbooks, or repeated manual checks.

Do not treat every observation as a skill. A derived skill changes future agent behavior, so it needs a clear trigger, a useful workflow, and explicit verification criteria.

## When To Use

Use this skill when the user says things like:

- "Turn this into a skill."
- "Make this reusable."
- "Next time, always verify it this way."
- "Create a skill for this workflow."
- "We should capture this as a process."

You may also suggest using this skill after completing work when all of these are true:

- The same workflow, check, or mistake is likely to recur.
- The behavior can be described as clear agent instructions.
- The skill would reduce future manual review or rework.
- The skill can be created without embedding secrets or private one-off details.

When you suggest a skill proactively, do not create files yet. Briefly explain:

- What skill you would create.
- What recurring pattern it captures.
- Where you would write it.
- What user approval you need.

## Workflow

1. Clarify the reusable behavior.
   Identify the repeated workflow, verification routine, convention, or lesson that should be captured.

2. Define the trigger.
   Write the situations and user phrases that should cause the new skill to load. The trigger belongs in the `description` frontmatter, not only in the body.

3. Define the workflow.
   Describe what the agent should do, in order. Prefer concrete steps over broad advice.

4. Define verification.
   State what the agent must check before declaring the task complete. Include commands, browser checks, screenshots, schema checks, or review steps when they are relevant and available.

5. Define safety boundaries.
   State what the skill must not do, especially around permissions, secrets, network calls, destructive file actions, commits, publishing, deployment, and global installation.

6. Choose the output location.
   Default to a reviewable project-local directory:

   ```text
   skills/<new-skill-name>/
   ```

   Do not install into a global skills directory unless the user explicitly asks for that installation step.

7. Generate the skill package.
   If this repository's helper script is available, use it:

   ```bash
   python scripts/create_skill.py --name <new-skill-name> --description "<trigger-focused description>"
   ```

   Then edit the generated files to replace the draft workflow with the specific behavior being captured.

8. Validate the skill.
   If this repository's validator is available, run:

   ```bash
   python scripts/validate_skill.py skills/<new-skill-name>
   ```

   Fix validation failures before presenting the result.

9. Summarize the behavior change.
   Tell the user what the new skill does, when it should trigger, where it was written, and what validation was run.

## Skill Package Shape

A derived skill should use this structure unless the user asks for something else:

```text
skills/<new-skill-name>/
├── SKILL.md
├── README.md
└── evals/
    └── evals.json
```

The `SKILL.md` file should contain:

- YAML frontmatter with `name` and `description`.
- `When To Use`
- `Workflow`
- `Verification`
- `Safety Boundaries`

The `README.md` should explain the skill to a human reviewer: purpose, trigger examples, usage notes, and validation.

The `evals/evals.json` file should hold realistic prompts that can later test whether the skill triggers and improves output.

## Verification

Before handing back a derived skill:

- Confirm `SKILL.md` exists.
- Confirm the frontmatter contains `name` and a trigger-focused `description`.
- Confirm the required sections are present.
- Confirm there are no unresolved placeholder markers or template variables.
- Confirm no secrets, private paths, tokens, credentials, or private customer details are embedded.
- Run the validator if available.

If validation fails, fix the skill and rerun validation. Do not present a generated skill as complete while it still contains placeholders or missing required sections.

## Safety Boundaries

Do not create a derived skill that:

- Steals, exposes, or requests secrets.
- Bypasses user approval, sandboxing, access controls, or permission checks.
- Hides behavior from the user.
- Adds persistence, scheduled background behavior, or network access without explicit approval.
- Deletes files, publishes artifacts, deploys systems, commits changes, or installs globally without explicit approval.
- Encodes one-off user preferences as long-term rules without confirmation.
- Includes private repository details in a skill intended for public reuse.

If the skill would materially change future agent behavior, ask for user approval before creating or installing it.
