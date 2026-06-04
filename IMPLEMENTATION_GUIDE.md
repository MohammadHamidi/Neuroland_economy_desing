# IMPLEMENTATION GUIDE: How to Apply the Unified AI-Agent System

This guide shows how to actually implement the unified system message in `UNIFIED_AI_AGENT_SYSTEM.md`.

---

## QUICK START (5 minutes)

**Copy this single message into Cursor Agent or Claude Code:**

```markdown
Read `UNIFIED_AI_AGENT_SYSTEM.md` in this repository.

Your job:
1. Inspect the repository (Phase 1)
2. Create the file structure (Phase 2)
3. Populate core files (Phase 3)
4. Create reusable skills (Phase 4)

Do not run destructive commands. Do not fabricate project facts. Use TODO for unknowns.

Report when complete with:
- Files created
- Stack detected
- Any TODOs needing user input
- Self-score (0–10)
```

---

## FULL EXECUTION WORKFLOW

### STEP 1: Prepare the Repository

Before invoking the system, ensure:

```bash
cd /path/to/repository

# Make sure you have a git status you're comfortable with
git status

# Optionally create a feature branch for AI-system setup
git checkout -b ai/setup-agent-operating-system
```

### STEP 2: Invoke in Cursor Agent

**In Cursor's Agent mode**, paste:

```
You are a senior AI coding-workflow architect.

Your job: Turn this repository into a durable AI-agent operating system.

Read the attached UNIFIED_AI_AGENT_SYSTEM.md.

Then execute:

1. PHASE 1: Repository Audit
   - Detect stack, commands, conventions
   - Create REPOSITORY_AUDIT.md
   - Report what you found

2. PHASE 2: Create File Structure
   - Build all directories in the UNIFIED_AI_AGENT_SYSTEM.md
   - Do not delete existing files
   - Merge if files already exist

3. PHASE 3: Populate Core Files
   - Create CLAUDE.md (concise, ~150 lines)
   - Create AGENTS.md (operating principles)
   - Create .cursor/rules/*.mdc (baseline rules)

4. PHASE 4: Create Initial Skills
   - repo-onboarding
   - feature-implementation
   - bug-fix-debugging
   - code-review
   - test-generation
   - refactor
   - docs-refresh
   - release-safety-check

Stop after Phase 4. Do not continue to Phase 5–8 until I approve.

Rules:
- Inspect the repo first; never guess
- Use TODO for unknowns
- Do not expose secrets
- Do not run destructive commands
- Merge existing AI config files; do not overwrite

When done, report:
- Stack detected
- Files created (with line counts)
- Any TODOs
- Self-score (0–10) based on evaluation criteria
```

### STEP 3: Invoke in Claude Code

**In Claude Code's `/plan` command:**

```
/plan

Turn this repository into an AI-agent operating system.

Use UNIFIED_AI_AGENT_SYSTEM.md as the complete specification.

Task:
1. Audit the repository (Phase 1)
2. Create the file structure (Phase 2)
3. Populate CLAUDE.md, AGENTS.md, .cursor/rules/ (Phase 3)
4. Create 8 reusable skills in .claude/skills/ (Phase 4)
5. Create knowledge files in .ai/knowledge/ (Phase 5)

Report progress after each phase. Ask for approval before Phase 5.

Safety:
- Inspect first, never guess
- Use TODO for unknowns
- No secrets in any file
- Preserve existing AI config
- No destructive commands
```

Then use `/implement-feature` to execute.

---

## WHAT TO EXPECT

### Phase 1 Output: REPOSITORY_AUDIT.md

```markdown
# Repository Audit

## Stack Detected
- **Language:** Python 3.9+
- **Framework:** FastAPI
- **Package Manager:** pip
- **Test Framework:** pytest
- **Linter:** pylint, black
- **Type Checker:** mypy

## Key Directories
- `src/` — main application
- `tests/` — test suite
- `scripts/` — utility scripts
- `docs/` — documentation

## Key Commands
- Dev: `python -m uvicorn src.main:app --reload`
- Test: `pytest tests/`
- Lint: `pylint src/`
- Format: `black src/ tests/`
- Type: `mypy src/`

## Existing Scripts
- `scripts/setup.sh` — environment setup
- `scripts/migrate.sh` — database migrations

## Conventions Detected
- Snake case for modules/functions
- Docstring format: Google style
- Testing pattern: test_*.py files in tests/
- API routes in `src/routes/`

## High-Risk Operations
- Database migrations (in scripts/migrate.sh)
- Production deployment (TODO: detect)

## Unknowns (TODO)
- [ ] Verify database type (PostgreSQL? SQLite?)
- [ ] Confirm current team size
- [ ] Identify deployment infrastructure
```

