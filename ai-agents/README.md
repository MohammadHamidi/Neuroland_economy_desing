# Central AI Agent Sync Library

This folder is the **single source of truth** for reusable skills, tools, subagents, and shared knowledge across all your projects and machines.

## What this is

- **Not** tied to one repository. Copy or move this entire `ai-agents/` tree to `{{CENTRAL_SYNC_PATH}}` (e.g. Dropbox, iCloud Drive, OneDrive).
- Cloud storage syncs it to every machine; each project points to the same path via `.ai/SYNC_CONFIG.json`.
- Cursor and Claude Code **do not** auto-read this path by themselves; agents follow [AUTO_DISCOVERY_LOADER.md](../AUTO_DISCOVERY_LOADER.md) in each project to scan and adopt new files.

## Layout (see plan)

| Path | Purpose |
|------|---------|
| `skills/base/` | Universal skills shipped with the template |
| `skills/generators/` | Skills that create new skills, tools, or subagents |
| `skills/project-contributed/` | Skills contributed from individual projects |
| `tools/base/` | Shared scripts (e.g. verification) |
| `subagents/base/` | Universal agent role definitions |
| `knowledge/` | Optional cross-project and per-project knowledge |
| `SYNC_METADATA.json` | Registry of contributions (origins, versions) |

## First-time setup

1. Read [SETUP_CENTRAL_SYNC.md](SETUP_CENTRAL_SYNC.md).
2. Place this folder at your chosen `{{CENTRAL_SYNC_PATH}}`.
3. Set the same path in each project's `.ai/SYNC_CONFIG.json`.
4. Use the project's `/discover-new-skills` command to pull updates.

## Customize

Replace all `{{PLACEHOLDER}}` values in docs and JSON templates. Never commit secrets or API keys into this tree.
