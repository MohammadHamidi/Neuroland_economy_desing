---
name: code-review
description: Review changes for correctness, maintainability, security, and tests—use before merge or risky deploys.
---

# Skill: Code Review

## Purpose
Provide structured review outcomes tied to repo realities—not generic platitudes.

## When to Use
- PR/MR reviews, pair sanity checks, post-implementation audits.

## When NOT to Use
- Zero diff context available and cannot access changes.

## Required Inputs
- Change scope (`git diff`, file list, or patch).

## Procedure
1. Understand intent vs implementation drift.
2. Check correctness & edge cases for touched paths.
3. Check tests for gaps vs behavior delta.
4. Check docs/knowledge drift when APIs/config change.
5. Check conventions alignment when `.ai/knowledge/conventions.md` populated.
6. Security scan for secrets committed, injection risks, unsafe subprocess usage.

## Tools & References
- Tool: `{{LINT_COMMAND}}` when helpful for style/type issues.
- Reference: `.ai/templates/quality-checklist.md`

## Verification Checklist
- [ ] Findings ordered by severity.
- [ ] Approval stance justified.
- [ ] Self-review meta-pass performed.

## Output Format
### Checklist covered
### Findings (blocker / major / minor / nit)
### Approval recommendation

## Failure Handling
If context insufficient, request narrower diff or reproduction artifacts.

## Safety Notes
Never request merging secrets or disabling security checks casually.
