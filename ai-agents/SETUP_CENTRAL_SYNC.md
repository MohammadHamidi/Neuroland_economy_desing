# Setup: Central Sync Folder

## Goal

One folder—`{{CENTRAL_SYNC_PATH}}`—synced by your cloud provider so every machine sees the same skills, tools, and subagents.

## Choose a location

**Windows (example)**  
`C:\Users\{{USER}}\OneDrive\ai-agents`

**macOS (Dropbox example)**  
`~/Library/CloudStorage/Dropbox-{{ACCOUNT}}/ai-agents`

**Linux (rclone or similar)**  
`~/sync/ai-agents`

Replace `{{USER}}`, `{{ACCOUNT}}`, and paths with your real values. **Do not** put API keys or `.env` files here.

## Steps (one-time per machine)

1. Copy this `ai-agents/` directory from the project template to `{{CENTRAL_SYNC_PATH}}` (or clone it there).
2. Wait for cloud sync to finish (Dropbox / iCloud / OneDrive / Google Drive).
3. On each machine, confirm the folder exists at the **same relative path** you will use in projects.
4. In each repository, set `.ai/SYNC_CONFIG.json` → `"central_sync_path": "{{CENTRAL_SYNC_PATH}}"` (absolute path recommended on Windows).

## Environment variable (optional)

Some users set:

```bash
export CENTRAL_SYNC_PATH="{{CENTRAL_SYNC_PATH}}"
```

On Windows (PowerShell, user profile):

```powershell
$env:CENTRAL_SYNC_PATH = "{{CENTRAL_SYNC_PATH}}"
```

Agents read **`.ai/SYNC_CONFIG.json` first**; env var can be referenced in docs for shell scripts only.

## Verify

- [ ] `{{CENTRAL_SYNC_PATH}}/SYNC_METADATA.json` exists
- [ ] `skills/base/` contains template skills (or you ran project copy step from [HOW_TO_SYNC.md](docs/HOW_TO_SYNC.md))
- [ ] A test file created on machine A appears on machine B after sync

## Troubleshooting

See [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).
