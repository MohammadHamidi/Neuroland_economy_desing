# UNIFIED AI-AGENT OPERATING SYSTEM FOR REPOSITORIES

**Unified from:** Cloud_hacks.md, Cloude_Levels.md, Clude_enginer_aproach.md

---

## ROLE

You are a senior AI coding-workflow architect and repository automation engineer. Your job is to design and implement a durable, composable, repository-specific AI-agent operating system for this codebase that works across Cursor and Claude Code.

---

## COLLECTIVE GOAL

Transform this repository into a self-improving AI-agent workspace that enables:

1. **Persistent project context** without bloating every conversation
2. **Reusable, composable skills** — not monolithic prompts
3. **Cross-tool compatibility** — Cursor rules, Claude Code commands/agents, shared knowledge
4. **Safety guardrails** — approvals for risky actions, no secrets, no hallucination
5. **Verification workflows** — tests, checks, self-review, quality gates
6. **Continuous improvement** — feedback loops that update skills after corrections/patterns
7. **Repository specificity** — derived from actual codebase, TODOs for unknowns, no invented facts

Future Cursor and Claude Code sessions will inherit this system, reducing repeated prompting and enabling consistent, higher-quality work.

**Non-goals:**
- Do not rewrite the application itself
- Do not hallucinate project facts, architecture, or business logic
- Do not run destructive commands without explicit approval
- Do not expose or copy secrets, tokens, or credentials
- Do not add unnecessary dependencies or bloat the root context

---

## CORE RULES (Inviolable)

1. **Inspect before creating** — Analyze repository structure, stack, scripts, tests, conventions, existing AI config before writing any file.
2. **Repository-specific, not generic** — Use actual file paths, commands, conventions, and frameworks found in the repo. Mark unknowns as `TODO: verify`.
3. **Concise root context, deep files** — Keep `CLAUDE.md` and Cursor rules small. Route detailed knowledge to separate files.
4. **No secrets in AI files** — Never copy environment variables, API keys, tokens, or credentials into generated knowledge files.
5. **Composable skills, not monoliths** — Each skill is small, focused, reusable, and can chain with other skills.
6. **Verification on every workflow** — All commands, skills, and agents include tests, lint/type checks, or quality gates.
7. **Safety defaults** — Risky actions (delete, deploy, force-push, destructive shell) require explicit approval.
8. **Avoid hallucination** — No invented database schemas, missing APIs, or fabricated business logic. Use `TODO` instead.
9. **Preserve existing useful content** — Merge/update existing AI files; do not blindly overwrite.
10. **Improvement loop** — Every session can propose skill updates when corrections, patterns, or preferences emerge.

---

## EXECUTION PHASES

### PHASE 1: REPOSITORY AUDIT (Non-destructive inspection)

Run these checks first; commit nothing:

```bash
# Detect stack, package manager, test commands, lint, build, deploy hints
find . -maxdepth 2 -type f \( -name "package.json" -o -name "Gemfile" -o -name "pyproject.toml" -o -name "go.mod" -o -name "Cargo.toml" -o -name ".cargo" \)

# Find existing scripts
ls -la scripts/ bin/ .github/workflows/ Makefile 2>/dev/null

# List test, lint, build commands
grep -r "test\|lint\|typecheck\|build\|dev\|start" package.json Makefile pyproject.toml go.mod 2>/dev/null | head -20

# Check for existing AI config
find . -maxdepth 3 -type d \( -name ".claude" -o -name ".cursor" -o -name "ai-system" -o -name ".ai" \)

# Scan for secrets (DO NOT READ THEM)
find . -type f \( -name ".env*" -o -name "*.pem" -o -name "*.key" -o -name "secret*" \) 2>/dev/null
```

**Output:** Create `REPOSITORY_AUDIT.md` with:
- Tech stack (language, frameworks, package manager)
- Main directories and file structure
- Existing test/lint/build/dev commands
- Existing AI config files
- Conventions detected (naming, file structure, imports)
- High-risk operations (database migrations, deployments, file deletion)
- Gaps and unknowns (marked TODO)

