#!/usr/bin/env python3
"""Search provider adapter for RustXNG / SearXNG JSON endpoint."""
import json
import os
import sys
import urllib.parse
import urllib.request

def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    endpoint = os.environ.get("RUSTXNG_ENDPOINT", "http://127.0.0.1:8080/search")
    if not query:
        print(json.dumps({"results": []}))
        return
    url = f"{endpoint}?q={urllib.parse.quote(query)}&format=json"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    results = [
        {"url": item["url"], "title": item.get("title")}
        for item in data.get("results", [])
        if "url" in item
    ]
    print(json.dumps({"results": results}, ensure_ascii=False))

if __name__ == "__main__":
    main()
