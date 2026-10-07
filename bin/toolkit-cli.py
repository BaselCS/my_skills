#!/usr/bin/env python3
"""
bin/toolkit-cli.py
Dynamic Skills Manager CLI:
- mount: Detects project stack, resolves conflicts, and symlinks matching skills into .agent/skills/
- unmount: Cleans up mounted skill symlinks from .agent/skills/
- list: Prints formatted catalog of skills
- audit: Runs standalone repository audit
"""

import sys
import os
import argparse
import subprocess
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML required. Run via: uv run --with pyyaml python bin/toolkit-cli.py ...")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent

def load_all_skills():
    skills = {}
    for sf in ROOT.rglob("SKILL.md"):
        # Ignore skills mounted in target projects if any
        if ".agent" in sf.parts:
            continue
        try:
            content = sf.read_text(encoding="utf-8")
            parts = content.split("---", 2)
            if len(parts) >= 3:
                fm = yaml.safe_load(parts[1]) or {}
                skill_id = fm.get("id", sf.parent.name)
                skills[skill_id] = {
                    "id": skill_id,
                    "name": fm.get("name", skill_id),
                    "framework": fm.get("framework", "general"),
                    "version": fm.get("version", "1.0.0"),
                    "triggers": fm.get("triggers", {}),
                    "conflicts_with": fm.get("conflicts_with", []),
                    "tokens_budget": fm.get("tokens_budget", 500),
                    "token_count": len(content) // 4,
                    "path": sf.parent,
                    "file_path": sf,
                }
        except Exception:
            continue
    return skills

def detect_project_stack(target_dir: Path):
    detected_deps = set()
    manifests = []

    # 1. Flutter / Dart
    pubspec = target_dir / "pubspec.yaml"
    if pubspec.exists():
        manifests.append("pubspec.yaml")
        detected_deps.add("flutter")
        detected_deps.add("dart")
        try:
            pdata = yaml.safe_load(pubspec.read_text(encoding="utf-8")) or {}
            for sec in ["dependencies", "dev_dependencies"]:
                deps = pdata.get(sec, {})
                if isinstance(deps, dict):
                    for d in deps.keys():
                        detected_deps.add(d.lower())
        except Exception:
            pass

    # 2. Python
    pyproject = target_dir / "pyproject.toml"
    if pyproject.exists():
        manifests.append("pyproject.toml")
        detected_deps.add("python")
        txt = pyproject.read_text(encoding="utf-8").lower()
        for kw in ["fastapi", "pydantic", "logfire", "ultralytics", "tensorrt", "opencv", "torch", "iris"]:
            if kw in txt:
                detected_deps.add(kw)

    reqs = target_dir / "requirements.txt"
    if reqs.exists():
        manifests.append("requirements.txt")
        detected_deps.add("python")
        txt = reqs.read_text(encoding="utf-8").lower()
        for line in txt.splitlines():
            pkg = line.split("==")[0].split(">=")[0].split("<=")[0].strip()
            if pkg:
                detected_deps.add(pkg)

    # 3. Node / Web
    pkg_json = target_dir / "package.json"
    if pkg_json.exists():
        manifests.append("package.json")
        detected_deps.add("web")
        txt = pkg_json.read_text(encoding="utf-8").lower()
        for kw in ["pixi.js", "xstate", "tailwindcss", "react", "next", "vue"]:
            if kw in txt:
                detected_deps.add(kw)

    html_files = list(target_dir.glob("*.html"))
    if html_files:
        manifests.append(html_files[0].name)
        detected_deps.add("web")
        for hf in html_files:
            try:
                htxt = hf.read_text(encoding="utf-8", errors="ignore").lower()
                if "dir=" in htxt or "arabic" in htxt or "rtl" in htxt:
                    detected_deps.add("arabic")
                    detected_deps.add("rtl")
                    break
            except Exception:
                pass

    # 4. Databases & Infra
    docker_comp = target_dir / "docker-compose.yml"
    if docker_comp.exists() or (target_dir / "docker-compose.yaml").exists():
        manifests.append("docker-compose.yml")
        f = docker_comp if docker_comp.exists() else target_dir / "docker-compose.yaml"
        txt = f.read_text(encoding="utf-8").lower()
        if "redis" in txt:
            detected_deps.add("redis")
        if "postgres" in txt or "postgresql" in txt:
            detected_deps.add("postgres")
        if "supabase" in txt:
            detected_deps.add("supabase")

    return detected_deps, manifests

