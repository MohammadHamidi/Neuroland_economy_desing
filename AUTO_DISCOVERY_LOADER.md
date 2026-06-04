# Auto-Discovery Loader (Session Checklist)

**Purpose:** Agents do not automatically scan disk in the background. Use this checklist at **session start** (or when the user asks to sync skills) so new assets under `{{CENTRAL_SYNC_PATH}}` are noticed.

## Prerequisites

1. Read `.ai/SYNC_CONFIG.json` — confirm `central_sync_path` is set to `{{CENTRAL_SYNC_PATH}}` (absolute path on Windows).
2. Confirm the path exists or tell the user cloud sync may not be finished.

## Steps

1. **List central skill directories**

   Inspect subfolders:

   - `{{CENTRAL_SYNC_PATH}}/skills/base/`
   - `{{CENTRAL_SYNC_PATH}}/skills/generators/`
   - `{{CENTRAL_SYNC_PATH}}/skills/project-contributed/`

   Each immediate child folder **may** contain `SKILL.md`.

2. **List local skill directories**

   Compare against `.claude/skills/*/SKILL.md` in this repo.

3. **Report delta**

   Output a compact table:

   | Skill slug | Present locally? | Present centrally? | Action |
   |------------|------------------|---------------------|--------|
   | … | yes/no | yes/no | none / copy-to-project / sync-to-central |

4. **Notify user**

   - New central-only skills → suggest `/discover-new-skills`.
   - Local-only contributions → suggest `/sync-to-central` after review.

5. **Optional: central tools**

   Repeat shallow listing for:

   - `{{CENTRAL_SYNC_PATH}}/tools/base/`
   - `{{CENTRAL_SYNC_PATH}}/tools/project-contributed/`

## Rules

- Never delete central files unless the user explicitly approves.
- Never copy secrets from central into the project; redact before moving text.
- If `central_sync_path` is missing, **stop** and ask the user to fill `.ai/SYNC_CONFIG.json`.

## Reference

- [ai-agents/docs/HOW_TO_SYNC.md](ai-agents/docs/HOW_TO_SYNC.md)
- [.ai/CONTRIBUTE_BACK.md](.ai/CONTRIBUTE_BACK.md)
