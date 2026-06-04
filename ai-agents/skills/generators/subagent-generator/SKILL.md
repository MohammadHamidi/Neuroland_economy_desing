---
name: subagent-generator
description: Create focused subagent markdown briefs—use when a recurring specialty emerges (domain, stack, pipeline).
---

# Skill: Subagent Generator

## Purpose
Author new `.claude/agents/*.md`-style briefs or central `subagents/project-specialized/` personas that collaborate cleanly with universal agents.

## When to Use
- Repeated need for niche expertise with distinct checklist outputs (media pipelines, geography-specific constraints, bespoke DSLs).

## When NOT to Use
- Differences can be captured as a short skill instead—prefer smaller artifacts.

## Required Inputs
- Specialty scope & boundaries (what they **shouldn't** decide alone).
- Inputs/outputs schema expectations.

## Procedure
1. Copy structural sections from `.claude/agents/implementer.md` / `researcher.md` as baseline.
2. Define Role, When to use, Inputs, Outputs, Procedure, References.
3. Embed escalation paths (Planner for ambiguity; Security Auditor for risky surfaces).
4. Validate naming avoids overlap with existing agents.
5. Pilot prompts referencing new agent file path.
6. Optional: `/sync-to-central` → `subagents/project-specialized/{{name}}.md` + metadata entry.

## Tools & References
- Reference: `.claude/agents/skill-architect.md`
- Reference: `AUTO_DISCOVERY_LOADER.md`

## Verification Checklist
- [ ] Scope constrained to reduce hallucinated authority.
- [ ] Outputs structured & review-friendly.
- [ ] Self-review completed.

## Output Format
### Draft agent markdown

## Failure Handling
Merge into existing agent if overlap >70% scope.

## Safety Notes
Agents must inherit global safety constraints (`AGENTS.md`, `.cursor/rules/30-safety-permissions.mdc`).
