# META-SKILL: BUILD THE THING THAT BUILDS THE THING

## Purpose
A skill for the agent to build new skills consistently.

## Instructions
1. When a task becomes repetitive or domain-specific, propose creating a new skill.
2. Create a new directory under `.claude/skills/<skill-name>/`.
3. Initialize `skill.md` with:
    - Purpose
    - Trigger Condition
    - Detailed Execution Steps
4. Add any supporting files to `resources/`.
5. Update `CLAUDE.md` to reference the new skill if necessary.