def match_skills(skills, detected_deps, target_dir):
    matched = {}
    for sid, sdata in skills.items():
        triggers = sdata.get("triggers", {})
        dep_triggers = triggers.get("dependency_contains", [])
        pat_triggers = triggers.get("file_patterns", [])

        # Match by dependency
        dep_matched = any(dt.lower() in detected_deps for dt in dep_triggers)

        # Match by file pattern if needed
        pat_matched = False
        if pat_triggers and not dep_matched:
            for pat in pat_triggers:
                if pat not in ["**/*", "**/*.dart", "**/*.py", "**/*.sql", "**/*.ts", "**/*.tsx", "**/*.js"]:
                    if list(target_dir.glob(pat)):
                        pat_matched = True
                        break

        if dep_matched or pat_matched:
            matched[sid] = sdata
    return matched

def resolve_conflicts(matched, detected_deps, prefer=None):
    resolved = dict(matched)
    to_remove = set()

    for sid, sdata in matched.items():
        if sid in to_remove:
            continue
        conflicts = sdata.get("conflicts_with", [])
        for cid in conflicts:
            if cid in matched and cid not in to_remove:
                # Conflict detected!
                if prefer:
                    if prefer == sid:
                        to_remove.add(cid)
                    elif prefer == cid:
                        to_remove.add(sid)
                    else:
                        raise ValueError(f"Conflict between '{sid}' and '{cid}'. --prefer={prefer} does not resolve this conflict.")
                else:
                    # Check which one has explicit dependency in manifest
                    s_dep = any(d in detected_deps for d in sdata.get("triggers", {}).get("dependency_contains", []))
                    c_data = matched.get(cid, {})
                    c_dep = any(d in detected_deps for d in c_data.get("triggers", {}).get("dependency_contains", []))

                    if s_dep and not c_dep:
                        to_remove.add(cid)
                    elif c_dep and not s_dep:
                        to_remove.add(sid)
                    else:
                        raise ValueError(
                            f"Ambiguous conflict detected between '{sid}' and '{cid}'.\n"
                            f"Both match the detected stack. Please specify --prefer={sid} or --prefer={cid}"
                        )

    for r in to_remove:
        resolved.pop(r, None)

    return resolved

def cmd_mount(args):
    target_dir = Path(args.target_project_path).resolve()
    if not target_dir.exists():
        print(f"Error: Target directory does not exist: {target_dir}")
        sys.exit(1)

    print(f"🔍 Analyzing target project: {target_dir}")
    detected_deps, manifests = detect_project_stack(target_dir)
    print(f"📄 Manifests found: {', '.join(manifests) if manifests else 'None'}")
    print(f"📦 Detected dependencies/tags: {', '.join(sorted(detected_deps)) if detected_deps else 'None'}")

    skills = load_all_skills()
    if getattr(args, "skills", None):
        requested = [s.strip() for s in args.skills.split(",") if s.strip()]
        matched = {}
        for req in requested:
            if req in skills:
                matched[req] = skills[req]
            else:
                print(f"⚠️ Warning: Skill '{req}' not found in catalog.")
        print(f"🎯 Explicitly selected {len(matched)} skills.")
    else:
        matched = match_skills(skills, detected_deps, target_dir)
        print(f"🎯 Matched {len(matched)} skills based on project profile.")

    try:
        resolved = resolve_conflicts(matched, detected_deps, prefer=args.prefer)
    except ValueError as e:
        print(f"\n❌ Conflict Resolution Error:\n{str(e)}")
        sys.exit(1)

    # Symlink injection
    agent_skills_dir = target_dir / ".agent" / "skills"
    agent_skills_dir.mkdir(parents=True, exist_ok=True)

    # Clean dangling symlinks
    for item in agent_skills_dir.iterdir():
        if item.is_symlink():
            if not item.exists():
                item.unlink()
            elif item.name in skills and item.name not in resolved:
                item.unlink()

    # Create symlinks
    mounted_list = []
    total_tokens = 0
    for sid, sdata in sorted(resolved.items()):
        dest_link = agent_skills_dir / sid
        if dest_link.exists() or dest_link.is_symlink():
            dest_link.unlink()
        dest_link.symlink_to(sdata["path"], target_is_directory=True)
        mounted_list.append(sdata)
        total_tokens += sdata["token_count"]

    # Generate ACTIVE_SKILLS.md
    index_file = agent_skills_dir / "ACTIVE_SKILLS.md"
    rows = []
    for s in mounted_list:
        rows.append(f"| `{s['id']}` | {s['name']} | `{s['framework']}` | {s['token_count']} | {s['tokens_budget']} |")

    index_content = f"""# Active Mounted Skills

Automatically generated by `toolkit-cli` for project `{target_dir.name}`.
Total Mounted Skills: **{len(mounted_list)}** | Total Token Budget: **~{total_tokens} tokens**

| Skill ID | Name | Framework | Actual Tokens | Budget |
|---|---|---|---|---|
""" + "\n".join(rows) + "\n"

    index_file.write_text(index_content, encoding="utf-8")
    print(f"✅ Successfully mounted {len(mounted_list)} skills into {agent_skills_dir}")
    print(f"📑 Generated active skills manifest at {index_file}")

