# How to Create Skills (Central Library)

## When to create a skill

- You repeat the same multi-step workflow across sessions or projects.
- The workflow is **tool- and stack-agnostic** enough to reuse with `{{PLACEHOLDER}}` command names.
- You can describe **verification** (tests, lint, dry-run) without inventing project facts.

## Naming

Use kebab-case folder names under `skills/project-contributed/`:

`{{PROJECT_NAME}}-{{pattern-name}}/SKILL.md`

Example slug (illustrative only): `{{PROJECT_NAME}}-api-error-handling`

## Procedure

1. In a project, follow the **skill-generator** skill: `.claude/skills/skill-generator/SKILL.md` (or central `skills/generators/skill-generator/SKILL.md`).
2. Draft `SKILL.md` using the standard sections: Purpose, When to Use, Procedure, Verification, Safety.
3. Test the skill on a real task in that project.
4. Run `/sync-to-central` (project command) or copy manually to `{{CENTRAL_SYNC_PATH}}/skills/project-contributed/{{SLUG}}/`.
5. Append an entry to `SYNC_METADATA.json` with origin project, author, version, and path.

## Do not

- Commit secrets, tokens, or internal URLs that are not placeholders.
- Encode **one-off** tasks that will never recur.
- Duplicate an existing skill—extend or version instead (bump `version` in metadata).

## More reading

- [docs/HOW_TO_CONTRIBUTE_SKILLS.md](docs/HOW_TO_CONTRIBUTE_SKILLS.md)
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
