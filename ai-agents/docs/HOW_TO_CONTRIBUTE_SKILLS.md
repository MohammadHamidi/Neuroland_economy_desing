# How to Contribute Skills to the Central Library

## Checklist before contributing

- [ ] Skill is **generic** or uses clear `{{PLACEHOLDER}}` for project commands.
- [ ] No secrets, credentials, or production URLs without redaction.
- [ ] Verification section is honest (what to run when available).
- [ ] Unique folder name under `skills/project-contributed/`.

## Steps

1. Finalize `SKILL.md` in your project under `.claude/skills/{{your-skill}}/`.
2. Copy the folder to `{{CENTRAL_SYNC_PATH}}/skills/project-contributed/{{your-skill}}/`.
3. Add an `entries[]` object to `SYNC_METADATA.json` (see schema in file header comment).
4. Commit in **this** central folder if it is version-controlled, or rely on cloud sync history.
5. On other machines, run `/discover-new-skills` in each project that should receive the skill.

## Versioning

When you change a published skill:

- Bump `version` in the skill frontmatter (if used) and in `SYNC_METADATA.json`.
- Add a short `notes` field describing the change.

See also: [HOW_TO_CREATE_SKILLS.md](../HOW_TO_CREATE_SKILLS.md).
