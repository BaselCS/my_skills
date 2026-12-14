---
id: token-economizer
name: Token Economizer
framework: general
version: 1.0.0
description: Cost-control and token optimization skill based on Microsoft TokenEconomizer. Applies repository-level micro-skills caching, tool pruning, and failure-loop intervention.
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 680
---

# Token Economizer

Token cost-control and context optimization protocol based on Microsoft TokenEconomizer (https://github.com/microsoft/TokenEconomizer). Prevents runaway token consumption, suppresses unused context, and preserves repository environment knowledge across agent sessions.

## Core Mechanisms

### 1. Repository Micro-Skills (Repo-Level Memory)
- Extract environment quirks, non-standard CLI flags, build commands, and test runners discovered during the session.
- Store per-repo facts locally in `.tokeneconomizer/micro_skills.json` or `.agent/skills/`.
- In subsequent sessions, load cached facts immediately to eliminate exploratory trial-and-error commands.
- Never pollute global agent memory with project-specific test/build commands.

### 2. Active Tool Pruning
- Monitor tool schema overhead in the session context.
- When an agent framework exposes extensive tool catalogs, suppress or prune schemas for tools that remain unused for consecutive turns.
- Keep tool responses lean: avoid requesting raw dumps of files/logs when surgical slices (line ranges, greps) suffice.

### 3. Failure-Loop Intervention
- Detect repetitive test-and-edit cycles: if the same command/test fails >= 3 consecutive turns with the same error profile, intervene.
- Abort automatic retry loops immediately.
- Summarize failure state, step back to analyze root assumptions, or prompt the developer instead of burning token budget in blind loops.

## Installation & CLI Setup

To install Microsoft TokenEconomizer standalone tool or plugin:

```bash
# Clone and install locally via uv
git clone https://github.com/microsoft/TokenEconomizer.git ~/.local/share/TokenEconomizer
cd ~/.local/share/TokenEconomizer && uv pip install .
```

## Operational Rules

1. **Keep State Local**: Place learned repository profiles inside `<repo_root>/.tokeneconomizer/`.
2. **Compress Output**: Report findings in caveman/dense bullet format; avoid discursive recaps.
3. **Loop Breaker**: Cap repetitive self-correction loops at 3 attempts maximum.
