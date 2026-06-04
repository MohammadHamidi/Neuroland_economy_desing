---
name: tool-generator
description: Create small scripts/helpers with tests/docs—use when automation repeats across tasks or repos.
---

# Skill: Tool Generator

## Purpose
Produce focused scripts under `scripts/` or central `tools/` with clear interfaces and verification hooks.

## When to Use
- Manual multi-command workflows should become one guarded entrypoint.
- Validation tooling absent but recurring (lint wrappers, codegen checks).

## When NOT to Use
- Existing tooling already covers scenario—extend documented commands instead.

## Required Inputs
- Problem statement & sample invocation.
- Language preference if multiple are valid in repo.

## Procedure
1. Check for existing scripts to extend (search `scripts/`, `Makefile`, CI).
2. Choose shebang/interpreter aligned with project stack (`TODO verify` if unknown).
3. Implement script with `--help`, safe defaults, dry-run mode when destructive.
4. Add usage doc in `REPOSITORY_AUDIT.md` / `.ai/knowledge/commands.md` if widely used.
5. Add minimal self-test or example runbook (even if manual).
6. Optional: `/sync-to-central` into `tools/project-contributed/{{name}}/` with metadata.

## Tools & References
- Tool: `{{TEST_COMMAND}}` (repo test suite if script covered)
- Tool: `{{LINT_COMMAND}}` when scripts are linted

## Verification Checklist
- [ ] Help/usage documented.
- [ ] No secrets or default creds.
- [ ] Script runs on target OS(s) noted in header comments.

## Output Format
### Script path + purpose
### Usage examples
### Verification performed

## Failure Handling
If OS-specific, document Windows vs POSIX behavior or provide PowerShell counterpart idea.

## Safety Notes
Explicit approval before writing outside repo or privileged locations.
