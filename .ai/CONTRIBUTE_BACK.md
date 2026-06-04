# Contributing Back to the Central Library

This repository can **publish** reusable assets to `central_sync_path` defined in `.ai/SYNC_CONFIG.json`.

## What to contribute

- Skills representing repeatable workflows (`SKILL.md`).
- Tiny scripts/tools (`scripts/` mirrors → central `tools/project-contributed/`).
- Specialized subagent briefs (`subagents/project-specialized/`).

## Preconditions

- Content contains **no secrets** or proprietary URLs—use placeholders.
- You tested the artifact at least once on a real task.

## Steps

1. Follow `.claude/commands/sync-to-central.md`.
2. Append metadata to `${central_sync_path}/SYNC_METADATA.json`.
3. Allow cloud sync to propagate before expecting other machines to discover updates.

## Governance

- Prefer additive folders (new slug) over silent overwrite.
- Deprecate by moving artifacts to `${central_sync_path}/skills/archived/` with metadata notes.

See also: `ai-agents/docs/HOW_TO_CONTRIBUTE_SKILLS.md`.
