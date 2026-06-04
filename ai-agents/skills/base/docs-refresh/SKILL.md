---
name: docs-refresh
description: Align docs/knowledge with behavior changes—use after API or operational shifts.
---

# Skill: Docs Refresh

## Purpose
Prevent drift between truth-in-code and truth-in-docs for onboarding & operations.

## When to Use
- Public interfaces changed (HTTP APIs, CLI flags, configs, defaults).
- Developer workflows changed (commands, env vars-non-secret names).

## When NOT to Use
- Pure internal refactor with no observable differences.

## Required Inputs
- Summary of deltas (what humans/operators need to know).

## Procedure
1. Enumerate audiences (dev / ops / end-user).
2. Update canonical docs (`README`, docs site—whatever exists).
3. Refresh `.ai/knowledge/` (`architecture.md`, `commands.md`, `gotchas.md`, `decisions.md`) when durable.
4. If reusable cross-project guidance emerges, note `/sync-to-central` candidacy via `CONTRIBUTE_BACK.md`.
5. Run `{{LINT_COMMAND}}` only if docs are linted in this repo.

## Tools & References
- Tool: `{{LINT_COMMAND}}` (when applicable to docs tooling)
- Reference: `.ai/templates/pr-description.md`

## Verification Checklist
- [ ] Docs match current examples.
- [ ] No secrets introduced.
- [ ] Self-review completed.

## Output Format
### Docs/knowledge updated (paths)
### Follow-ups

## Failure Handling
If source of truth unclear, document `TODO verify` rather than guessing.

## Safety Notes
Redact sensitive endpoints; prefer placeholders.