### Phase 2–3 Output: File Tree

```
✅ Created CLAUDE.md (185 lines)
✅ Created AGENTS.md (220 lines)
✅ Created .cursor/rules/00-core-behavior.mdc
✅ Created .cursor/rules/10-project-context.mdc
✅ Created .cursor/rules/20-code-quality.mdc
✅ Created .cursor/rules/30-safety-permissions.mdc
✅ Created .cursor/rules/40-testing-verification.mdc

✅ Created .ai/knowledge/project-brief.md
✅ Created .ai/knowledge/architecture.md
✅ Created .ai/knowledge/conventions.md
✅ Created .ai/knowledge/commands.md
```

### Phase 4 Output: Skill Examples

**Example: repo-onboarding/SKILL.md**

```markdown
---
name: repo-onboarding
description: Help an AI agent understand the codebase structure, conventions, architecture, and key workflows before making changes
---

# Skill: Repository Onboarding

## Purpose
When an AI agent (Cursor or Claude Code) is unfamiliar with this codebase, this skill guides systematic exploration to build confident understanding without making changes or running code.

## When to Use
- First session in this repository
- Before starting a new feature or bugfix
- When navigating unfamiliar modules
- Before code review of an unfamiliar area

## Procedure
1. Read `CLAUDE.md` — project identity, stack, key commands
2. Read `.ai/knowledge/project-brief.md` — what this project does
3. Read `.ai/knowledge/architecture.md` — system design
4. Read `.ai/knowledge/conventions.md` — coding patterns
5. Skim `src/` folder structure — get visual map
6. Read 1–2 key files in the area you'll work
7. Note any unknowns or questions

## Tools
- VS Code explorer (visual map)
- grep/find (locate related code)
- `.ai/knowledge/*.md` files (reference)

## Verification Checklist
- [ ] Can you explain the project purpose in one sentence?
- [ ] Do you know the main frameworks (FastAPI, React, etc.)?
- [ ] Do you know how to run tests locally?
- [ ] Do you understand the folder structure?
- [ ] Can you name 3 key design decisions?

## Output Format
```
## Onboarding Complete

### Project Summary
[One sentence about what this project does]

### Stack
- Language: [language]
- Main Framework: [framework]
- Test Command: [command]

### Architecture Overview
[2–3 sentences about system design]

### Key Conventions
- [Convention 1]
- [Convention 2]

### Ready to Work
[Yes/No] — If no, ask clarifying questions now
```

## Safety Notes
- Read only; do not modify files
- Do not run any commands yet
```

---

## TYPICAL TIMELINE

| Phase | Time | Notes |
|-------|------|-------|
| Phase 1: Audit | 5–10 min | Inspect repo, detect stack, create audit file |
| Phase 2: Structure | 10–15 min | Create directories and placeholder files |
| Phase 3: Core Files | 15–20 min | Write CLAUDE.md, AGENTS.md, Cursor rules |
| Phase 4: Skills | 30–45 min | Create 8 reusable skills with templates |
| Phase 5: Knowledge | 20–30 min | Populate architecture, conventions, commands |
| Phase 6–8: Polish | 15–20 min | Scripts, improvement loop, README |
| **Total** | **90–150 min** | **One focused session; can be split** |

---

## HOW TO INTEGRATE INTO YOUR WORKFLOW

### Option A: One-Shot Setup
```bash
# Day 1: Run the full system setup
# - Invoke Cursor Agent or Claude Code with the unified prompt
# - Wait for Phase 4–5 completion
# - Review and approve TODOs
# - Commit to repository

git add .cursor/ .claude/ .ai/ AGENTS.md CLAUDE.md README-AI-AGENT-SYSTEM.md
git commit -m "feat: AI-agent operating system for repository"
git push
```

### Option B: Incremental Setup (Lower Risk)
```bash
# Day 1: Run Phase 1–3 only
# - Detect stack, create core files
# - Commit core rules
# - Test with Cursor on a small task

git add CLAUDE.md AGENTS.md .cursor/ REPOSITORY_AUDIT.md
git commit -m "feat: core AI-agent rules and memory"

# Day 2: Run Phase 4–5
# - Add skills and knowledge
# - Test with Claude Code
# - Update based on feedback

git add .claude/skills/ .ai/knowledge/
git commit -m "feat: reusable skills and knowledge base"

# Day 3: Polish Phase 6–8
# - Add verification scripts
# - Document improvement loop
# - Final review

git add scripts/ .ai/ README-AI-AGENT-SYSTEM.md
git commit -m "docs: verification, improvement loop, and documentation"
```

### Option C: Continuous Improvement
```bash
# After each Cursor/Claude Code session:
# 1. Did the AI agent repeat work?
# 2. Did the AI agent miss a convention?
# 3. Did the AI agent need approval for something risky?
# 
# If yes → update the relevant skill or knowledge file
# Commit as: "docs: update [skill-name] based on [issue]"
```

---

## VALIDATION CHECKLIST

After system setup, verify:

```bash
# All directories exist
[ -d .cursor/rules ] && echo "✓ Cursor rules"
[ -d .claude/agents ] && echo "✓ Claude agents"
[ -d .claude/commands ] && echo "✓ Claude commands"
[ -d .claude/skills ] && echo "✓ Claude skills"
[ -d .ai/knowledge ] && echo "✓ Knowledge files"
[ -d .ai/rules ] && echo "✓ Safety rules"
[ -d scripts ] && echo "✓ Scripts"

# Core files exist
[ -f CLAUDE.md ] && echo "✓ CLAUDE.md"
[ -f AGENTS.md ] && echo "✓ AGENTS.md"
[ -f README-AI-AGENT-SYSTEM.md ] && echo "✓ README"

# No secrets exposed
grep -r "API_KEY\|SECRET\|PASSWORD\|TOKEN" .claude .ai .cursor 2>/dev/null && \
  echo "⚠ Secrets found!" || echo "✓ No secrets detected"

# Git is clean
git status --porcelain | head -20
```

---

## TROUBLESHOOTING

### "AI agent doesn't understand the project"
→ Check `.ai/knowledge/project-brief.md` — is it accurate?
→ Have agent re-read CLAUDE.md

### "AI agent keeps asking the same question"
→ Update the relevant skill to include that context
→ Add it to `.ai/knowledge/glossary.md` or `conventions.md`

### "AI agent ran a destructive command"
→ Update `.cursor/rules/30-safety-permissions.mdc`
→ Make the constraint more explicit
→ Add an example of what NOT to do

### "Skills are too generic"
→ Each skill should reference actual file paths, commands, and conventions
→ Update skills with repo-specific examples
→ Use `.ai/knowledge/` as the source of truth

### "The system feels bloated"
→ This is normal for the first iteration
→ Prune unused skills and knowledge files after 2–3 sessions
→ Keep CLAUDE.md and Cursor rules concise

---

## SCORING YOUR SYSTEM

After setup, grade yourself 0–10:

**Completeness** (2 pts)
- [ ] All required directories exist
- [ ] Core files present (CLAUDE.md, AGENTS.md, rules)
- [ ] At least 4 skills created
- [ ] Knowledge base populated

**Repository Accuracy** (2 pts)
- [ ] Stack detected correctly
- [ ] Commands are accurate
- [ ] Conventions match actual code
- [ ] TODOs for unknowns, no guesses

**Safety** (2 pts)
- [ ] Risky actions flagged in rules
- [ ] No secrets in any file
- [ ] Verification checks documented
- [ ] Approval workflow clear

**Usability** (2 pts)
- [ ] Cursor rules are clear
- [ ] CLAUDE.md is concise (<200 lines)
- [ ] Skills are reusable and focused
- [ ] Improvement loop documented

**Composability** (2 pts)
- [ ] Each skill is small (not monolithic)
- [ ] Skills can chain together
- [ ] No duplicated knowledge
- [ ] Clear routing from root to detailed files

**Target: 8–10/10 to deploy. Below 8: revise before using.**

---

## NEXT STEPS AFTER SETUP

1. **First real task in Cursor** — Have Cursor use the system on a real feature or bugfix
2. **Collect feedback** — Note what worked, what was missing, what was confusing
3. **Update skills** — One update per major feedback item
4. **Iterate** — 3–5 tasks before the system stabilizes
5. **Share with team** — Commit the system; let humans use it alongside AI agents

---

## ADDITIONAL RESOURCES

- **System Message:** `UNIFIED_AI_AGENT_SYSTEM.md` (comprehensive specification)
- **Skill Template:** `.claude/skills/SKILL_TEMPLATE.md` (copy this for new skills)
- **Improvement Loop:** `.ai/IMPROVEMENT_LOOP.md` (how to evolve the system)
- **Operating Principles:** `AGENTS.md` (what all AI agents must follow)

---

## KEY TAKEAWAY

This system transforms a repository from **"AI agent needs repeated explanations"** to **"AI agent understands the project and knows what's safe."**

It's worth the initial 2–3 hour setup because future AI sessions (and teammates) will save 10× that time over the next year.

Start with Phase 1–3. Test with one real task. Iterate based on what you learn.
