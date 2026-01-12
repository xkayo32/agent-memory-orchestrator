---
name: memory
description: Manage long-term project memory - store, search, and retrieve project context
argument-hint: "[operation] [parameters...]"
allowed-tools: ["mcp__plugin_agent-memory_agent-memory__*"]
---

Manage long-term project memory with semantic search, context retrieval, and intelligent storage. Use this command to store important information, search historical context, and manage memory effectively.

## Available Operations

### 1. Store Information

**Usage**: `/memory store <type> <title> <content>`

Store important information in project memory for future retrieval.

**Information types**:
- `decision` - Architectural or technical decisions with rationale
- `implementation` - Code changes and implementation details
- `context` - Background information and domain knowledge
- `task_result` - Completed task outcomes and learnings
- `bug_fix` - Bug diagnoses and fixes
- `test_result` - Test execution results and coverage

**Example**:
```
/memory store decision "JWT Authentication Architecture" "Chose jsonwebtoken library over jose because: 1) Better documentation, 2) Wider adoption (10M+ downloads), 3) Team familiarity. Trade-off: jose is more modern but less familiar. Using httpOnly cookies for XSS protection despite CSRF risk, mitigated with CSRF tokens."
```

**What to store**:
- Why decisions were made (not just what was decided)
- Trade-offs considered
- Alternatives evaluated
- Context for future reference
- Lessons learned
- Performance considerations
- Security implications

**Tool**: `mcp__plugin_agent-memory_agent-memory__memory_store`

### 2. Search Memory

**Usage**: `/memory search <query> [type] [limit]`

Search project memory using semantic similarity to find relevant historical context.

**Parameters**:
- `query` (required): Search query describing what you're looking for
- `type` (optional): Filter by information type
- `limit` (optional): Max results to return (default: 10)

**Examples**:
```
/memory search "authentication security decisions"
/memory search "database schema changes" type=implementation limit=5
/memory search "test failures related to API" type=test_result
```

**Returns**:
- Relevant stored information ranked by similarity
- Includes content, metadata, and relevance scores
- Useful for understanding past decisions and context

**Tool**: `mcp__plugin_agent-memory_agent-memory__memory_search`

### 3. Get Context

**Usage**: `/memory context <task_description>`

Automatically retrieve all relevant context for a specific task or feature.

**Example**:
```
/memory context "implementing user authentication"
```

**Returns**:
- Related past decisions
- Relevant implementations
- Similar tasks completed before
- Important context for the task

**Use before starting new tasks** to avoid repeating mistakes or reinventing solutions.

**Tool**: `mcp__plugin_agent-memory_agent-memory__memory_get_context`

### 4. Check Context Usage

**Usage**: `/memory check`

Check current context window usage and compaction status.

**Returns**:
```json
{
  "current_usage": 0.65,
  "should_compact": false,
  "total_memories": 142,
  "context_window_size": 200000,
  "used_tokens": 130000
}
```

**Use to**:
- Monitor context usage throughout tasks
- Know when to compact before overflow
- Track memory growth over time

**Tool**: `mcp__plugin_agent-memory_agent-memory__context_check`

### 5. Compact Context

**Usage**: `/memory compact`

Compact context when usage is high (>70%) to preserve important information.

**What it does**:
- Identifies most important memories
- Summarizes less critical information
- Preserves key decisions and context
- Frees up context window space

**When to use**:
- When context_check shows should_compact=true
- Before starting major new tasks
- When context usage exceeds 70%

**Important**: Compaction preserves critical information in memory store, so nothing is lost permanently.

**Tool**: `mcp__plugin_agent-memory_agent-memory__context_compact`

### 6. Get Summary

**Usage**: `/memory summary`

Get a high-level summary of recent project activity and stored context.

**Returns**:
- Recent tasks completed
- Important decisions made
- Pending work items
- Key implementation details
- Overall project state

**Use to**:
- Resume work after interruption
- Understand project status
- Review recent progress
- Orient new team members

**Tool**: `mcp__plugin_agent-memory_agent-memory__context_summary`

## Project Management

### Initialize Project

**Usage**: `/memory init <name> <path> [git_repo]`

Initialize memory tracking for a new project.

**Parameters**:
- `name`: Project name (e.g., "web-app-xyz")
- `path`: Absolute path to project directory
- `git_repo` (optional): Git repository URL

**Example**:
```
/memory init "my-web-app" "/home/user/projects/my-web-app" "https://github.com/user/my-web-app.git"
```