def cmd_unmount(args):
    target_dir = Path(args.target_project_path).resolve()
    agent_skills_dir = target_dir / ".agent" / "skills"
    if not agent_skills_dir.exists():
        print(f"No .agent/skills found at {target_dir}")
        return

    removed = 0
    for item in agent_skills_dir.iterdir():
        if item.is_symlink():
            item.unlink()
            removed += 1

    active_md = agent_skills_dir / "ACTIVE_SKILLS.md"
    if active_md.exists():
        active_md.unlink()

    print(f"🧹 Unmounted {removed} skill symlinks and removed ACTIVE_SKILLS.md from {agent_skills_dir}")

def cmd_list(args):
    skills = load_all_skills()
    if args.framework:
        skills = {sid: s for sid, s in skills.items() if s["framework"].lower() == args.framework.lower()}

    print(f"\n{'ID':<40} {'Framework':<12} {'Budget':<8} {'Tokens':<8} {'Triggers'}")
    print("=" * 95)
    for sid, s in sorted(skills.items()):
        triggers_str = ",".join(s["triggers"].get("dependency_contains", []))[:30]
        print(f"{s['id']:<40} {s['framework']:<12} {s['tokens_budget']:<8} {s['token_count']:<8} {triggers_str}")
    print("=" * 95)
    print(f"Total: {len(skills)} skills\n")

def cmd_audit(args):
    audit_script = ROOT / "scripts" / "audit_toolkit.py"
    if not audit_script.exists():
        print(f"Error: Audit script not found at {audit_script}")
        sys.exit(1)
    res = subprocess.run([sys.executable, str(audit_script)])
    sys.exit(res.returncode)

def main():
    parser = argparse.ArgumentParser(description="Dynamic Agent Skills Manager CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # mount
    p_mount = subparsers.add_parser("mount", help="Mount matching skills into target project")
    p_mount.add_argument("target_project_path", help="Path to target project")
    p_mount.add_argument("--prefer", help="Preferred skill ID in case of conflict", default=None)
    p_mount.add_argument("--skills", help="Comma-separated list of explicit skill IDs to mount", default=None)
    p_mount.set_defaults(func=cmd_mount)

    # unmount
    p_unmount = subparsers.add_parser("unmount", help="Unmount skills from target project")
    p_unmount.add_argument("target_project_path", help="Path to target project")
    p_unmount.set_defaults(func=cmd_unmount)

    # list
    p_list = subparsers.add_parser("list", help="List available skills")
    p_list.add_argument("--framework", help="Filter by framework", default=None)
    p_list.set_defaults(func=cmd_list)

    # audit
    p_audit = subparsers.add_parser("audit", help="Run repository audit")
    p_audit.set_defaults(func=cmd_audit)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
