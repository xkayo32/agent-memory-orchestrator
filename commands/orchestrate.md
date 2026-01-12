---
name: orchestrate
description: Orchestrate complex multi-step tasks with memory context and systematic execution
argument-hint: "[task description]"
allowed-tools: ["*"]
---

Orchestrate complex, multi-step tasks by decomposing them into manageable subtasks, loading relevant project context, and coordinating systematic execution with verification.

## Prerequisites

Before starting orchestration:

1. **Check project initialization**:
   - Use `mcp__plugin_agent-memory_agent-memory__project_list` to see active project
   - If no project: Use `mcp__plugin_agent-memory_agent-memory__project_init` with project name, path, and git repo URL

2. **Load relevant context**:
   - Use `mcp__plugin_agent-memory_agent-memory__memory_get_context` with project_id and task description
   - This retrieves historical context, past decisions, and relevant information

3. **Check context usage**:
   - Use `mcp__plugin_agent-memory_agent-memory__context_check`
   - If usage > 70% or should_compact is true, call `mcp__plugin_agent-memory_agent-memory__context_compact` before proceeding

## Orchestration Workflow

Execute these phases in order:

### Phase 1: Task Planning

Use `mcp__plugin_agent-memory_agent-memory__task_plan` to decompose the task:
- Provide project_id
- Provide clear task description
- Set use_context=true to leverage historical knowledge
- Review returned subtasks and role assignments

**Task plan structure returned:**
```json
{
  "task_id": "task_abc123",
  "subtasks": [
    {
      "id": "1",
      "role": "architect",
      "description": "Design authentication flow",
      "status": "pending"
    },
    {
      "id": "2",
      "role": "implementer",
      "description": "Implement JWT utilities",
      "status": "pending"
    }
  ]
}
```

### Phase 2: Sequential Execution

For each subtask in order:

1. **Get next subtask**: Use `mcp__plugin_agent-memory_agent-memory__task_execute` with task_id and subtask_id
2. **Load appropriate skill**: Based on role assignment
   - architect → Load `.github/skills/architect/SKILL.md`
   - implementer → Load `.github/skills/implementer/SKILL.md`
   - tester → Load `.github/skills/tester/SKILL.md`
   - reviewer → Load `.github/skills/reviewer/SKILL.md`
   - debugger → Load `.github/skills/debugger/SKILL.md`
   - documenter → Load `.github/skills/documenter/SKILL.md`
3. **Execute with skill guidance**: Follow the loaded skill's instructions
4. **Complete subtask**: Use `mcp__plugin_agent-memory_agent-memory__task_complete` with task_id, subtask_id, and result
5. **Store important decisions**: Use `mcp__plugin_agent-memory_agent-memory__memory_store` for key information

**Important**: Complete one subtask fully before starting the next.

### Phase 3: Post-Commit Verification

After implementation and git commit:

1. **Sync git info**: Use `mcp__plugin_agent-memory_agent-memory__git_sync` with project_id
2. **Run verification**: Use `mcp__plugin_agent-memory_agent-memory__task_verify` with task_id and commit_hash
3. **Review verification results**:
   - Intent check: Does implementation match request?
   - Docs check: Is documentation current?
   - Tests check: Do all tests pass?
   - Environment check: Is application running correctly?
4. **Handle failures**:
   - If failed: Load debugger skill and address issues
   - If passed: Load documenter skill for final docs
5. **Store verification results**: Use `mcp__plugin_agent-memory_agent-memory__memory_store`

## Context Management

Monitor context usage throughout:

```
Before major steps:
  usage = context_check()
  if usage["should_compact"]:
    context_compact(project_id)
```

**Compact when**:
- Usage > 70%
- Before starting new major subtask
- Before loading large files

## Memory Storage Strategy

Store information strategically:

**Store immediately**:
- Architectural decisions (why pattern X chosen)
- Technical trade-offs (why option A over B)
- Breaking changes or migrations
- Complex implementation details
- Security decisions

**Store after completion**:
- Task summary with all subtasks
- Final verification results
- Lessons learned
- Next steps or future work

**Use appropriate types**:
- `decision` - Architectural or technical choices
- `implementation` - Code changes summary
- `context` - Background information
- `task_result` - Completed task outcomes

## Example Orchestration

**User request**: "Add user authentication with JWT tokens"

**Step 1: Initialize**
```
project_list() → "web-app-xyz"
memory_get_context("web-app-xyz", "authentication JWT")
context_check() → 45% used ✓
```

**Step 2: Plan**
```
task_plan("web-app-xyz", "Add JWT authentication", use_context=true)
→ Returns task_id and 8 subtasks with role assignments
```

**Step 3: Execute**
```
For subtask 1 (architect role):
  task_execute(task_id, "1")
  Load .github/skills/architect/SKILL.md
  Follow architect guidance to design auth flow
  Store decision in memory
  task_complete(task_id, "1", result)

For subtask 2 (architect role):
  task_execute(task_id, "2")
  Load .github/skills/architect/SKILL.md
  Choose JWT library and storage approach
  Store decision with rationale
  task_complete(task_id, "2", result)

[Continue for all subtasks...]
```

**Step 4: Verify**
```
git_sync("web-app-xyz")
task_verify(task_id, "abc123")
→ Intent: ✓, Docs: ✓, Tests: ✓, Environment: ✓
→ Result: PASSED
```

## Tips for Effective Orchestration

1. **Always load context first**: Historical knowledge prevents repeated work
2. **One role at a time**: Load only the skill needed for current subtask
3. **Store decisions immediately**: Don't wait until end of task
4. **Verify before moving on**: Each subtask should be validated
5. **Monitor context usage**: Compact proactively, not reactively
6. **Use appropriate roles**: Don't use implementer for design work
7. **Complete verification cycle**: Don't skip environment validation

## Common Patterns

**Pattern 1: New Feature**
```
architect (design) → implementer (code) → tester (tests) → reviewer (review) → documenter (docs)
```

**Pattern 2: Bug Fix**
```
debugger (diagnose) → implementer (fix) → tester (verify) → documenter (update docs)
```

**Pattern 3: Refactoring**
```
architect (plan) → implementer (refactor) → tester (regression tests) → reviewer (quality check)
```

## Error Handling

**Context overflow during execution**:
- Compact context immediately: `context_compact(project_id)`
- Resume with most recent subtask
- Context summary preserved in memory

**Subtask fails verification**:
- Don't proceed to next subtask
- Load debugger skill
- Fix issues before continuing
- Re-verify before moving on

**Lost track of progress**:
- Check active task: `task_execute(task_id)`
- Review completed subtasks in memory
- Continue from last incomplete subtask

**Project context missing**:
- Initialize if needed: `project_init(name, path, git_repo)`
- Load context manually: `memory_search(project_id, query)`
- Build context from git history: `git_get_changes(project_id)`

## Success Criteria

Orchestration is complete when:
- All subtasks finished successfully
- Post-commit verification passed all 4 phases
- Important decisions stored in memory
- Documentation updated
- No pending issues or warnings

Focus on systematic execution, appropriate role assignment, and continuous memory updates for effective task orchestration.
