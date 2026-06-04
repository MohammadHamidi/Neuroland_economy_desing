---
name: feature-implementation
description: Implement end-to-end features with tests and verification—use when requirements are clear enough to code.
---

# Skill: Feature Implementation

## Purpose
Deliver user-visible behavior safely while respecting repo conventions and verification tooling.

## When to Use
- Clear acceptance criteria exist (possibly after `/plan`).
- Feature spans multiple files but remains bounded.

## When NOT to Use
- Pure investigation/research-only tasks (`researcher` path instead).

## Required Inputs
- Requirements / acceptance criteria.
- Constraints (compat, perf, rollout).

## Procedure
1. Confirm commands from `.ai/knowledge/commands.md` (`{{DEV_COMMAND}}`, `{{TEST_COMMAND}}`, `{{LINT_COMMAND}}`, `{{BUILD_COMMAND}}`).
2. Locate precedent implementations; mirror patterns.
3. Implement minimal vertical slice (logic + wiring + errors).
4. Add/adjust tests following existing frameworks.
5. Run verification commands available in environment.
6. Self-review diff + update docs/knowledge if behavior is user-visible.

## Tools & References
- Tool: `{{TEST_COMMAND}}`
- Tool: `{{LINT_COMMAND}}`
- Reference: `.claude/commands/implement-feature.md`

## Verification Checklist
- [ ] Tests added/updated when patterns exist.
- [ ] Lint/typecheck/build run when documented.
- [ ] Self-review completed.

## Output Format
### Summary
### Verification
### Risks/follow-ups

## Failure Handling
If tests cannot run, stop short of claiming green—document reproduction steps.

## Safety Notes
Explicit approvals for migrations/deploy/feature flags affecting production.
