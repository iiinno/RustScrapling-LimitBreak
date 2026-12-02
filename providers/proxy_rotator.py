#!/usr/bin/env python3
"""Success-rate weighted proxy rotator with EWMA scoring (contract_version: 1)."""
import json
import os
import pathlib
import sys
import time

STATE_PATH = pathlib.Path(os.environ.get("LIMITBREAK_PROXY_STATE", "/tmp/limitbreak_proxy_state.json"))


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")


def score_proxy(entry: dict, now: float) -> float:
    if entry.get("cooldown_until", 0) > now:
        return -1.0
    ok = entry.get("ok", 1)
    fail = entry.get("fail", 0)
    ewma_ms = entry.get("ewma_ms", 100.0)
    return (ok / max(1, ok + fail)) - (ewma_ms / 10000.0)


def main() -> None:
    req = json.loads(sys.stdin.read())
    action = req.get("action", "")
    payload = req.get("payload", {})
    state = load_state()
    now = time.time()

    if action == "health":
        print(json.dumps({"contract_version": 1, "ok": True, "data": {"tracked": len(state)}}))
        return
    if action == "select":
        proxies = payload.get("proxies", [])
        if not proxies:
            print(json.dumps({"contract_version": 1, "ok": False, "error": "no proxies provided"}))
            return
        ranked = sorted(proxies, key=lambda p: score_proxy(state.get(p, {}), now), reverse=True)
        print(json.dumps({"contract_version": 1, "ok": True, "data": {"selected": ranked[0], "ranked": ranked}}))
        return
    if action == "report":
        proxy = payload.get("proxy", "")
        success = bool(payload.get("success", False))
        elapsed_ms = float(payload.get("elapsed_ms", 100.0))
        entry = state.get(proxy, {"ok": 0, "fail": 0, "ewma_ms": elapsed_ms, "cooldown_until": 0})
        if success:
            entry["ok"] += 1
            entry["cooldown_until"] = 0
        else:
            entry["fail"] += 1
            if entry["fail"] >= 3:
                entry["cooldown_until"] = now + 60.0
        entry["ewma_ms"] = 0.3 * elapsed_ms + 0.7 * entry["ewma_ms"]
        state[proxy] = entry
        save_state(state)
        print(json.dumps({"contract_version": 1, "ok": True, "data": {"proxy": proxy, "stats": entry}}))
        return
    print(json.dumps({"contract_version": 1, "ok": False, "error": f"unknown action: {action}"}))


if __name__ == "__main__":
    main()
