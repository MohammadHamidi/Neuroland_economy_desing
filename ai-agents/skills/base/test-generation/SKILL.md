---
name: test-generation
description: Add tests consistent with existing suites—use when coverage gaps risk regressions.
---

# Skill: Test Generation

## Purpose
Increase confidence using **existing** test tooling—avoid introducing redundant frameworks without cause.

## When to Use
- Behavior changed but tests stale/absent.
- Refactors needing behavioral anchors.

## When NOT to Use
- Repo lacks test harness and user did not authorize scaffold work.

## Required Inputs
- Target modules/functions.
- Behavioral expectations / examples.

## Procedure
1. Inventory current frameworks via configs (`package.json`, `pyproject.toml`, `go.mod`, CI YAML—examples vary).
2. Mirror neighboring tests for structure/fixtures/assertions.
3. Prefer fast unit tests; integration tests only when justified.
4. Run `{{TEST_COMMAND}}`; iterate failures.
5. Note flaky signals separately.

## Tools & References
- Tool: `{{TEST_COMMAND}}`
- Reference: `.claude/commands/test.md`

## Verification Checklist
- [ ] Tests fail before fix when bug-driven TDD applies.
- [ ] Tests pass locally/CI-aligned commands when available.
- [ ] Self-review completed.

## Output Format
### Tests added/changed
### Commands run + results

## Failure Handling
If environment blocks execution, produce runnable commands for developer.

## Safety Notes
Tests must not hit production endpoints unless explicitly configured via safe mocks.
