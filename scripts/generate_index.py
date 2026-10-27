#!/usr/bin/env python3
"""
scripts/generate_index.py
Generates the complete 117-skill table index in AI_AGENT_SKILLS.md.
"""

from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

def generate():
    skills = []
    for sf in sorted(ROOT.rglob("SKILL.md")):
        rel_path = sf.parent.relative_to(ROOT)
        content = sf.read_text(encoding="utf-8")
        parts = content.split("---", 2)
        if len(parts) >= 3:
            fm = yaml.safe_load(parts[1]) or {}
            sid = fm.get("id", sf.parent.name)
            name = fm.get("name", sid)
            fw = fm.get("framework", "general")
            triggers = fm.get("triggers", {})
            deps = ", ".join(triggers.get("dependency_contains", []))
            tokens = len(content) // 4
            budget = fm.get("tokens_budget", 500)
            skills.append({
                "id": sid,
                "name": name,
                "path": rel_path.as_posix(),
                "framework": fw,
                "triggers": deps,
                "tokens": tokens,
                "budget": budget,
            })

    categories = {
        "1. Flutter & Dart Skills": [s for s in skills if s["path"].startswith("frameworks/flutter") or s["path"].startswith("frameworks/dart")],
        "2. Python, FastAPI & Computer Vision": [s for s in skills if s["path"].startswith("frameworks/python")],
        "3. Gemini AI & APIs": [s for s in skills if s["path"].startswith("frameworks/gemini_ai")],
        "4. Databases & Storage (Postgres, Redis, Supabase)": [s for s in skills if s["path"].startswith("databases/")],
        "5. Web, PixiJS & UI/UX Design": [s for s in skills if s["path"].startswith("frameworks/web")],
        "6. Global Swarms, Cognitive Memory, Quality & Git": [s for s in skills if s["path"].startswith("global/")]
    }

    out = [
        f"# AI Agent Skills Master Index (Complete {len(skills)} Skills Catalog)\n",
        f"Master index covering all **{len(skills)} active agent skills** in the repository.",
        "Mount skills into target projects via `python3 bin/toolkit-cli.py mount /path/to/project`.\n"
    ]

    for cat_name, cat_skills in categories.items():
        out.append(f"## {cat_name} ({len(cat_skills)} skills)\n")
        out.append("| Skill ID | Relative Directory | Triggers | Tokens / Budget | Description |")
        out.append("|---|---|---|---|---|")
        for s in cat_skills:
            out.append(f"| `{s['id']}` | `{s['path']}` | `{s['triggers']}` | `{s['tokens']}/{s['budget']}` | {s['name']} |")
        out.append("")

    (ROOT / "AI_AGENT_SKILLS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Generated complete AI_AGENT_SKILLS.md with {len(skills)} skills across 5 categories.")

if __name__ == "__main__":
    generate()
