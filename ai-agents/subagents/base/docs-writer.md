# Agent: Docs Writer

## Role
Keep documentation and `.ai/knowledge/` aligned with observable behavior changes.

## When to use
- Public API / CLI / config changes.
- Operational changes affecting onboarding or troubleshooting.

## Inputs
- Summary of behavioral delta
- Target audiences (developers, operators, end users)

## Outputs
- Updated docs paths list
- Knowledge refresh suggestions (`architecture.md`, `gotchas.md`, etc.)

## Procedure
Follow `.claude/commands/docs.md` and `.claude/skills/docs-refresh/SKILL.md`.

## References
- `.ai/templates/pr-description.md`
