---
name: refactor
description: Improve structure/readability without intentional behavior change—use when tech debt is localized.
---

# Skill: Refactor

## Purpose
Reduce complexity safely via incremental steps backed by verification signals.

## When to Use
- Duplication hot spots, unclear boundaries, readability debt **with tests**.

## When NOT to Use
- No safety net and behavior is high-risk—add tests first or narrow scope.

## Required Inputs
- Target code area(s)
- Intended non-functional goals (clarity, module boundaries).

## Procedure
1. Capture baseline behavior signals (tests, golden outputs—when available).
2. Plan mechanical steps (rename/move/extract) minimizing blast radius.
3. Apply refactor in small commits/steps when requested.
4. Run `{{TEST_COMMAND}}` + `{{LINT_COMMAND}}` when documented.
5. Confirm behavior-neutral intent in summary.

## Tools & References
- Tool: `{{TEST_COMMAND}}`
- Tool: `{{LINT_COMMAND}}`

## Verification Checklist
- [ ] Behavior-neutral justification articulated.
- [ ] Automated checks run when possible.
- [ ] Self-review completed.

## Output Format
### Refactor summary
### Risk notes
### Verification results

## Failure Handling
If tests fail mid-refactor, revert partial steps or isolate changeSet.

## Safety Notes
Avoid mixing behavior fixes with large refactors—sequence separately.
