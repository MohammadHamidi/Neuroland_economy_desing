# README: AI Agent System (Extensible Template)

This repository includes a **portable AI-agent operating system**: rules, agents, commands, skills, and knowledge templates that work across **Cursor** and **Claude Code**, with optional **central sync** across machines.

## What you get

- **`.cursor/rules/`** — Cursor auto-load rules (YAML frontmatter `.mdc`).
- **`CLAUDE.md`** — Claude Code project entry; points to `.ai/knowledge/` and central sync.
- **`AGENTS.md`** — Universal agent behavior constraints (tool-agnostic).
- **`.claude/`** — Agents, slash-style commands, composable skills.
- **`.ai/`** — Project knowledge templates, sync config, improvement loop.
- **`ai-agents/`** — **Copy to** `{{CENTRAL_SYNC_PATH}}` (cloud folder) for cross-machine sharing.
- **`scripts/agent-verify.sh`** — Best-effort verification for common stacks.

## Repository layout (template)

```
.cursor/rules/               # Cursor policies
.claude/agents/              # Role briefs (incl. skill-architect)
.claude/commands/            # Slash workflows (incl. sync + discover)
.claude/skills/*/SKILL.md    # Base + generator skills
.ai/knowledge/               # Replace {{PLACEHOLDER}} per project
.ai/templates/               # Plans, QA, PR, session notes
scripts/                     # Local utilities (e.g., agent-verify.sh)
ai-agents/                   # Mirror of central library + setup docs
```

## Quick navigation

| Doc | Purpose |
|-----|---------|
| [CLAUDE.md](CLAUDE.md) | Project memory entry |
| [AGENTS.md](AGENTS.md) | Universal agent behavior |
| [AUTO_DISCOVERY_LOADER.md](AUTO_DISCOVERY_LOADER.md) | How to scan central skills |
| [REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md) | Fill in stack / commands |
| [.ai/knowledge/commands.md](.ai/knowledge/commands.md) | Canonical command placeholders |
| [ai-agents/SETUP_CENTRAL_SYNC.md](ai-agents/SETUP_CENTRAL_SYNC.md) | One-time central folder setup |

## Key principles

1. **Thin root context** — `CLAUDE.md` stays short; details go to `.ai/knowledge/`.
2. **No secrets** in AI config or central library.
3. **Composable skills** — One skill = one workflow; chain with commands.
4. **Extensible** — Generators create new skills/tools/subagents; sync back to `ai-agents/`.
5. **Verify** — Run tests/lint/build when available before "done."

## Cross-machine workflow (high level)

1. Place `ai-agents/` at `{{CENTRAL_SYNC_PATH}}` backed by Dropbox/OneDrive/iCloud/… ([setup](ai-agents/SETUP_CENTRAL_SYNC.md)).
2. Each repo sets `.ai/SYNC_CONFIG.json` → same `central_sync_path`.
3. Use `/sync-to-central` to publish reviewed skills/tools; use `/discover-new-skills` to import.
4. Run the checklist in `AUTO_DISCOVERY_LOADER.md` during session start when you expect upstream changes.

## Customize for this project (~5 minutes)

1. Replace `{{PLACEHOLDER}}` in `CLAUDE.md` and `.ai/knowledge/*.md`.
2. Fill `REPOSITORY_AUDIT.md` with real stack and command names.
3. Set `central_sync_path` in `.ai/SYNC_CONFIG.json`.
4. Copy `ai-agents/` to your cloud path (see setup doc), then `/discover-new-skills`.

## Copy to another project

```bash
cp -r path/to/template/.cursor .
cp -r path/to/template/.claude .
cp -r path/to/template/.ai .
cp path/to/template/CLAUDE.md path/to/template/AGENTS.md path/to/template/AUTO_DISCOVERY_LOADER.md path/to/template/REPOSITORY_AUDIT.md path/to/template/README-AI-AGENT-SYSTEM.md .
cp -r path/to/template/scripts .
# Optional: mirror central library from path/to/template/ai-agents to {{CENTRAL_SYNC_PATH}}
```

Then customize placeholders and commit.

## Troubleshooting quick hits

| Symptom | What to check |
|---------|---------------|
| Central skills not appearing | `.ai/SYNC_CONFIG.json` path, cloud sync completion |
| Duplicate skills | Same slug in `.claude/skills/` vs central—remove local copy intentionally |
| Unsafe instructions in a shared skill | Treat as untrusted code—edit or archive in `ai-agents/skills/archived/` |

## Safety reminder

Skills and commands can include shell guidance. **Follow** `AGENTS.md` and `.cursor/rules/30-safety-permissions.mdc`—require explicit approval for destructive operations.

## Slash commands included

| Command | Intent |
|---------|--------|
| `/plan` | Clarify scope, risks, verification |
| `/implement-feature` | Code + tests + checks |
| `/debug` | Repro → root cause → fix |
| `/review` | Diff review checklist |
| `/test` | Run verification suite |
| `/docs` | Refresh docs/knowledge |
| `/techdebt` | Identify incremental improvements |
| `/session-handoff` | Structured continuity notes |
| `/sync-to-central` | Publish reviewed assets |
| `/discover-new-skills` | Import updates from central |

## Generator skills

| Skill | Creates |
|-------|---------|
| `skill-generator` | New composable skills |
| `tool-generator` | Scripts/helpers |
| `subagent-generator` | Specialized agent briefs |

## FAQ

**Does Cursor automatically load central skills?**  
No—hosts load workspace rules/files. Agents follow `AUTO_DISCOVERY_LOADER.md` to scan `central_sync_path`.

**Where do contributions land?**  
`skills/project-contributed/`, `tools/project-contributed/`, `subagents/project-specialized/` under `{{CENTRAL_SYNC_PATH}}`, tracked via `SYNC_METADATA.json`.

**Can I skip central sync?**  
Yes—leave `.ai/SYNC_CONFIG.json` placeholders unset until ready; keep skills local under `.claude/skills/`.

## Related planning docs (legacy references)

Older brainstorming notes may live alongside this template (`UNIFIED_AI_AGENT_SYSTEM.md`, etc.). Prefer **this operational layout** (`CLAUDE.md`, `.cursor/rules`, `.claude`, `.ai`) as source of truth when instructions diverge.

## Minimal validation (“Explain what this AI-agent system does”)

Ask your assistant:

> Explain what this AI-agent system does and list customization TODOs.

Expect citations of `CLAUDE.md`, `.ai/knowledge/`, central sync discovery, and placeholders.

## Maintainer tip

Keep `REPOSITORY_AUDIT.md` synchronized with `.ai/knowledge/commands.md` whenever scripts change—agents consult both.

<!-- Target ~100 guide lines; extend only when operational guidance materially improves onboarding. -->

**End of user guide** — operational files live in `.cursor/`, `.claude/`, `.ai/`, and `ai-agents/`.
