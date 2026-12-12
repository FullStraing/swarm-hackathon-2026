"""Minimal Space Race REST client. Token comes from .env, never from code."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_env() -> dict[str, str]:
    env_file = ROOT / ".env"
    if not env_file.exists():
        return {}
    pairs = (line.split("=", 1) for line in env_file.read_text().splitlines() if "=" in line)
    return {k.strip(): v.strip() for k, v in pairs}


_ENV = _load_env()
BASE = os.environ.get("SPACERACE_BASE", _ENV.get("SPACERACE_BASE", "https://space-race.durableintel.com"))
TOKEN = os.environ.get("SPACERACE_API_TOKEN", _ENV.get("SPACERACE_API_TOKEN", ""))


class ApiError(RuntimeError):
    pass


def request(method: str, path: str, body: dict | None = None, timeout: float = 30.0) -> dict:
    if not TOKEN:
        raise ApiError("SPACERACE_API_TOKEN missing: run scripts/set_token.sh")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={
        "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
        "Accept": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")[:2000]
        raise ApiError(f"{method} {path} -> {err.code}: {detail}") from err


def get(path: str) -> dict:
    return request("GET", path)


def post(path: str, body: dict) -> dict:
    return request("POST", path, body)
