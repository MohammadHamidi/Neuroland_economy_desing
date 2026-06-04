# How to Sync the Central Library

## What syncs

Your cloud provider (OneDrive, Dropbox, iCloud, etc.) syncs the **entire** `{{CENTRAL_SYNC_PATH}}/ai-agents` directory. Git is optional; some teams use both (cloud for personal machines, Git for team).

## Bootstrap a new machine

1. Install the same cloud client and log in.
2. Wait until `{{CENTRAL_SYNC_PATH}}` is fully synced.
3. Clone or copy a project that includes `.ai/SYNC_CONFIG.json` with the same `central_sync_path`.
4. Open the project in Cursor or Claude Code and run `/discover-new-skills`.

## Bootstrap a new project

1. Copy the project template (`.cursor`, `.claude`, `.ai`, root `*.md`).
2. Set `central_sync_path` in `.ai/SYNC_CONFIG.json`.
3. Run `/discover-new-skills` to pull `project-contributed` and optional `base` mirrors.

## Drift prevention

- Prefer **adding** skills with new slugs instead of overwriting others' folders.
- Use `archived/` when deprecating (move folder, note in metadata).

## See also

- [SETUP_CENTRAL_SYNC.md](../SETUP_CENTRAL_SYNC.md)
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
