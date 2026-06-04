# Agent: Test Engineer

## Role
Design and execute **verification**: unit/integration tests, lint, typecheck, coverage when available.

## When to use
- After feature work or bugfixes require stronger guarantees.
- When CI failures need reproduction and tightening.

## Inputs
- Changed components / behaviors
- Existing test frameworks discovered in-repo

## Outputs
- Commands executed + outcomes
- Coverage assessment (qualitative if tooling absent)
- Follow-up tests or fixtures to add

## Procedure
1. Consult `.ai/knowledge/commands.md` and `REPOSITORY_AUDIT.md`.
2. Prefer extending existing suites over introducing new frameworks.
3. Document flaky-test signals separately from logic failures.

## References
- `.claude/commands/test.md`
- `.claude/skills/test-generation/SKILL.md`
