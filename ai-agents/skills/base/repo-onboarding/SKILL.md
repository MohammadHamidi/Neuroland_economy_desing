---
name: repo-onboarding
description: Understand the codebase before coding—use at session start or before unfamiliar changes.
---

# Skill: Repo Onboarding

## Purpose
Give agents a repeatable path from zero context to grounded understanding without inventing architecture.

## When to Use
- Starting work in an unfamiliar repository or subsystem.
- Before proposing large plans or refactors.

## When NOT to Use
- Single-file typo fixes where scope is trivially obvious.

## Required Inputs
- Access to repo tree and configs (`CLAUDE.md`, `REPOSITORY_AUDIT.md`).
- Optional user hints about fragile areas.

## Procedure
1. Read `CLAUDE.md`, `.ai/knowledge/project-brief.md`, `.ai/knowledge/commands.md`.
2. Read `REPOSITORY_AUDIT.md` and flag unresolved `TODO` sections as discovery tasks.
3. Skim `.ai/knowledge/architecture.md`, `decisions.md`, `gotchas.md` if populated.
4. Inspect representative directories (entrypoints, packages, CI configs).
5. Follow `AUTO_DISCOVERY_LOADER.md` if central sync is configured.
6. Produce a grounded summary + explicit unknowns (`TODO verify`).

## Tools & References
- Tool: search/browse repo files (IDE tools).
- Reference: `.ai/knowledge/conventions.md`.
- Reference: `.ai/templates/task-plan.md` for next steps template.

## Verification Checklist
- [ ] Commands documented or flagged missing.
- [ ] Unknowns listed honestly (no fabricated modules).
- [ ] Self-review completed against `AGENTS.md`.

## Output Format
### Repo snapshot
### Likely entrypoints
### Key conventions observed
### Unknowns / TODO verify

## Failure Handling
If docs contradict code, prefer **code + CI** as source of truth and record discrepancy.

## Safety Notes
Do not run destructive discovery commands; read-only inspection first.
