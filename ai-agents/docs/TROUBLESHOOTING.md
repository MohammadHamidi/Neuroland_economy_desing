# Troubleshooting Central Sync

## Central path not found

- Confirm `central_sync_path` in `.ai/SYNC_CONFIG.json` is an **absolute** path on Windows.
- Confirm cloud sync finished; look for offline / conflict icons in Explorer or Finder.

## Skills not appearing in project

- Run `/discover-new-skills` explicitly; agents do not load files until asked.
- Check you copied to `skills/project-contributed/{{name}}/SKILL.md` not a wrong depth.

## SYNC_METADATA.json merge conflicts

- If two machines add entries simultaneously, merge the `entries` arrays by hand.
- Ensure each `id` is unique (use new UUID or `project-skill-version` slug).

## Wrong skill runs

- Skills in `.claude/skills/` can override names; remove duplicates and keep one canonical folder per skill.

## Security

- If you accidentally copied a `.env` or key into central, **rotate the secret** and remove the file from sync; cloud may retain history.
