#!/usr/bin/env python3
"""Validate all LimitBreak plugin manifests, playbooks, and profiles."""
import json
import pathlib
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
REQUIRED_PLUGIN_KEYS = {"schema_version", "id", "kind", "version", "entry"}
VALID_KINDS = {"provider", "session", "playbook", "transform"}
REQUIRED_PLAYBOOK_KEYS = {"schema_version", "id", "domain_pattern"}

def main() -> int:
    errors = []
    for p in sorted((ROOT / "providers").glob("*.plugin.json")) + sorted((ROOT / "sessions").glob("*.plugin.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            missing = REQUIRED_PLUGIN_KEYS - set(data.keys())
            if missing:
                errors.append(f"{p.relative_to(ROOT)}: missing keys {sorted(missing)}")
            if data.get("schema_version") != 1:
                errors.append(f"{p.relative_to(ROOT)}: schema_version must be 1")
            if data.get("kind") not in VALID_KINDS:
                errors.append(f"{p.relative_to(ROOT)}: invalid kind {data.get('kind')}")
        except Exception as e:
            errors.append(f"{p.relative_to(ROOT)}: {e}")

    for p in sorted((ROOT / "playbooks").glob("*.playbook.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            missing = REQUIRED_PLAYBOOK_KEYS - set(data.keys())
            if missing:
                errors.append(f"{p.relative_to(ROOT)}: missing keys {sorted(missing)}")
            if data.get("schema_version") != 1:
                errors.append(f"{p.relative_to(ROOT)}: schema_version must be 1")
        except Exception as e:
            errors.append(f"{p.relative_to(ROOT)}: {e}")

    for p in sorted((ROOT / "profiles").glob("*.toml")):
        try:
            tomllib.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{p.relative_to(ROOT)}: {e}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("All LimitBreak plugins, playbooks, and profiles verified OK.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
