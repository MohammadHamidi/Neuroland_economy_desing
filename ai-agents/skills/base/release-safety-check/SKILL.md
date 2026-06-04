---
name: release-safety-check
description: Pre-release verification across tests, lint/build, migrations/config sanity—use before deploy or tagging.
---

# Skill: Release Safety Check

## Purpose
Provide a disciplined checklist before shipping changes—especially when CI is incomplete locally.

## When to Use
- Preparing releases/tags/production deploys.
- Large merges touching infra/config/auth/data paths.

## When NOT to Use
- Early prototyping explicitly marked non-production.

## Required Inputs
- Release scope summary + environments impacted.

## Procedure
1. Run `{{TEST_COMMAND}}`, `{{LINT_COMMAND}}`, `{{BUILD_COMMAND}}` when defined.
2. Review migration/backfill steps (`TODO verify` if unknown).
3. Review config/feature-flag defaults for accidental prod exposure.
4. Security pass using `.claude/agents/security-auditor.md` mindset for touched surfaces.
5. Document residual risks explicitly.

## Tools & References
- Tool: `{{TEST_COMMAND}}`
- Tool: `{{LINT_COMMAND}}`
- Tool: `{{BUILD_COMMAND}}`
- Reference: `.claude/commands/test.md`

## Verification Checklist
- [ ] Automated checks executed or consciously skipped with reason.
- [ ] Operational/migration risks listed.
- [ ] Self-review completed.

## Output Format
### Release readiness (go / no-go)
### Evidence (commands/results)
### Rollback/mitigation notes

## Failure Handling
If any gate fails, recommend no-go until resolved or scoped.

## Safety Notes
Explicit approval for prod-impacting toggles/migrations.
