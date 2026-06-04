# Central Library Architecture

## Layers

1. **Project layer** — Each repo has `.cursor/`, `.claude/`, `.ai/` and points to central via `.ai/SYNC_CONFIG.json`.
2. **Central sync folder** — This `ai-agents/` tree at `{{CENTRAL_SYNC_PATH}}`, replicated by cloud sync.
3. **Auto-discovery** — Documented per project in `AUTO_DISCOVERY_LOADER.md`; agents scan `central_sync_path` and report new or changed skills.

## Data flow

- **Push:** Project creates or updates a skill → `/sync-to-central` → `skills/project-contributed/` + `SYNC_METADATA.json`.
- **Pull:** `/discover-new-skills` → compare central tree to project → copy selected `SKILL.md` (and optional tools) into `.claude/skills/`.

## Files of record

| File | Role |
|------|------|
| `SYNC_METADATA.json` | Contribution registry (who, what, version) |
| `skills/base/` | Curated universal skills (optional mirror of template) |
| `skills/generators/` | Meta-skills for generating more skills/tools/agents |

## Limitations

- IDEs do not execute a background daemon: **an agent session** must run discovery steps.
- Conflicts from simultaneous edits: resolve like any shared folder; prefer small, versioned skill updates.
