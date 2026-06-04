---
name: skill-generator
description: Turn recurring workflows into reusable SKILL.md files—use when the same multi-step prompt repeats across sessions.
---

# Skill: Skill Generator

## Purpose
Promote repeatable workflows into composable skills suitable for `.claude/skills/` and optional promotion to `{{CENTRAL_SYNC_PATH}}`.

## When to Use
- Same sequence executed ≥3× with minor variation.
- Workflow benefits from structured checklist + verification gates.

## When NOT to Use
- One-off tasks unlikely to recur.

## Required Inputs
- Examples of prior executions or bullet outline.
- Intended skill slug (`{{PROJECT_NAME}}-{{pattern}}` style if contributing centrally).

## Procedure
1. Extract stable steps vs contextual noise.
2. Parameterize commands via placeholders (`{{TEST_COMMAND}}`, etc.).
3. Draft `SKILL.md` using standard sections from sibling skills (Purpose → Safety Notes).
4. Run draft mentally against Reviewer checklist (`code-review` skill).
5. Pilot on a small task; revise.
6. Optional: `/sync-to-central` after explicit approval (`CONTRIBUTE_BACK.md`).

## Tools & References
- Reference: `.claude/agents/skill-architect.md`
- Reference: `ai-agents/HOW_TO_CREATE_SKILLS.md`

## Verification Checklist
- [ ] No secrets embedded.
- [ ] Verification section realistic for arbitrary repos using placeholders.
- [ ] Self-review completed.

## Output Format
### Proposed slug & purpose
### Draft SKILL.md (markdown)

## Failure Handling
If workflow too repo-specific, keep local-only until generalized.

## Safety Notes
Skills must encode approval gates for destructive operations—never silently automate prod risk.