**Tool**: `mcp__plugin_agent-memory_agent-memory__project_init`

### List Projects

**Usage**: `/memory projects`

List all initialized projects with memory tracking.

**Returns**:
- Project names and paths
- Active project indicator
- Memory storage locations
- Git repository info

**Tool**: `mcp__plugin_agent-memory_agent-memory__project_list`

### Switch Project

**Usage**: `/memory switch <project_name>`

Switch active project context.

**Example**:
```
/memory switch "my-web-app"
```

**Tool**: `mcp__plugin_agent-memory_agent-memory__project_switch`

## Git Integration

### Sync Git Info

**Usage**: `/memory git-sync`

Synchronize git repository information for commit tracking.

**What it does**:
- Scans recent commits
- Identifies changed files
- Updates commit index
- Enables commit-based queries

**Use after**:
- Creating new commits
- Before verification
- When git history changes

**Tool**: `mcp__plugin_agent-memory_agent-memory__git_sync`

### Get Git Changes

**Usage**: `/memory git-changes [since] [limit]`

Get recent git changes with commit details.

**Parameters**:
- `since` (optional): Start date (ISO format or "7 days ago")
- `limit` (optional): Max commits to return (default: 20)

**Example**:
```
/memory git-changes "2024-01-01" 50
```

**Tool**: `mcp__plugin_agent-memory_agent-memory__git_get_changes`

### Find Commits

**Usage**: `/memory find-commits <query>`

Search commits by message, author, or file changes.

**Example**:
```
/memory find-commits "authentication bug fix"
```

**Tool**: `mcp__plugin_agent-memory_agent-memory__git_find_commits`

## Best Practices

### What to Store

**DO store**:
- ✅ Architectural decisions with rationale
- ✅ Why a specific approach was chosen
- ✅ Trade-offs and alternatives considered
- ✅ Complex implementation details
- ✅ Lessons learned from bugs
- ✅ Performance optimization reasons
- ✅ Security decisions and considerations
- ✅ Breaking changes and migrations

**DON'T store**:
- ❌ Obvious implementation details
- ❌ Auto-generated content
- ❌ Temporary notes
- ❌ Incomplete thoughts
- ❌ Duplicate information

### When to Search

**Search before**:
- Starting new features
- Making architectural decisions
- Implementing similar functionality
- Debugging related issues
- Refactoring existing code

### Context Management

**Monitor usage**:
- Check context before major tasks
- Compact proactively (not reactively)
- Store decisions before compacting

**Best workflow**:
```
1. Check context usage
2. Compact if needed
3. Get relevant context
4. Execute task
5. Store important information
```

## Example Workflows

### Workflow 1: Starting New Feature

```bash
# Get context for the feature
/memory context "implementing user authentication"

# Review similar past work
/memory search "authentication patterns"

# Check context usage
/memory check

# ... implement feature ...

# Store key decisions
/memory store decision "Auth Architecture" "Chose JWT with httpOnly cookies..."
```

### Workflow 2: Bug Investigation

```bash
# Search for related bugs
/memory search "authentication failure" type=bug_fix

# Check git history
/memory git-changes "7 days ago"

# Find relevant commits
/memory find-commits "auth"

# ... debug and fix ...

# Store bug fix
/memory store bug_fix "Login Token Undefined" "Root cause: Client read 'token' but server sent 'access_token'..."
```

### Workflow 3: Context Management

```bash
# Check current usage
/memory check
# Returns: current_usage: 0.75, should_compact: true

# Compact before major work
/memory compact

# Verify compaction
/memory check
# Returns: current_usage: 0.35, should_compact: false

# Get summary of preserved info
/memory summary
```

## Tips

1. **Store decisions, not just facts**: Explain why, not just what
2. **Use descriptive titles**: Make searches effective
3. **Search before storing**: Avoid duplicates
4. **Monitor context regularly**: Compact proactively
5. **Leverage git integration**: Track changes automatically
6. **Use appropriate types**: Makes filtering easier
7. **Get context before tasks**: Avoid repeating work

## Troubleshooting

**Can't find stored information**:
- Try different search terms
- Check information type filter
- Increase search limit
- Use git-changes if it was in a commit

**Context overflow warning**:
- Run /memory compact immediately
- Reduce stored information
- Check context usage regularly

**No results from search**:
- Verify project is initialized
- Check if information was actually stored
- Try broader search terms
- Use /memory summary to see what's stored

Focus on strategic memory management - store important context, search effectively, and compact proactively to maintain optimal performance.