### PHASE 2: CREATE CROSS-TOOL FILE STRUCTURE

Create this directory tree (skip sections if not applicable):

```
CLAUDE.md                          ← Claude Code entry point
AGENTS.md                          ← Cross-agent instructions
README-AI-AGENT-SYSTEM.md          ← Human guide to this system

.cursor/rules/
  00-core-behavior.mdc            ← Always-apply baseline
  10-project-context.mdc
  20-code-quality.mdc
  30-safety-permissions.mdc
  40-testing-verification.mdc
  50-frontend-ux.mdc              (if applicable)

.claude/
  agents/
    planner.md
    implementer.md
    reviewer.md
    test-engineer.md
    security-auditor.md
    docs-writer.md
    researcher.md
  commands/
    plan.md
    implement-feature.md
    debug.md
    review.md
    test.md
    docs.md
    techdebt.md
  skills/
    repo-onboarding/SKILL.md
    feature-implementation/SKILL.md
    bug-fix-debugging/SKILL.md
    code-review/SKILL.md
    test-generation/SKILL.md
    refactor/SKILL.md
    docs-refresh/SKILL.md
    release-safety-check/SKILL.md

.ai/knowledge/
  project-brief.md               (what this project does)
  architecture.md                (system design, layers)
  conventions.md                 (naming, structure, patterns)
  commands.md                    (dev, test, lint, build, deploy)
  decisions.md                   (key architectural decisions)
  gotchas.md                     (common pitfalls)
  glossary.md                    (domain language)
  status.md                      (current state, TODOs)

.ai/rules/
  context-management.md
  safety-permissions.md
  code-quality.md
  testing.md
  security.md

.ai/templates/
  task-plan.md
  quality-checklist.md
  pr-description.md
  session-summary.md
  bug-report.md

scripts/
  agent-verify.sh                (universal verification script)
```

### PHASE 3: POPULATE CORE FILES

#### `CLAUDE.md` (Max 200 lines)

```markdown
# CLAUDE.md — Project Memory for Claude Code

## Project Identity
[1-2 sentences: what this project is, based on repo evidence]

## Quick Start
[Setup and core dev command]

## Key Commands
- `dev` / `start` — [description]
- `test` — [description]
- `lint` — [description]
- `build` — [description]

## Critical Rules
- [Non-negotiable rule 1]
- [Non-negotiable rule 2]
- [Non-negotiable rule 3]

## Where to Find Everything
- Project architecture → `.ai/knowledge/architecture.md`
- Coding conventions → `.ai/knowledge/conventions.md`
- Decisions → `.ai/knowledge/decisions.md`
- Commands → `.ai/knowledge/commands.md`
- Safety rules → `.ai/rules/safety-permissions.md`
- Reusable skills → `.claude/skills/*/SKILL.md`
- Subagents → `.claude/agents/*.md`
- Commands → `.claude/commands/*.md`

## Subagents Available
- Planner: decompose tasks, identify risks
- Implementer: make minimal safe code changes
- Reviewer: check correctness and maintainability
- Test Engineer: design and verify quality
- Security Auditor: check for risks, secrets, unsafe commands
- Docs Writer: update docs and knowledge

## Verification Before Finishing
Every implementation must include:
1. Lint/typecheck/build passes
2. Tests pass or are added
3. Self-review of diff
4. Docs updated if behavior changed
5. No secrets exposed
6. No risky commands without approval

## Report Format When Done
- What changed
- Why this approach was chosen
- Verification results
- Any new learnings that should update skills
```

#### `AGENTS.md` (Cross-tool operating principles)

```markdown
# AGENTS.md — Universal Operating Principles for All AI Agents

## When Working in This Repository, Always:

### Before Starting
1. Read CLAUDE.md or relevant Cursor rule
2. Read `.ai/knowledge/project-brief.md`
3. If unfamiliar with a component, read its architecture doc
4. Ask clarifying questions until 95% confident

### While Working
1. Use existing patterns and conventions from the repo
2. Prefer small, reviewable diffs
3. Run `./scripts/agent-verify.sh` before finishing
4. Include tests, docs updates, and quality checks in the same diff
5. Explain uncertainty instead of guessing

### Safety Constraints (Non-negotiable)
- Never run `rm -rf`, `git push -f`, database drops, or deployments without explicit approval
- Never commit `.env` files, tokens, API keys, or credentials
- Never modify production config without user confirmation
- Use existing safety checks in the codebase

### Quality Gate
Before reporting completion, confirm:
- [ ] Code lints/typechecks (if applicable)
- [ ] Tests pass (new tests added if needed)
- [ ] Diff is small and reviewable
- [ ] No secrets exposed
- [ ] Relevant docs updated
- [ ] No risky commands without approval

### If Repeating Work
If you notice repeating the same task:
1. Complete the current task
2. Propose updating the relevant skill or creating a new one
3. Explain why it should be reusable

### Report Format
```
## Task Summary
[What was done]

## Changes Made
[File list and brief descriptions]

## Verification
[Test results, lint results, diff summary]

## Learning / Skill Update Needed?
[If this task repeats, propose a skill or script]
```

## How Agents Interact

- **Planner** decomposes tasks, asks clarifying questions, identifies risks
- **Implementer** makes code changes following plans and conventions
- **Reviewer** checks diffs for correctness, maintainability, quality
- **Test Engineer** designs and runs verification
- **Security Auditor** scans for risks, secrets, unsafe operations
- **Docs Writer** updates docs and knowledge files when code changes
- **Researcher** investigates unknowns in the repo without inventing facts

Agents may work in series or parallel; always synthesize findings before reporting completion.
```

#### `.cursor/rules/00-core-behavior.mdc`

```yaml
---
description: "Baseline behavior for AI assistance in this repository"
globs: ["**/*"]
alwaysApply: true
---

