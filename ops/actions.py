"""Queue actions and wait for their action_receipt packets.

Usage: python3 ops/actions.py '<json list of actions>' [idempotency_key]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ops.client import get, post  # noqa: E402


def submit_and_wait(actions: list[dict], key: str | None = None, timeout_s: float = 30.0) -> list[dict]:
    start_seq = get("/v1/company/stream?after_seq=0&limit=1").get("latest_seq", 0)
    body: dict = {"actions": actions}
    if key:
        body["idempotency_key"] = key
    queued = post("/v1/company/actions", body)
    print("queued:", json.dumps(queued))
    receipts: list[dict] = []
    cursor, deadline = start_seq, time.time() + timeout_s
    while time.time() < deadline and len(receipts) < len(actions):
        page = get(f"/v1/company/stream?after_seq={cursor}&limit=200")
        for pkt in page.get("packets", []):
            cursor = max(cursor, pkt["seq"])
            if pkt.get("kind") in ("action_receipt", "command_queued"):
                receipts.append(pkt)
        time.sleep(1.0)
    return receipts


if __name__ == "__main__":
    acts = json.loads(sys.argv[1])
    for r in submit_and_wait(acts, sys.argv[2] if len(sys.argv) > 2 else None):
        print(json.dumps({"tick": r.get("tick"), "kind": r.get("kind"), **(r.get("data") or {})})[:600])
