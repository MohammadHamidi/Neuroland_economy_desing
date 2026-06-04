---
name: bug-fix-debugging
description: Reproduce, localize, fix, and regression-test defects—use for bug reports and flaky behavior.
---

# Skill: Bug Fix & Debugging

## Purpose
Turn symptoms into verified fixes while minimizing collateral changes.

## When to Use
- Bug reports, regressions, flaky tests, incorrect outputs.

## When NOT to Use
- Feature requests framed as bugs—confirm scope first.

## Required Inputs
- Expected vs actual behavior.
- Reproduction steps or permission to derive them.

## Procedure
1. Capture baseline logs/stack traces/tests **without guessing versions**.
2. Isolate failing layer (config vs logic vs IO vs concurrency).
3. Trace root cause with cited evidence (paths/lines).
4. Implement minimal fix + regression tests when feasible.
5. Run `{{TEST_COMMAND}}` and targeted subsets when large suites exist.
6. Document defect cause under `.ai/knowledge/gotchas.md` if recurring.

## Tools & References
- Tool: `{{TEST_COMMAND}}`
- Reference: `.claude/commands/debug.md`

## Verification Checklist
- [ ] Failure reproduced before fix described as complete.
- [ ] Regression coverage considered.
- [ ] Self-review completed.

## Output Format
### Root cause (evidence-linked)
### Fix summary
### Verification results

## Failure Handling
If unreproducible, propose instrumentation/logging plan rather than speculative edits.

## Safety Notes
Avoid data mutations in shared environments without approval.
