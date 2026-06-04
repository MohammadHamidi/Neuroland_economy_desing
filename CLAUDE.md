# {{PROJECT_NAME}}

<!-- Customize {{PROJECT_NAME}} and {{COMMANDS}} for your project (see `.ai/knowledge/commands.md`). -->

## Project Identity

| Field | Value |
|-------|-------|
| **Name** | `{{PROJECT_NAME}}` |
| **Purpose** | `{{PROJECT_PURPOSE}}` |
| **Stack** | `{{STACK}}` |
| **Central sync** | Path from `.ai/SYNC_CONFIG.json` → `central_sync_path` (`{{CENTRAL_SYNC_PATH}}`) |

This file is the **memory entry point** for Claude Code (and humans). Deep detail lives under [.ai/knowledge/](.ai/knowledge/) and optional central library at `{{CENTRAL_SYNC_PATH}}`.

## Quick Start

1. Read [.ai/knowledge/project-brief.md](.ai/knowledge/project-brief.md).
2. Read [.ai/knowledge/commands.md](.ai/knowledge/commands.md) for `{{DEV_COMMAND}}`, `{{TEST_COMMAND}}`, etc.
3. Run onboarding mentally or explicitly: skill **repo-onboarding** (`.claude/skills/repo-onboarding/SKILL.md`).
4. Optional: follow [AUTO_DISCOVERY_LOADER.md](AUTO_DISCOVERY_LOADER.md) to scan central skills.

## Key Commands

Replace placeholders after auditing the repo ([REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md)):

| Action | Command |
|--------|---------|
| Dev server | `{{DEV_COMMAND}}` |
| Tests | `{{TEST_COMMAND}}` |
| Lint | `{{LINT_COMMAND}}` |
| Build | `{{BUILD_COMMAND}}` |
| Verify (generic) | `./scripts/agent-verify.sh` (Unix-like); adapt on Windows |

## Critical Rules

- Follow universal agent behavior in [AGENTS.md](AGENTS.md).
- Prefer **small diffs**, existing patterns, and files under `.ai/knowledge/` over guesses.
- **No secrets** in markdown, rules, or skills—use env vars and secret managers.
- **Risky actions** (delete, deploy, DB migrations, force-push): explain impact → wait for explicit approval.
- When unsure, **ask** until ~95% confident; document uncertainty in outputs.

## Where to Find Everything

| Area | Location |
|------|----------|
| Cursor rules | [.cursor/rules/](.cursor/rules/) |
| Claude agents | [.claude/agents/](.claude/agents/) |
| Claude commands | [.claude/commands/](.claude/commands/) |
| Skills | [.claude/skills/](.claude/skills/) |
| Project knowledge | [.ai/knowledge/](.ai/knowledge/) |
| Templates | [.ai/templates/](.ai/templates/) |
| Central library (synced) | `{{CENTRAL_SYNC_PATH}}` as configured |
| Contribution guide | [.ai/CONTRIBUTE_BACK.md](.ai/CONTRIBUTE_BACK.md) |

## Subagents

Use `.claude/agents/` specialists when tasks benefit from focused roles (planning, implementation, review, testing, security, docs, research, skill architecture). Invoke explicitly or via slash commands in [.claude/commands/](.claude/commands/).

## Verification

Before claiming done:

1. Run tests/lint/build **when defined** in `.ai/knowledge/commands.md`.
2. Self-review against [.ai/templates/quality-checklist.md](.ai/templates/quality-checklist.md).
3. Run `./scripts/agent-verify.sh` where applicable.

---

*Keep this file short; extend `.ai/knowledge/` instead.*
