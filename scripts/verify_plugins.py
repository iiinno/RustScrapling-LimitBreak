#!/usr/bin/env python3
"""Schema AND functional round-trip verifier for RustScrapling-LimitBreak."""
import json
import pathlib
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
REQUIRED_PLUGIN_KEYS = {"contract_version", "id", "kind", "version", "entry"}
VALID_KINDS = {"provider", "session", "playbook", "transform"}
REQUIRED_PLAYBOOK_KEYS = {"contract_version", "id", "domain_pattern"}


def run_plugin(entry: str, req: dict) -> dict:
    proc = subprocess.run(
        entry.split(),
        cwd=ROOT,
        input=json.dumps(req),
        text=True,
        capture_output=True,
        timeout=10,
        check=True,
    )
    return json.loads(proc.stdout)


def main() -> int:
    errors = []
    for p in sorted((ROOT / "providers").glob("*.plugin.json")) + sorted((ROOT / "sessions").glob("*.plugin.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            missing = REQUIRED_PLUGIN_KEYS - set(data.keys())
            if missing:
                errors.append(f"{p.relative_to(ROOT)}: missing keys {sorted(missing)}")
            if data.get("contract_version") != 1:
                errors.append(f"{p.relative_to(ROOT)}: contract_version must be 1")
            if data.get("kind") not in VALID_KINDS:
                errors.append(f"{p.relative_to(ROOT)}: invalid kind {data.get('kind')}")
            # Functional health check on every plugin script
            resp = run_plugin(data["entry"], {"contract_version": 1, "action": "health", "payload": {}})
            if not resp.get("ok"):
                errors.append(f"{p.relative_to(ROOT)}: health check returned ok=false: {resp}")
        except Exception as e:
            errors.append(f"{p.relative_to(ROOT)}: {e}")

    # Additional functional tests
    try:
        r = run_plugin(
            "python3 providers/proxy_rotator.py",
            {"contract_version": 1, "action": "select", "payload": {"proxies": ["http://a:8080", "http://b:8080"]}},
        )
        assert r["ok"] and r["data"]["selected"] in ("http://a:8080", "http://b:8080")
        r2 = run_plugin(
            "python3 providers/rustxng_search.py",
            {"contract_version": 1, "action": "search", "payload": {"query": "rust", "dry_run": True}},
        )
        assert r2["ok"] and r2["data"]["query"] == "rust"
        r3 = run_plugin(
            "python3 sessions/browser_profile_import.py",
            {"contract_version": 1, "action": "export_handoff", "payload": {"domain": "docs.rs"}},
        )
        assert r3["ok"] and r3["data"]["origin_domain"] == "docs.rs"
    except Exception as e:
        errors.append(f"functional round-trip failed: {e}")

    for p in sorted((ROOT / "playbooks").glob("*.playbook.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            missing = REQUIRED_PLAYBOOK_KEYS - set(data.keys())
            if missing:
                errors.append(f"{p.relative_to(ROOT)}: missing keys {sorted(missing)}")
            if data.get("contract_version") != 1:
                errors.append(f"{p.relative_to(ROOT)}: contract_version must be 1")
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
    print("All LimitBreak schemas and functional plugin round-trip checks PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
