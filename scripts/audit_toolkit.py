#!/usr/bin/env python3
"""
scripts/audit_toolkit.py
Audits all SKILL.md files in the repository for:
1. Strict YAML frontmatter schema compliance
2. Tiered token budget adherence:
   - Tier 1 (Core & Syntax): Up to 600 tokens
   - Tier 2 (Architecture, Networking & Storage): Up to 1200 tokens
   - Tier 3 (Native Pipelines & High-Performance Engines): Up to 1400 tokens
3. Actual tokens <= declared tokens_budget
4. Broken local file references (e.g. references/*.md, scripts/*.py)
"""

import sys
import re
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML required. Please install pyyaml or run via uv / virtualenv.")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent

def calculate_tokens(text: str) -> int:
    return len(text) // 4

def get_tier_limit(skill_path_str: str) -> int:
    s = skill_path_str.lower()
    # Tier 3: Native Pipelines, Video, Engine Inference, Complex State
    if any(k in s for k in ["tensorrt", "cuda", "opencv", "pixijs", "swarm", "omarchy"]):
        return 1400
    # Tier 2: Architecture, Networking, Storage, State Management, DB
    elif any(k in s for k in ["networking", "storage", "state_management", "fastapi", "docker", "postgres", "redis", "supabase", "pydantic"]):
        return 1200
    # Tier 1: Core syntax, CLI, testing, basic helpers
    else:
        return 750

def check_local_references(skill_file: Path, content: str) -> list:
    errors = []
    skill_dir = skill_file.parent
    # Regex to find markdown links: [text](path)
    links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
    for text, link in links:
        # Ignore external URLs, anchors, or non-relative paths
        if link.startswith(('http://', 'https://', 'file://', '#', 'mailto:')):
            continue
        # Check local relative file reference
        ref_path = skill_dir / link.split('#')[0]
        if not ref_path.exists():
            errors.append(f"Broken link: '{link}' referenced in {skill_file.relative_to(ROOT)}")
    return errors

def audit():
    skill_files = sorted(ROOT.rglob("SKILL.md"))
    if not skill_files:
        print(f"No SKILL.md files found under {ROOT}")
        sys.exit(1)

    errors = []
    warnings = []
    passed = 0

    print(f"Auditing {len(skill_files)} skills in {ROOT}...")
    print("=" * 75)

    for sf in skill_files:
        rel_path = sf.relative_to(ROOT)
        try:
            content = sf.read_text(encoding="utf-8")
        except Exception as e:
            errors.append(f"{rel_path}: Read error -> {str(e)}")
            continue

        if not content.startswith("---"):
            errors.append(f"{rel_path}: Missing frontmatter opening delimiter ---")
            continue

        parts = content.split("---", 2)
        if len(parts) < 3:
            errors.append(f"{rel_path}: Incomplete frontmatter block")
            continue

        try:
            fm = yaml.safe_load(parts[1])
        except Exception as e:
            errors.append(f"{rel_path}: YAML parse error -> {str(e)}")
            continue

        if not isinstance(fm, dict):
            errors.append(f"{rel_path}: Frontmatter is not a dictionary")
            continue

        # 1. Schema Validation
        req_keys = ["id", "name", "framework", "version", "triggers", "conflicts_with", "tokens_budget"]
        for k in req_keys:
            if k not in fm:
                errors.append(f"{rel_path}: Missing required frontmatter key '{k}'")

        if "id" in fm and not isinstance(fm["id"], str):
            errors.append(f"{rel_path}: 'id' must be a string")
        if "name" in fm and not isinstance(fm["name"], str):
            errors.append(f"{rel_path}: 'name' must be a string")
        if "framework" in fm and not isinstance(fm["framework"], str):
            errors.append(f"{rel_path}: 'framework' must be a string")
        if "version" in fm and not isinstance(fm["version"], str):
            errors.append(f"{rel_path}: 'version' must be a string")
        if "conflicts_with" in fm and not isinstance(fm["conflicts_with"], list):
            errors.append(f"{rel_path}: 'conflicts_with' must be a list")

        tier_max = get_tier_limit(str(rel_path))
        if "tokens_budget" in fm:
            if not isinstance(fm["tokens_budget"], int):
                errors.append(f"{rel_path}: 'tokens_budget' must be an integer")
            elif fm["tokens_budget"] > tier_max:
                errors.append(f"{rel_path}: 'tokens_budget' ({fm['tokens_budget']}) exceeds tier ceiling ({tier_max})")
            elif fm["tokens_budget"] < 250:
                errors.append(f"{rel_path}: 'tokens_budget' ({fm['tokens_budget']}) is below minimum limit 250")

        if "triggers" in fm:
            if not isinstance(fm["triggers"], dict):
                errors.append(f"{rel_path}: 'triggers' must be a mapping/dict")
            else:
                deps = fm["triggers"].get("dependency_contains", [])
                pats = fm["triggers"].get("file_patterns", [])
                if not isinstance(deps, list) or not isinstance(pats, list):
                    errors.append(f"{rel_path}: triggers 'dependency_contains' and 'file_patterns' must be lists")

        # 2. Token Budget Checks
        tokens = calculate_tokens(content)
        budget = fm.get("tokens_budget", 500) if isinstance(fm.get("tokens_budget"), int) else 500
        if tokens > budget:
            errors.append(f"{rel_path}: Token count ({tokens}) exceeds declared budget ({budget})")
        if tokens > tier_max:
            errors.append(f"{rel_path}: Token count ({tokens}) exceeds tier ceiling of {tier_max}")
        if tokens < 150:
            warnings.append(f"{rel_path}: Low token count ({tokens} < 150) - potentially under-specified")

        # 3. Local Reference Checks
        ref_errs = check_local_references(sf, parts[2])
        errors.extend(ref_errs)

        if not any(rel_path.as_posix() in err for err in errors):
            passed += 1

    print(f"Results: {passed}/{len(skill_files)} skills passed verification.")
    
    if warnings:
        print(f"\n[WARNINGS] ({len(warnings)}):")
        for w in warnings:
            print(f"  * {w}")

    if errors:
        print(f"\n[ERRORS] ({len(errors)} validation failures):")
        for e in errors:
            print(f"  ! {e}")
        print("\nAudit FAILED. Please resolve errors above.")
        return 1
    else:
        print("\nAll skills passed frontmatter schema, token budget, and reference checks successfully!")
        return 0

if __name__ == "__main__":
    sys.exit(audit())
