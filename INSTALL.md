# Installation Guide

Complete installation instructions for Agent Memory & Task Orchestrator plugin.

---

## Quick Install (Recommended)

### For Python 3.8-3.11 (Full Features)

```bash
# Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# Install all dependencies
pip install -r requirements.txt
pip install -r requirements-vector.txt

# Test
cd ..
cc --plugin-dir ./agent-memory-orchestrator
```

### For Python 3.12+ (Basic Features)

```bash
# Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# Install base dependencies only (no vector search)
pip install -r requirements.txt

# Test
cd ..
cc --plugin-dir ./agent-memory-orchestrator
```

---

## Detailed Installation by Platform

### Windows

#### Prerequisites

1. **Python 3.8-3.11** (3.12+ not fully supported yet)
   - Download: https://www.python.org/downloads/
   - ✅ Check "Add Python to PATH" during installation

2. **Claude Code**
   - Install from: https://claude.ai/code

3. **Visual C++ Build Tools** (for ChromaDB compilation)
   - Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Install "Desktop development with C++" workload

#### Installation Steps

```powershell
# 1. Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# 2. Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate

# 3. Upgrade pip
python -m pip install --upgrade pip setuptools wheel

# 4. Install base dependencies
pip install -r requirements.txt

# 5. Install vector search (optional, may fail on Python 3.12+)
pip install -r requirements-vector.txt

# 6. Test installation
cd ..
cc --plugin-dir .\agent-memory-orchestrator
```

#### Common Windows Issues

**Issue**: `error: Microsoft Visual C++ 14.0 or greater is required`

**Fix**: Install Visual C++ Build Tools (see Prerequisites above)

**Issue**: `onnxruntime` not available for Python 3.14

**Fix**: Use Python 3.11 or skip vector search:
```powershell
# Skip requirements-vector.txt
pip install -r requirements.txt  # Only this
```

---

### macOS

#### Prerequisites

1. **Python 3.8-3.11**
   ```bash
   # Using Homebrew
   brew install python@3.11

   # Verify version
   python3.11 --version
   ```

2. **Claude Code**
   - Install from: https://claude.ai/code

3. **Xcode Command Line Tools**
   ```bash
   xcode-select --install
   ```

#### Installation Steps

```bash
# 1. Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# 2. Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install -r requirements-vector.txt

# 4. Test
cd ..
cc --plugin-dir ./agent-memory-orchestrator
```

---

### Linux (Ubuntu/Debian)

#### Prerequisites

```bash
# Update system
sudo apt update

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3.11-dev

# Install build dependencies
sudo apt install build-essential git
```

#### Installation Steps

```bash
# 1. Clone repository
git clone https://github.com/xkayo32/agent-memory-orchestrator.git
cd agent-memory-orchestrator

# 2. Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install -r requirements-vector.txt

# 4. Test
cd ..
cc --plugin-dir ./agent-memory-orchestrator
```

---

## Installation Modes

### Mode 1: Full Installation (Semantic Search)

**Requirements**: Python 3.8-3.11

**Features**:
- ✅ Semantic memory search (vector embeddings)
- ✅ Intelligent context retrieval
- ✅ All MCP tools available

**Install**:
```bash
pip install -r requirements.txt
pip install -r requirements-vector.txt
```

### Mode 2: Basic Installation (Keyword Search)

**Requirements**: Python 3.8+

**Features**:
- ✅ Keyword-based memory search (SQLite LIKE)
- ✅ Task orchestration
- ✅ Git integration
- ❌ No semantic similarity search

**Install**:
```bash
pip install -r requirements.txt
# Skip requirements-vector.txt
```

### Mode 3: Development Installation

**Requirements**: Python 3.8-3.11

**Features**:
- ✅ All Mode 1 features
- ✅ Testing frameworks (pytest)
- ✅ Code quality tools (black, ruff, mypy)
- ✅ Documentation tools (mkdocs)

**Install**:
```bash
pip install -r requirements.txt
pip install -r requirements-vector.txt
pip install -r requirements-dev.txt
```

---

## Verification

After installation, verify everything works:

### 1. Check Python Version

```bash
python --version
# Should be 3.8-3.11 for full features
```

### 2. Test MCP Server

```bash
cd agent-memory-orchestrator
python src/server.py
# Should not show errors
```

### 3. Test Plugin in Claude Code

```bash
cc --plugin-dir ./agent-memory-orchestrator

# In Claude Code, run:
/help
# Should show: /orchestrate, /memory, /verify

/mcp
# Should show: agent-memory server with tools
```

### 4. Test Memory Storage

```bash
# In Claude Code:
/memory init "test" "." ""
/memory store decision "Test" "Testing installation"
/memory search "test"
# Should return stored memory
```

---

## Troubleshooting

### ChromaDB Won't Install

**Symptoms**:
- `Building wheel for chromadb failed`
- `onnxruntime not available`
- Dependency conflict errors

**Solutions**:

1. **Use Python 3.11** (most reliable):
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   pip install -r requirements-vector.txt
   ```

2. **Install build tools** (Windows):
   - Visual C++ Build Tools
   - https://visualstudio.microsoft.com/visual-cpp-build-tools/

3. **Skip vector search** (always works):
   ```bash
   pip install -r requirements.txt
   # Don't install requirements-vector.txt
   ```

### MCP Server Not Starting

**Check**:
```bash
# 1. Verify .mcp.json exists
cat .mcp.json

# 2. Test server manually
python src/server.py

# 3. Check logs
cc --plugin-dir . --debug
```

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'mcp'`

**Fix**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

---

## Uninstallation

### Remove Plugin

```bash
# If installed globally
rm -rf ~/.claude/plugins/agent-memory-orchestrator

# If installed to project
rm -rf .claude-plugin/agent-memory-orchestrator
```

### Clean Up Memory Data

```bash
# Remove project memory (be careful!)
rm -rf .claude/agent-memory/
```

---

## Next Steps

After successful installation:

1. **Read the README**: [README.md](README.md)
2. **Initialize a project**: `/memory init "project-name" "path" "git-url"`
3. **Try orchestration**: `/orchestrate Add user authentication`
4. **Explore skills**: Ask questions to trigger architect, implementer, etc.

---

## Support

Having issues? Check:

- **README Troubleshooting**: [README.md#troubleshooting](README.md#troubleshooting)
- **GitHub Issues**: https://github.com/xkayo32/agent-memory-orchestrator/issues
- **Email**: kayo.fernandes_dev@outlook.com
