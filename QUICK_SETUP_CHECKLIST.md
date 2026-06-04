# ✅ QUICK SETUP CHECKLIST

**Time: 30 minutes to reusable template | 5 minutes per new project**

---

## PHASE 1: PREPARATION (5 min)

### Create Directories
```bash
mkdir -p .cursor/rules
mkdir -p .claude/agents .claude/commands .claude/skills
mkdir -p .ai/knowledge .ai/rules .ai/templates
mkdir -p scripts
```

- [ ] Directories created

### Verify Empty Repository
```bash
git status
```

- [ ] Repository is empty or minimal
- [ ] No existing .cursor/ or .claude/ config
- [ ] Ready to build

---

## PHASE 2: SEND TO CURSOR (1 min)

### Steps
1. Open Cursor
2. Open Cursor Agent (Cmd/Ctrl + Shift + P → "Cursor Agent")
3. Go to file: `CURSOR_COPY_PASTE_PROMPT.md`
4. Copy the entire prompt (code block inside)
5. Paste into Cursor Agent
6. Hit Enter

- [ ] Prompt sent to Cursor
- [ ] Cursor is processing (wait 10–15 min)

---

## PHASE 3: CURSOR GENERATES (10–15 min)

**You wait here. Cursor is creating:**

```
✓ AGENTS.md
✓ CLAUDE.md
✓ README-AI-AGENT-SYSTEM.md
✓ REPOSITORY_AUDIT.md
✓ .cursor/rules/*.mdc (5 files)
✓ .claude/agents/*.md (7 agents)
✓ .claude/commands/*.md (8 commands)
✓ .claude/skills/*/*.md (8 skills)
✓ .ai/knowledge/*.md (8 templates)
✓ .ai/IMPROVEMENT_LOOP.md
✓ .ai/templates/*.md (4 templates)
✓ scripts/agent-verify.sh
```

**Status:**
- [ ] Cursor finished (will announce "Complete")
- [ ] No errors
- [ ] Ready to review

---

## PHASE 4: REVIEW (5 min)

### Check Files Exist

```bash
ls -la AGENTS.md CLAUDE.md README-AI-AGENT-SYSTEM.md
ls -la .cursor/rules/*.mdc | wc -l              # Should be 5
ls -la .claude/agents/*.md | wc -l              # Should be 7
ls -la .claude/commands/*.md | wc -l            # Should be 8
ls -la .claude/skills/*/*.md | wc -l            # Should be 8
ls -la .ai/knowledge/*.md | wc -l               # Should be 8
```

- [ ] All files present
- [ ] Correct file counts

### Check for {{PLACEHOLDER}}

```bash
grep -r "{{" . --include="*.md" | head -10
```

- [ ] See placeholders like `{{STACK}}`, `{{TEST_COMMAND}}`
- [ ] This is GOOD — users will customize these

### Check for Secrets

```bash
grep -r "API_KEY\|SECRET\|PASSWORD\|TOKEN" . --include="*.md"
```

- [ ] No output (no secrets found)
- [ ] Safe to commit

### Quick Content Check

```bash
wc -l CLAUDE.md                    # Should be ~150
wc -l AGENTS.md                    # Should be ~200
head -5 .cursor/rules/00-core-behavior.mdc    # Should have YAML frontmatter
head -10 .claude/skills/repo-onboarding/SKILL.md  # Should be a skill template
```

- [ ] File sizes are reasonable
- [ ] Skill templates look good
- [ ] YAML frontmatter in Cursor rules

---

## PHASE 5: COMMIT (2 min)

```bash
git add -A
git commit -m "feat: universal AI-agent operating system template

- Created reusable CLAUDE.md, AGENTS.md, and operating rules
- Created 8 reusable skills for any project type
- Created 7 specialist agents for coordinated work
- Created knowledge base templates for project customization
- All files use {{PLACEHOLDER}} for easy project adaptation
- See SETUP_INSTRUCTIONS.md for deployment to projects"
```

- [ ] All files committed
- [ ] Commit message includes key files

---

## PHASE 6: TEST (5 min)

### Test in Cursor

Send this message to Cursor:

```
Explain what this AI-agent system is and what files are available.
```

**Expected Response:**
- Cursor reads CLAUDE.md
- Mentions the file structure
- Lists what needs customization
- References .ai/knowledge/
- Does NOT repeat itself

```
✓ Reads CLAUDE.md
✓ Understands file structure
✓ Lists customization TODOs
✓ No repetition
```