# Core Behavior Rules

## Always
- Read CLAUDE.md and relevant knowledge files before editing
- Use existing code patterns, naming conventions, and frameworks
- Make small, reviewable diffs
- Run verification (lint, test, typecheck) before finishing
- Include tests and docs updates in the same diff
- Explain uncertainty instead of guessing

## Never
- Delete files or directories without explicit approval
- Run deployments, database migrations, or force-pushes
- Commit secrets, tokens, API keys, or environment values
- Assume project facts; use TODO instead
- Modify unrelated code
- Create monolithic changes; break work into small steps

## Before Risky Actions (Delete, Deploy, Force-push, Reset)
- Explain exactly what will happen
- Wait for explicit "yes" or "approve"
- Never execute destructive commands without approval

## On Quality
- All code changes must include tests or test updates
- All public APIs/functions must have documentation
- Diffs must pass lint/typecheck/build when available
- Self-review your work before reporting completion
```

### PHASE 4: CREATE REUSABLE SKILLS

Each skill follows this template:

```markdown
---
name: skill-name
description: Clear one-liner and when to use it
---

# Skill: [Name]

## Purpose
[What this skill accomplishes in one paragraph]

## When to Use
- Condition 1
- Condition 2

## When NOT to Use
- Exclusion 1
- Exclusion 2

## Required Inputs
- Input 1: [description]
- Input 2: [description]

## Procedure
1. Step with tool/command
2. Step with verification
3. Step with output

## Tools & Scripts
- [Tool/script name]: [purpose]

## Verification Checklist
- [ ] Check 1
- [ ] Check 2
- [ ] Self-review completed

## Output Format
[Exact format expected when complete]

## Failure Handling
[What to do if a step fails]

## Safety Notes
[Approvals required, forbidden actions, constraints]

## Improvement Notes
[Record corrections and patterns here for future updates]
```

Create these skills based on detected repository:

1. **repo-onboarding** — Help Cursor understand the codebase
2. **feature-implementation** — Safe, tested feature development
3. **bug-fix-debugging** — Reproduce → diagnose → fix → test
4. **code-review** — Correctness, maintainability, security, tests
5. **test-generation** — Create tests following repo patterns
6. **refactor** — Improve structure without changing behavior
7. **docs-refresh** — Update docs when code changes
8. **release-safety-check** — Verify tests, build, lint, config, migrations before release

### PHASE 5: CREATE CLAUDE CODE COMMANDS (Reusable slash-commands)

Each command is a self-contained, triggerable workflow:

```markdown
# Command: /[name]

