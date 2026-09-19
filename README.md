# 🚀 AI Agent Skills Toolkit

A production-grade, standardized repository for managing, auditing, and dynamically mounting AI agent skills across diverse development environments (Flutter, Dart, Python, Computer Vision, Web, Databases, and Swarms).

---

## 📑 Table of Contents
1. [Overview & Purpose](#-overview--purpose)
2. [Directory Architecture](#-directory-architecture)
3. [Dynamic Skills Manager (`toolkit-cli`)](#-dynamic-skills-manager-toolkit-cli)
4. [Step-by-Step: Adding a New Skill](#-step-by-step-adding-a-new-skill)
5. [Mandatory YAML Frontmatter Schema](#-mandatory-yaml-frontmatter-schema)
6. [Tiered Token Budgeting System](#-tiered-token-budgeting-system)
7. [Automated Git Pre-Commit Hook](#-automated-git-pre-commit-hook)
8. [Practical Usage Examples](#-practical-usage-examples)
9. [Reference Documentation](#-reference-documentation)

---

## 🎯 Overview & Purpose

This repository houses **117+ modular, production-ready AI Agent Skills**. Each skill is packaged as an atomic instruction unit (`SKILL.md`) with deterministic YAML triggers, explicit package conflicts, and enforced token budgets to prevent LLM context-window exhaustion while maximizing reasoning accuracy.

---

## 📂 Directory Architecture

```text
my_skills/
├── bin/
│   └── toolkit-cli.py                  # Core CLI tool to mount/unmount/list/audit skills
├── databases/                          # Database engines & infrastructure
│   ├── postgres/                       # PostgreSQL query optimization & indexing
│   ├── redis/                          # Redis cache, semantic vector search, clustering
│   └── supabase/                       # Supabase Auth, RLS security policies, Edge Functions
├── frameworks/                         # Framework & language specific skills
│   ├── dart/                           # Dart 3 records, pattern matching, FFI, testing
│   ├── flutter/                        # Flutter state (BLoC/Stacked), storage (Drift), Dio networking
│   ├── gemini_ai/                      # Gemini interactions API, Live WebSockets, Omni Flash
│   ├── python/                         # Python FastAPI, PydanticAI, Logfire, Computer Vision (TensorRT/OpenCV)
│   └── web/                            # Web frontend: PixiJS, UI/UX Pro Max, XState
├── global/                             # Shared agent capabilities
│   ├── agents_swarm/                   # Swarm orchestration, topologies, consensus
│   ├── cognitive_memory/               # Agent memory stores, vector search, episodic retention
│   ├── localization/                   # Arabic RTL layout, typography, bidirectional text
│   ├── quality_and_dev/                # Verification, crash diagnosis, pair programming, UI widgets
│   ├── token_efficiency/               # Token reduction suite (Caveman compress, review, commit)
│   └── workflows/git/                  # Automated GitHub workflows, PR review, release management
├── scripts/                            # Validation & automation tools
│   ├── audit_toolkit.py                # Standalone schema and token budget verification engine
│   └── install_hooks.sh                # Pre-commit hook installer
├── AI_AGENT_SKILLS.md                  # Comprehensive skills catalog & trigger matrix (English)
├── skibme.md                           # الدليل المرجعي الكامل والشامل باللغة العربية
└── README.md                           # Main documentation (English)
```

---

## 🛠️ Dynamic Skills Manager (`toolkit-cli`)

The `bin/toolkit-cli.py` utility dynamically inspects any target codebase, detects its technology stack, resolves package conflicts, and symlinks matching skills into `.agent/skills/`.

### 1. Mount Skills into a Target Project (`mount`)
Inspects project manifests (`pubspec.yaml`, `pyproject.toml`, `package.json`, `requirements.txt`, `docker-compose.yml`):
```bash
# Using uv runner (recommended)
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/your_project

# Direct execution
/home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/your_project
```

#### Explicit Conflict Resolution (`--prefer`):
When a target project declares conflicting dependencies (e.g., both `stacked` and `flutter_bloc`):
```bash
uv run --with pyyaml python bin/toolkit-cli.py mount /path/to/project --prefer=flutter-state-bloc
```

### 2. Unmount Skills (`unmount`)
Safely removes all mounted symlinks and the active skills manifest without touching user files:
```bash
uv run --with pyyaml python bin/toolkit-cli.py unmount /path/to/your_project
```

### 3. List All Skills (`list`)
Displays an itemized table of available skills, frameworks, actual token counts, and declared budgets:
```bash
# List all skills
uv run --with pyyaml python bin/toolkit-cli.py list

# Filter by framework
uv run --with pyyaml python bin/toolkit-cli.py list --framework=flutter
uv run --with pyyaml python bin/toolkit-cli.py list --framework=python
```

### 4. Audit Repository (`audit`)
Executes full verification across all skills:
```bash
uv run --with pyyaml python bin/toolkit-cli.py audit
```

---

## ✍️ Step-by-Step: Adding a New Skill

1. **Choose Category Directory:**
   - Flutter skill: `frameworks/flutter/<category>/<skill-id>/SKILL.md`
   - Python skill: `frameworks/python/<category>/<skill-id>/SKILL.md`
   - Global skill: `global/<category>/<skill-id>/SKILL.md`

2. **Create `SKILL.md` with Strict Frontmatter:**
   Ensure the YAML frontmatter adheres to the standard schema below.

3. **Validate Compliance:**
   ```bash
   uv run --with pyyaml python scripts/audit_toolkit.py
   ```

---

## 📋 Mandatory YAML Frontmatter Schema

Every `SKILL.md` must start with this exact block:

```yaml
---
id: "my-skill-id"
name: "Concise Skill Title"
framework: "flutter" # Options: flutter, dart, fastapi, python, redis, postgres, pixijs, web, general
version: "1.0.0"
triggers:
  dependency_contains: ["package_name"]
  file_patterns: ["*pattern*.dart"]
conflicts_with: ["conflicting-skill-id"]
tokens_budget: 650
---
```

### Field Definitions:
- **`id`**: Unique kebab-case identifier matching the parent folder name.
- **`name`**: Clear, descriptive skill title.
- **`framework`**: Framework identifier or `general`.
- **`version`**: Semantic versioning string (`1.0.0`).
- **`triggers`**:
  - `dependency_contains`: List of dependency package names that trigger mounting.
  - `file_patterns`: List of file glob patterns that trigger mounting.
- **`conflicts_with`**: List of skill IDs that cannot be co-mounted simultaneously.
- **`tokens_budget`**: Integer specifying the upper token allowance.

---

## 📊 Tiered Token Budgeting System

To maintain low token latency and prevent context pollution, skills follow a 3-tier ceiling:

| Tier | Maximum Ceiling | Scope |
|---|---|---|
| **Tier 1 (Core & Syntax)** | **750 tokens** | Syntax guides, CLI helpers, testing utilities, formatting |
| **Tier 2 (Architecture & Infra)** | **1200 tokens** | State management (BLoC/Stacked), storage (Drift), networking (Dio), FastAPI Docker |
| **Tier 3 (High-Performance)** | **1400 tokens** | Real-time computer vision (TensorRT/YOLO/CUDA), video pipelines, swarms |

---

## 🔒 Automated Git Pre-Commit Hook

A pre-commit hook guarantees that no invalid, non-compliant, or bloated skills enter the codebase.

### Install Hook:
```bash
bash scripts/install_hooks.sh
```

During every `git commit`, `scripts/audit_toolkit.py` is invoked automatically:
- ✅ **Pass**: Commit is accepted.
- ❌ **Fail**: Commit is rejected with detailed error logs and actionable fixes.

---

## 💡 Practical Usage Examples

### Mounting on a Flutter Project with Dio & Drift:
```bash
cd /home/basel/Work/flutter/wallet
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount .
```
Result: `.agent/skills/` is populated with `flutter-expert`, `flutter-use-dio`, `flutter-storage-drift`, and `dart-proficient`.

### Mounting on an Edge AI Computer Vision Project:
```bash
cd /home/basel/Work/python/FruitBot
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount .
```
Result: Mounts `tensorrt-yolo-inference`, `opencv-video-pipeline`, and `caveman`.