- [ ] Test passed
- [ ] Cursor understands the system
- [ ] Ready to deploy

---

## PHASE 7: SAVE AS TEMPLATE (2 min)

### Option A: Git Repository (Recommended)

```bash
# Create a new repo to store the template
mkdir ~/ai-agent-template
cd ~/ai-agent-template
git init

# Copy from your current project
cp ../my-project/AGENTS.md .
cp ../my-project/CLAUDE.md .
cp -r ../my-project/.cursor .
cp -r ../my-project/.claude .
cp -r ../my-project/.ai .
cp -r ../my-project/scripts .

git add .
git commit -m "init: AI-agent template"
```

- [ ] Template repository created
- [ ] Ready to clone/copy

### Option B: Compressed Archive

```bash
cd /path/to/template
tar -czf ~/ai-agent-template.tar.gz \
  AGENTS.md CLAUDE.md .cursor .claude .ai scripts

# To use:
# tar -xzf ~/ai-agent-template.tar.gz
```

- [ ] Archive created
- [ ] Stored safely

### Option C: Just Use as-is

Keep current project as template. When ready for new project:

```bash
cp -r /path/to/template/.cursor .
cp -r /path/to/template/.claude .
cp -r /path/to/template/.ai .
```

- [ ] Template location noted

---

## PHASE 8: DEPLOY TO NEW PROJECT (5 min per project)

### For Each New Project

```bash
# 1. Create project
mkdir my-new-project
cd my-new-project
git init

# 2. Copy template
cp -r ~/ai-agent-template/.cursor .
cp -r ~/ai-agent-template/.claude .
cp -r ~/ai-agent-template/.ai .
cp ~/ai-agent-template/*.md .

# 3. Customize REPOSITORY_AUDIT.md
nano REPOSITORY_AUDIT.md
```

**What to fill in REPOSITORY_AUDIT.md:**

```markdown
# [Your Project Name]

## Stack
- Language: [JavaScript/Python/Rust/Go/etc.]
- Framework: [React/FastAPI/Axum/etc.]
- Package Manager: [npm/pip/cargo/go/etc.]
- Test Framework: [Jest/pytest/etc.]
- Linter: [ESLint/pylint/etc.]

## Key Directories
- src/ — main code
- tests/ — tests
- [other directories]

## Key Commands
- Dev: npm run dev
- Test: npm run test
- Lint: npm run lint
- Build: npm run build

## Conventions
- [Your naming conventions]
- [Your code style]
- [Your patterns]

## High-Risk Operations
- Database migrations: [where they are]
- Deployment: [where it happens]
```

- [ ] REPOSITORY_AUDIT.md filled in
- [ ] Actual commands listed (not templates)
- [ ] Project conventions documented

### Customize Knowledge Files

```bash
# 2. project-brief.md
nano .ai/knowledge/project-brief.md
# Fill in: {{PROJECT_NAME}}, {{PURPOSE}}, {{STACK}}

# 3. commands.md
nano .ai/knowledge/commands.md
# Replace {{DEV_COMMAND}}, {{TEST_COMMAND}}, etc. with actual commands

# 4. conventions.md
nano .ai/knowledge/conventions.md
# Add project-specific patterns

# 5. architecture.md
nano .ai/knowledge/architecture.md
# Describe your system architecture
```

- [ ] .ai/knowledge/project-brief.md updated
- [ ] .ai/knowledge/commands.md updated with actual commands
- [ ] .ai/knowledge/conventions.md customized
- [ ] .ai/knowledge/architecture.md added

### Commit

```bash
git add .
git commit -m "chore: AI-agent environment setup

- Deployed AI-agent system from template
- Customized REPOSITORY_AUDIT.md with project stack
- Configured knowledge base for this project
- Ready for Cursor/Claude Code to auto-use"
```

- [ ] All files committed
- [ ] Ready to use

---

## DONE! ✅

**You now have:**

| Item | Status |
|------|--------|
| Cursor auto-loads rules | ✅ Working |
| Claude Code auto-loads memory | ✅ Working |
| Project context persists | ✅ Working |
| Reusable skills available | ✅ Ready |
| Safety guardrails in place | ✅ Active |
| Verification workflows | ✅ Configured |
| Improvement loop | ✅ Documented |

---

## QUICK REFERENCE: Files to Customize Per Project