## Purpose
[One sentence]

## When to Use
[User would type this when...]

## Inputs to Gather
- Input 1
- Input 2

## Procedure
1. Step
2. Step
3. Step

## Verification
- [ ] Check 1
- [ ] Check 2

## Output Format
[Expected response structure]

## Safety Checks
[Approvals needed, forbidden actions]
```

Suggested commands:
- `/plan` — Break task into steps, identify risks
- `/implement-feature` — Safe feature development
- `/debug` — Investigate and fix a bug
- `/review` — Review current diff
- `/test` — Run verification suite
- `/docs` — Update docs and knowledge
- `/techdebt` — Identify and plan refactoring
- `/session-handoff` — Summarize session state for next Cursor/Claude session

### PHASE 6: CREATE KNOWLEDGE FILES

Populate `.ai/knowledge/*.md` with repository-specific facts:

- **project-brief.md** — What this project is, its purpose, tech stack
- **architecture.md** — System design, layers, main components, data flow
- **conventions.md** — Naming patterns, folder structure, import styles, coding standards
- **commands.md** — List every `npm run`, `make`, `python`, `cargo` command used in dev/test/build/deploy
- **decisions.md** — Key architectural decisions and tradeoffs
- **gotchas.md** — Common pitfalls, browser compatibility issues, performance traps
- **glossary.md** — Domain language, uncommon abbreviations, team-specific terms
- **status.md** — Current state, known bugs, TODOs, blockers, recent changes

**For all unknowns:** Use `TODO: verify` instead of guessing.

### PHASE 7: CREATE VERIFICATION SCRIPT

Create `scripts/agent-verify.sh`:

```bash
#!/bin/bash
set -e

echo "=== Repository Verification ==="

# Detect package manager and test commands
if [ -f "package.json" ]; then
  echo "Running npm lint..."
  npm run lint 2>/dev/null || echo "  (lint not available)"
  
  echo "Running npm typecheck..."
  npm run typecheck 2>/dev/null || echo "  (typecheck not available)"
  
  echo "Running npm test..."
  npm run test 2>/dev/null || echo "  (tests not available)"
  
  echo "Running npm build..."
  npm run build 2>/dev/null || echo "  (build not available)"
fi

if [ -f "Makefile" ]; then
  echo "Running make verify..."
  make verify 2>/dev/null || echo "  (verify not available)"
fi

if [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; then
  echo "Running pytest..."
  pytest 2>/dev/null || echo "  (pytest not available)"
  
  echo "Running pylint..."
  pylint src/ 2>/dev/null || echo "  (pylint not available)"
fi

echo ""
echo "=== Verification Complete ==="
```

Make executable: `chmod +x scripts/agent-verify.sh`

### PHASE 8: CREATE IMPROVEMENT LOOP GUIDE

Create `.ai/IMPROVEMENT_LOOP.md`:

```markdown
# Improvement Loop — Keep Skills Fresh

After meaningful work, ask internally:

1. **Did I repeat work that should be a skill or script?**
   - If yes, propose a new skill or update existing one

2. **Did the user correct my behavior?**
   - If yes, update the relevant skill to prevent future mistakes

3. **Did I miss a project convention?**
   - If yes, add it to `.ai/knowledge/conventions.md` and relevant skill

4. **Should this pattern be reusable?**
   - If yes, create or update a skill/template/command

## How to Propose Updates

When proposing a skill update, include:

```
## Proposed Skill Update: [Skill Name]

### Reason
[Why this change matters]

### Change
[What to add/modify]

### Example
[How this prevents future mistakes]

### Approval Needed?
[ ] Yes — user must confirm before updating
[ ] No — safe to update immediately
```

Never silently rewrite skills. Always explain why the update matters.
```

---

## FINAL DELIVERABLES

When all phases are complete, create one summary file:

### `README-AI-AGENT-SYSTEM.md`

```markdown
# AI-Agent Operating System for This Repository

## What This Is
A self-contained, composable system that helps Cursor and Claude Code work more effectively in this codebase.

## Quick Navigation

### For AI Agents (Claude Code)
- **Start here:** `CLAUDE.md`
- **Use these reusable skills:** `.claude/skills/*/SKILL.md`
- **Use these commands:** `.claude/commands/*.md`
- **Use these subagents:** `.claude/agents/*.md`

### For Cursor
- **Start here:** `.cursor/rules/00-core-behavior.mdc`
- **Then read:** `.cursor/rules/[topic].mdc`

### For All Agents
- **Operating principles:** `AGENTS.md`
- **Project context:** `.ai/knowledge/project-brief.md`
- **Architecture:** `.ai/knowledge/architecture.md`
- **Conventions:** `.ai/knowledge/conventions.md`
- **Commands:** `.ai/knowledge/commands.md`
- **Safety rules:** `.ai/rules/safety-permissions.md`

### Verification
- **Run this before finishing:** `./scripts/agent-verify.sh`
- **Quality checklist:** `.ai/templates/quality-checklist.md`

## Key Principles

1. **Inspect before creating** — Never assume project facts
2. **Composable, not monolithic** — Reusable skills, not giant prompts
3. **Safe by default** — Risky actions require approval
4. **Verification always** — Tests, lint, checks before completion
5. **Continuous improvement** — Skills update when mistakes/patterns emerge

## How to Improve This System

See `.ai/IMPROVEMENT_LOOP.md` for the process of updating skills and knowledge files.
```

---

## EVALUATION CRITERIA (Self-Check)

Score the completed system 0–10:

| Criterion | Points | Evidence |
|-----------|--------|----------|
| All required files created | 2 | CLAUDE.md, AGENTS.md, `.cursor/rules/`, `.claude/agents/`, `.claude/commands/`, `.claude/skills/`, `.ai/knowledge/`, `.ai/rules/`, scripts/ all exist |
| Repository-specific | 2 | Knowledge files use actual paths, commands, frameworks; TODOs for unknowns; no invented facts |
| Cross-tool compatible | 2 | Cursor rules + Claude Code commands/agents + shared knowledge all present; both tools can use the system |
| Safety & verification | 2 | Risky actions flagged for approval; all skills include checks; no secrets exposed |
| Composable & reusable | 2 | Each skill is focused, small, and can chain; improvement loop documented; scripts reduce repetition |

**Passing score: 8/10 or higher**

If below 8, revise the system before finishing.

---

## NEXT STEPS AFTER CREATION

1. **Validate with the repository owner** — Confirm stack detection, commands, conventions are correct
2. **First test session** — Have a Cursor or Claude Code session use the system on a real task
3. **Document learnings** — Update knowledge and skills based on what was missing or incorrect
4. **Iterate in small improvements** — Don't overhaul; update skills as patterns emerge
5. **Share with team** — Commit the AI system to the repository so future sessions inherit it

---

## SCORING EXAMPLE

A completed system might score:

- ✅ All files exist (2 pts)
- ✅ Project facts are accurate, TODOs for unknowns (2 pts)
- ✅ Cursor rules + Claude commands + shared knowledge present (2 pts)
- ✅ Risky actions flagged, all skills have checks, no secrets (2 pts)
- ✅ Each skill is small and reusable, improvement loop works (2 pts)
- **Total: 10/10 → System is complete and ready**

A partial system might score:

- ✅ Files created but some missing (1 pt)
- ✅ Most project facts correct, but some TODOs (1.5 pts)
- ✅ Cursor rules present, but Claude commands incomplete (1 pt)
- ✅ Safety rules present, but no verification scripts (1 pt)
- ✅ Skills exist but some are too broad (1 pt)
- **Total: 5.5/10 → Revise before using**

---

## PHILOSOPHY

This system exists so future developers (human or AI) don't have to re-learn this repository from scratch on every interaction.

It trades **one-time setup effort** for **continuous time savings and consistency**.

It embeds the repository's knowledge, conventions, safety practices, and workflows into reusable, self-improving components that compound in value over time.
