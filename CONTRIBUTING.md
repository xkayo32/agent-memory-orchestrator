# Contributing to Agent Memory & Task Orchestrator

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Component Guidelines](#component-guidelines)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)

---

## Code of Conduct

This project follows a standard code of conduct:

- **Be respectful** - Treat all contributors with respect
- **Be constructive** - Provide helpful, actionable feedback
- **Be collaborative** - Work together to improve the project
- **Be inclusive** - Welcome contributors of all backgrounds and skill levels

---

## Getting Started

### Prerequisites

- Python 3.8+
- Claude Code installed
- Git
- Basic understanding of Claude Code plugins

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Test locally
cc --plugin-dir .
```

---

## Development Workflow

### Branch Strategy

- `main` - Stable releases
- `develop` - Development branch (target for PRs)
- `feature/*` - New features
- `fix/*` - Bug fixes
- `docs/*` - Documentation improvements

### Making Changes

1. **Create feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following component guidelines below

3. **Test thoroughly:**
   - Test locally with `cc --plugin-dir .`
   - Verify skills load correctly
   - Test commands execute properly
   - Check agents trigger appropriately

4. **Commit with clear messages:**
   ```bash
   git commit -m "feat: Add user authentication skill"
   git commit -m "fix: Correct memory search query bug"
   git commit -m "docs: Update installation instructions"
   ```

5. **Push and create PR:**
   ```bash
   git push origin feature/your-feature-name
   # Then create PR on GitHub targeting 'develop' branch
   ```

---

## Component Guidelines

### Skills (`.github/skills/`)

**Structure:**
```
.github/skills/skill-name/
├── SKILL.md          # Required: Main skill file
├── references/       # Optional: Detailed documentation
├── examples/         # Optional: Working examples
└── scripts/          # Optional: Utility scripts
```

**SKILL.md format:**
```markdown
---
name: skill-name
description: |
  This skill should be used when the user asks to "trigger phrase 1",
  "trigger phrase 2", or describes [scenario]. Use for [purpose].
  Do NOT use for [anti-patterns].
version: 0.1.0
---

# Skill Title

## Purpose
[Clear purpose statement]

## When to Use This Role
✅ USE when: [scenarios]
❌ DO NOT USE when: [anti-patterns]

[Rest of skill content following imperative form]
```

**Guidelines:**
- Use third-person in description ("This skill should be used when...")
- Include specific trigger phrases
- Write body in imperative/infinitive form
- Keep SKILL.md lean (1,500-2,000 words)
- Move detailed content to references/
- Provide working examples in examples/

### Commands (`commands/`)

**Format:**
```markdown
---
name: command-name
description: Brief command description
argument-hint: "[arguments]"
allowed-tools: ["Tool1", "Tool2"]
---

Command instructions FOR Claude (not TO user)...
```

**Guidelines:**
- Write instructions FOR Claude to execute
- Include usage examples
- Document expected behavior
- Specify required tools clearly
- Provide error handling guidance

### Agents (`agents/`)

**Format:**
```markdown
---
name: agent-name
description: Use this agent when [triggers]. Examples: <example>...</example>
model: inherit
color: blue
tools: ["Read", "Write", "Bash"]
---

You are [role description]...

## Core Responsibilities
[List responsibilities]

## Process
[Step-by-step workflow]

[Rest of system prompt]
```

**Guidelines:**
- Include 2-4 detailed `<example>` blocks with `<commentary>`
- Write system prompt in second person ("You are...")
- Define clear responsibilities
- Specify tool restrictions appropriately
- Use consistent color coding:
  - Blue/Cyan: Analysis, review
  - Green: Success-oriented tasks
  - Yellow: Caution, validation
  - Red: Critical, security
  - Magenta: Creative, generation

### Hooks (`hooks/`)

**Configuration:**
```json
{
  "description": "Hook description",
  "hooks": {
    "EventName": [
      {
        "matcher": "Tool|Pattern",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Instruction for Claude...",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

**Guidelines:**
- Prefer `prompt` type over `command` for flexibility
- Use appropriate timeouts (30-45s)
- Include clear system messages
- Test hook execution with `claude --debug`
- Document activation conditions

### MCP Server (`src/`)

**Python code guidelines:**
- Follow PEP 8 style guide
- Use type hints
- Write docstrings for all functions/classes
- Handle errors gracefully
- Use async/await appropriately
- Test with unit tests (future)

---

## Testing

### Manual Testing Checklist

Before submitting PR, test:

- [ ] **Skills load** - Test with trigger phrases
- [ ] **Commands execute** - Run all slash commands
- [ ] **Agents trigger** - Verify autonomous activation
- [ ] **Hooks activate** - Test on appropriate events
- [ ] **MCP tools work** - Verify tool calls succeed
- [ ] **No errors** - Check `claude --debug` output
- [ ] **Documentation updated** - README reflects changes

### Testing Commands

```bash
# Start with debug mode
cc --plugin-dir . --debug

# Test skills
"Help me architect a REST API"

# Test commands
/orchestrate "Add user login"
/memory init "test" "." ""
/memory search "test"

# Test agents (should auto-trigger)
[Make code changes]
[Check quality-validator triggers]
```

---

## Submitting Changes

### Pull Request Process

1. **Update documentation** if needed
2. **Test thoroughly** following checklist above
3. **Write clear PR description:**
   - What changed
   - Why it changed
   - How to test it
4. **Link related issues** if applicable
5. **Ensure CI passes** (future)
6. **Request review** from maintainers

### PR Title Format

Use conventional commits style:

- `feat: Add new skill for API design`
- `fix: Correct memory search ranking bug`
- `docs: Update installation instructions`
- `refactor: Simplify context compaction logic`
- `test: Add unit tests for memory store`
- `chore: Update dependencies`

### PR Description Template

```markdown
## Description
[Clear description of changes]

## Motivation
[Why this change is needed]

## Changes
- [List of changes]
- [Bullet points]

## Testing
- [ ] Tested locally
- [ ] All skills load correctly
- [ ] Commands execute properly
- [ ] Documentation updated

## Screenshots (if applicable)
[Add screenshots showing changes]

## Related Issues
Closes #123
```

---

## Coding Standards

### Python (MCP Server)

```python
# Use type hints
def memory_store(
    project_id: str,
    type: str,
    content: str,
    metadata: Optional[Dict[str, Any]] = None
) -> str:
    """Store a memory item.

    Args:
        project_id: Project identifier
        type: Memory type (decision, implementation, etc.)
        content: Memory content
        metadata: Optional metadata dict

    Returns:
        Memory ID

    Raises:
        ValueError: If project_id not found
    """
    # Implementation...
```

### Markdown (Skills, Commands, Agents)

- Use consistent heading levels
- Include code blocks with language tags
- Provide examples liberally
- Keep line length reasonable (<120 chars)
- Use bullet points for lists
- Include tables for structured data

### JSON (Hooks, Configs)

- Valid JSON syntax (use linter)
- Consistent indentation (2 spaces)
- Meaningful field names
- Include comments via `description` fields

---

## Issue Guidelines

### Bug Reports

Use this template:

```markdown
**Describe the bug**
[Clear, concise description]

**To Reproduce**
Steps to reproduce:
1. ...
2. ...
3. ...

**Expected behavior**
[What you expected to happen]

**Actual behavior**
[What actually happened]

**Environment:**
- OS: [e.g., macOS 14.1]
- Python: [e.g., 3.11.5]
- Claude Code: [e.g., 1.0.0]

**Additional context**
[Any other relevant information]
```

### Feature Requests

Use this template:

```markdown
**Is your feature request related to a problem?**
[Description of problem]

**Describe the solution you'd like**
[Clear description of desired feature]

**Describe alternatives considered**
[Other solutions you've considered]

**Additional context**
[Any other relevant information]
```

---

## Questions?

- **Issues**: [GitHub Issues](https://github.com/xkayo32/agent-memory-orchestrator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/xkayo32/agent-memory-orchestrator/discussions)
- **Email**: kayo.fernandes_dev@outlook.com

Thank you for contributing! 🎉