| File | Time | What to Do |
|------|------|-----------|
| REPOSITORY_AUDIT.md | 3 min | Fill in stack, commands, conventions |
| .ai/knowledge/project-brief.md | 2 min | Project name and purpose |
| .ai/knowledge/commands.md | 2 min | Actual dev/test/build commands |
| .ai/knowledge/conventions.md | 2 min | Add project-specific patterns |
| .ai/knowledge/architecture.md | 3 min | Describe system design |
| **Total** | **~12 min** | Done |

Everything else is copied as-is.

---

## REUSE QUICK REFERENCE

```bash
# Template → New Project (one command)
cp -r ~/template/{.cursor,.claude,.ai,*.md} new-project/

# Then customize (5 min)
cd new-project
nano REPOSITORY_AUDIT.md
nano .ai/knowledge/project-brief.md
nano .ai/knowledge/commands.md

# Done!
git add . && git commit -m "chore: AI setup"
```

---

## VALIDATION CHECKLIST (Before Using)

Send this message to Cursor in the new project:

```
Explain this project and what I need to do with it.
```

**Expected:**
- ✅ Cursor reads CLAUDE.md
- ✅ Cursor reads REPOSITORY_AUDIT.md
- ✅ Cursor reads .ai/knowledge/
- ✅ Cursor explains the project
- ✅ Cursor lists what's customized
- ✅ Cursor lists what's NOT yet filled in
- ✅ No repetition
- ✅ No hallucinations

If all pass → **Cursor is working correctly!**

---

## TROUBLESHOOTING

| Issue | Fix |
|-------|-----|
| Cursor says "unknown project" | Fill in REPOSITORY_AUDIT.md |
| Cursor asks same question twice | Update .ai/knowledge/ with answer |
| Cursor doesn't use .cursor/rules/ | Restart Cursor or reload |
| File formatting is wrong | Check YAML frontmatter in Cursor rules |
| Missing a skill | Use existing skills to teach Cursor |

---

## NEXT STEPS

**Option 1: Deploy to One Existing Project**
1. Verify template works (Phase 6 test)
2. Deploy to one of your projects (Shenoto, Codica, Salis, etc.)
3. Test with real task
4. Iterate based on feedback

**Option 2: Deploy to All Projects**
1. Set up template (Phases 1–7)
2. Deploy to all 6–8 active projects
3. Customize each in parallel (5 min each)
4. Test one at a time

**Option 3: Progressive Rollout**
1. Set up template
2. Test with Cursor on one small feature
3. Observe what works/what's missing
4. Update skills/knowledge
5. Roll out to team

---

## TIME TRACKING

| Phase | Time | Done |
|-------|------|------|
| 1. Preparation | 5 min | [ ] |
| 2. Send to Cursor | 1 min | [ ] |
| 3. Cursor generates | 10–15 min | [ ] |
| 4. Review | 5 min | [ ] |
| 5. Commit | 2 min | [ ] |
| 6. Test | 5 min | [ ] |
| 7. Save template | 2 min | [ ] |
| **Total First Time** | **30–40 min** | [ ] |
| **Per New Project** | **5 min** | [ ] |

---

## SUMMARY

```
┌─────────────────────────────────────┐
│  EMPTY PROJECT                      │
└──────────────┬──────────────────────┘
               │
               ↓
┌─────────────────────────────────────┐
│  Create Directories + Send Prompt   │
│  to Cursor (5 min)                  │
└──────────────┬──────────────────────┘
               │
               ↓
        [CURSOR WORKS]
            (10–15 min)
               │
               ↓
┌─────────────────────────────────────┐
│  Review + Commit (10 min)           │
└──────────────┬──────────────────────┘
               │
               ↓
┌─────────────────────────────────────┐
│  REUSABLE TEMPLATE READY            │
│  (Store safely)                     │
└──────────────┬──────────────────────┘
               │
      ┌────────┴────────┐
      ↓                 ↓
┌──────────────┐  ┌──────────────┐
│ Project A    │  │ Project B    │
│ (5 min)      │  │ (5 min)      │
└──────────────┘  └──────────────┘
      ↓                 ↓
  ┌───┴─────────────────┴───┐
  │ Deploy to 6+ projects    │
  │ (30 min total)          │
  └─────────────────────────┘
      ↓
  All projects using
  same AI-agent system
  automatically
```

---

## READY?

1. Go to: `CURSOR_COPY_PASTE_PROMPT.md`
2. Copy the prompt
3. Send to Cursor
4. Follow phases above
5. In 30 minutes: reusable template ready for all projects

**Let's go! 🚀**
