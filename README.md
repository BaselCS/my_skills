# AI Agent Skills Toolkit

Production-grade automation toolkit to manage, audit, mount, and version-control AI agent skills across Flutter, Python, Web, and Database projects.

---

## 1. Daily Developer & Agent Workflow

### Explore & Audit Skills
```bash
# List all available skills with token counts and declared budgets
python3 bin/toolkit-cli.py list

# Filter skills by framework
python3 bin/toolkit-cli.py list --framework=flutter
python3 bin/toolkit-cli.py list --framework=python
python3 bin/toolkit-cli.py list --framework=web

# Run full repository audit (frontmatter schema, token budgets, reference links)
python3 bin/toolkit-cli.py audit
```

### Dynamic Project Mounting (`mount`)
Navigate to any target project and mount matching skills into `.agent/skills/`:
```bash
cd /path/to/your/project
python3 /home/basel/Work/my_skills/bin/toolkit-cli.py mount .
```

**Automated Pipeline:**
1. Detects project manifests (`pubspec.yaml`, `pyproject.toml`, `package.json`, `requirements.txt`, `docker-compose.yml`).
2. Matches skills via `triggers.dependency_contains` and `triggers.file_patterns`.
3. Resolves package conflicts automatically. If ambiguous, prompts for explicit flag:
   ```bash
   python3 /home/basel/Work/my_skills/bin/toolkit-cli.py mount . --prefer=flutter-state-stacked-mvvm
   ```
4. Injects clean relative/absolute symlinks into `<project>/.agent/skills/<skill-id>`.
5. Generates `<project>/.agent/skills/ACTIVE_SKILLS.md` listing active skills and token footprints.

### Unmounting Skills (`unmount`)
Cleans up mounted symlinks and removes `ACTIVE_SKILLS.md` without affecting custom files:
```bash
cd /path/to/your/project
python3 /home/basel/Work/my_skills/bin/toolkit-cli.py unmount .
```

---

## 2. Git Version Control & Pre-Commit Hook

A native pre-commit hook (`.git/hooks/pre-commit`) blocks commits if any `SKILL.md` has schema errors, exceeds token budgets, or contains broken markdown references.

### Install Hook:
```bash
bash scripts/install_hooks.sh
```

### Standard Commit Routine:
```bash
cd /home/basel/Work/my_skills
git status
git add .
git commit -m "feat(skills): add or update skills"
# Note: scripts/audit_toolkit.py executes automatically on commit
git push origin main
```

---

## 3. Skill Lifecycle Protocol

### A. Adding a New Skill
1. **Create Skill Directory & `SKILL.md`:**
   ```bash
   mkdir -p frameworks/flutter/state_management/flutter-state-riverpod
   touch frameworks/flutter/state_management/flutter-state-riverpod/SKILL.md
   ```

2. **Define Strict YAML Frontmatter:**
   ```yaml
   ---
   id: "flutter-state-riverpod"
   name: "Flutter Riverpod 3 State Management"
   framework: "flutter"
   version: "1.0.0"
   triggers:
     dependency_contains: ["flutter_riverpod", "riverpod_annotation"]
     file_patterns: ["*provider.dart"]
   conflicts_with: ["flutter-state-stacked-mvvm", "flutter-state-bloc"]
   tokens_budget: 1200
   ---
   ```

3. **Adhere to Tier Token Ceilings:**
   - **Tier 1 (Syntax / Lints / Quick Tools):** <= 750 tokens
   - **Tier 2 (Architecture / Storage / Networking / State):** <= 1200 tokens
   - **Tier 3 (Inference Engines / CUDA / Heavy Pipelines):** <= 1400 tokens

4. **Verify & Test Locally:**
   ```bash
   python3 bin/toolkit-cli.py audit
   ```

5. **Commit:**
   ```bash
   git add frameworks/flutter/state_management/flutter-state-riverpod/
   git commit -m "feat(flutter): add riverpod 3 state management skill"
   ```

### B. Removing a Skill
1. **Delete the Target Skill Folder:**
   ```bash
   rm -rf frameworks/flutter/networking/flutter-use-http-package
   ```

2. **Clean Up References & Conflicts:**
   - Remove the deleted skill ID from any other skill's `conflicts_with` array (e.g., in `flutter-use-dio`).
   - Remove any relative markdown links referencing the deleted directory.

3. **Verify with Audit:**
   ```bash
   python3 bin/toolkit-cli.py audit  # Must return 0 errors
   ```

4. **Commit:**
   ```bash
   git add .
   git commit -m "refactor(skills): remove legacy http-package skill"
   ```
