"""Persist every company stream packet to SQLite (server keeps only 32 ticks).

Run: python3 ops/ingestor.py   (loops forever, exponential backoff on errors)
"""
from __future__ import annotations

import json
import sqlite3
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ops.client import ApiError, get  # noqa: E402

DB = Path(__file__).resolve().parent.parent / "data" / "telemetry.sqlite"


def open_db() -> sqlite3.Connection:
    DB.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS packets(
        epoch TEXT, seq INTEGER, tick INTEGER, kind TEXT, data TEXT,
        PRIMARY KEY(epoch, seq))""")
    conn.execute("""CREATE TABLE IF NOT EXISTS snapshots(
        tick INTEGER PRIMARY KEY, cash REAL, nev REAL, raw TEXT)""")
    conn.execute("CREATE TABLE IF NOT EXISTS gaps(at REAL, note TEXT)")
    return conn


def cursor_of(conn: sqlite3.Connection, epoch: str) -> int:
    row = conn.execute("SELECT MAX(seq) FROM packets WHERE epoch=?", (epoch,)).fetchone()
    return row[0] or 0


def poll_once(conn: sqlite3.Connection, state: dict) -> int:
    after = state.get("cursor", 0)
    page = get(f"/v1/company/stream?after_seq={after}&limit=1000")
    epoch = str(page.get("stream_epoch", "0"))
    if state.get("epoch") not in (None, epoch) or page.get("latest_seq", 0) < after:
        conn.execute("INSERT INTO gaps VALUES(?,?)", (time.time(), f"epoch reset -> {epoch}"))
        state["cursor"] = 0
    state["epoch"] = epoch
    if page.get("buffer_evicted_before_seq"):
        conn.execute("INSERT INTO gaps VALUES(?,?)",
                     (time.time(), f"evicted before {page['buffer_evicted_before_seq']}"))
    packets = page.get("packets", [])
    conn.executemany("INSERT OR IGNORE INTO packets VALUES(?,?,?,?,?)", [
        (epoch, p["seq"], p.get("tick"), p.get("kind"), json.dumps(p.get("data")))
        for p in packets])
    if packets:
        state["cursor"] = max(p["seq"] for p in packets)
    conn.commit()
    return len(packets)


def snapshot(conn: sqlite3.Connection) -> None:
    who = get("/v1/company/whoami")
    conn.execute("INSERT OR REPLACE INTO snapshots VALUES(?,?,?,?)",
                 (who.get("tick"), who.get("cash_usd"), who.get("net_economic_value"),
                  json.dumps(who)))
    conn.commit()


def main() -> None:
    conn = open_db()
    state: dict = {"cursor": 0}
    backoff, loops = 0.5, 0
    while True:
        try:
            n = poll_once(conn, state)
            if loops % 10 == 0:
                snapshot(conn)
            loops += 1
            backoff = 0.5
            time.sleep(2.0 if n < 1000 else 0.1)
        except (ApiError, OSError, ValueError) as err:
            conn.execute("INSERT INTO gaps VALUES(?,?)", (time.time(), f"error: {err}"[:500]))
            conn.commit()
            time.sleep(backoff)
            backoff = min(5.0, backoff * 2)


if __name__ == "__main__":
    main()
