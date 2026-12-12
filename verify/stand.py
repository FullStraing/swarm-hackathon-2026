"""Run a flight program on the official $2,000 qualification stand and log the result.

Usage: python3 verify/stand.py flight/ascent.py [seed]
Every run (pass or fail) is appended to docs/FAILURES.md / data/stand_runs.jsonl.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ops.client import ApiError, post  # noqa: E402
from verify.vm_loader import lint  # noqa: E402


def run(program: str, seed: int | None = None, azimuth: float = 87.5) -> dict:
    source = Path(program).read_text()
    problems = lint(source)
    if problems:
        raise SystemExit(f"lint failed, not spending $2,000: {problems}")
    body = {"blueprint_id": "bp_starter_lifter_mk1", "phase": "ascent",
            "launch_azimuth_deg": azimuth, "payload_mass_t": 0.0, "script": source}
    if seed is not None:
        body["dispersion_seed"] = seed
    started = time.time()
    try:
        result = post("/v1/company/test-stand/flight", body)
    except ApiError as err:
        result = {"error": str(err)}
    record = {"at": started, "program": program, "seed": seed, "azimuth": azimuth,
              "result": {k: v for k, v in result.items() if k not in ("trace", "playback", "samples")}}
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "stand_runs.jsonl", "a") as fh:
        fh.write(json.dumps(record) + "\n")
    return result


if __name__ == "__main__":
    prog = sys.argv[1]
    seed_arg = int(sys.argv[2]) if len(sys.argv) > 2 else None
    out = run(prog, seed_arg)
    print(json.dumps({k: v for k, v in out.items() if k not in ("trace", "playback", "samples")},
                     indent=1)[:4000])
