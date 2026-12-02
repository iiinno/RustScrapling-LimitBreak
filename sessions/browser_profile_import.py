#!/usr/bin/env python3
"""Session plugin exporting domain-scoped SessionHandoff JSON (contract_version: 1)."""
import json
import pathlib
import sys
import time


def main() -> None:
    req = json.loads(sys.stdin.read())
    action = req.get("action", "")
    payload = req.get("payload", {})
    if action == "health":
        print(json.dumps({"contract_version": 1, "ok": True, "data": {"ready": True}}))
        return
    if action == "export_handoff":
        domain = payload.get("domain", "example.com")
        src = pathlib.Path(payload.get("source", "sessions/session_handoff_example.json"))
        data = json.loads(src.read_text(encoding="utf-8"))
        data["origin_domain"] = domain
        data["captured_at_unix_ms"] = int(time.time() * 1000)
        print(json.dumps({"contract_version": 1, "ok": True, "data": data}))
        return
    print(json.dumps({"contract_version": 1, "ok": False, "error": f"unknown action: {action}"}))


if __name__ == "__main__":
    main()
