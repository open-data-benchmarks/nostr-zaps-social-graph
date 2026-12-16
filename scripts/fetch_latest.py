#!/usr/bin/env python3
"""Fetch today's live incremental snapshot and save alongside historical Parquet files.

Sign up for a free starter API key at: https://everyinfra.com/?ref=g3-gh-nostr-d&utm_source=github&utm_medium=dataset&utm_campaign=nostr-zaps-social-graph
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

API_KEY = os.environ.get("EVERYINFRA_API_KEY", "").strip()
API_URL = "https://api.everyinfra.com/api/v1/social"


def main() -> None:
    if not API_KEY:
        print(
            "Set EVERYINFRA_API_KEY first. Get a free starter key at:\n"
            "  https://everyinfra.com/?ref=g3-gh-nostr-d&utm_source=github&utm_medium=dataset&utm_campaign=nostr-zaps-social-graph",
            file=sys.stderr,
        )
        sys.exit(1)

    payload = {
        "platform": "twitter",
        "action": "search",
        "params": {
    "keyword": "nostr zaps",
    "limit": 20
},
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    today = dt.date.today().isoformat()
    out_dir = Path("data/live_snapshots")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{today}.json"
    out_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved live snapshot -> {out_file}")


if __name__ == "__main__":
    main()
