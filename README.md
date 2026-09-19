# Agent Skills Toolkit

Dynamic AI Agent Skill repository for Flutter, Python, Web, and Database projects.

## Quick CLI (`bin/toolkit-cli.py`)
```bash
# Mount matching skills into project (.agent/skills/)
python3 bin/toolkit-cli.py mount /path/to/project

# Resolve conflicts manually
python3 bin/toolkit-cli.py mount /path/to/project --prefer=<skill-id>

# Unmount skills
python3 bin/toolkit-cli.py unmount /path/to/project

# List / Filter skills
python3 bin/toolkit-cli.py list [--framework=<name>]

# Audit skills & tokens
python3 scripts/audit_toolkit.py
```

## Directory Structure
- `databases/`: PostgreSQL, Redis, Supabase
- `frameworks/`: Dart, Flutter, Gemini AI, Python (FastAPI/Vision/Pydantic), Web (PixiJS/UI/XState)
- `global/`: Swarms, Memory Store, RTL, Token Efficiency (Caveman), Git Workflows

## New Skill Schema (`SKILL.md`)
```yaml
---
id: "<kebab-case-dir-name>"
name: "<Concise Title>"
framework: "<flutter|dart|fastapi|python|redis|postgres|pixijs|web|general>"
version: "1.0.0"
triggers:
  dependency_contains: ["<pkg>"]
  file_patterns: ["<glob>"]
conflicts_with: ["<conflicting-id>"]
tokens_budget: <300-1400>
---
```

## Token Ceilings
- **Tier 1 (Core & Syntax)**: <= 750 tokens
- **Tier 2 (Architecture, Storage, Networking)**: <= 1200 tokens
- **Tier 3 (High-Perf, Vision, Swarms)**: <= 1400 tokens

## Git Hook
```bash
bash scripts/install_hooks.sh  # Blocks non-compliant commits
```
