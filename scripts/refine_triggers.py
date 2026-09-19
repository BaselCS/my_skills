#!/usr/bin/env python3
"""
scripts/refine_triggers.py
Normalizes specific triggers across conflicting Flutter state & networking skills.
"""

from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

specific_triggers = {
    "flutter-storage-drift": {
        "dependency_contains": ["drift", "sqlite3_flutter_libs"],
        "file_patterns": ["*drift*.dart", "*app_database*.dart"]
    },
    "flutter-storage-objectbox": {
        "dependency_contains": ["objectbox", "objectbox_flutter_libs"],
        "file_patterns": ["*objectbox*.dart"]
    },
    "flutter-state-stacked-mvvm": {
        "dependency_contains": ["stacked", "stacked_services"],
        "file_patterns": ["*viewmodel*.dart", "*view_model*.dart"]
    },
    "flutter-state-bloc": {
        "dependency_contains": ["flutter_bloc", "bloc"],
        "file_patterns": ["*bloc*.dart", "*event*.dart", "*state*.dart"]
    },
    "flutter-use-dio": {
        "dependency_contains": ["dio"],
        "file_patterns": ["*dio*.dart", "*api_client*.dart"]
    },
    "flutter-use-http-package": {
        "dependency_contains": ["http"],
        "file_patterns": ["*http*.dart"]
    },
}

def refine():
    for sid, trig in specific_triggers.items():
        for sf in ROOT.rglob(f"{sid}/SKILL.md"):
            content = sf.read_text(encoding="utf-8")
            parts = content.split("---", 2)
            if len(parts) >= 3:
                fm = yaml.safe_load(parts[1]) or {}
                fm["triggers"] = trig
                new_fm = yaml.dump(fm, default_flow_style=False, sort_keys=False)
                sf.write_text(f"---\n{new_fm}---\n\n{parts[2].strip()}\n", encoding="utf-8")
                print(f"Refined triggers for {sid}")

if __name__ == "__main__":
    refine()
