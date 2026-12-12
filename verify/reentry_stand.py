"""Run atmospheric_reentry on the official $2,000 stand; log to data/stand_runs.jsonl."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ops.client import ApiError, post  # noqa: E402
from verify.vm_loader import lint  # noqa: E402


def run(bp, program="flight/reentry.py", **kw):
    source = (ROOT / program).read_text()
    problems = lint(source)
    if problems:
        raise SystemExit(f"lint failed: {problems}")
    body = {"blueprint_id": bp, "phase": "atmospheric_reentry", "script": source, **kw}
    try:
        res = post("/v1/company/test-stand/flight", body)
    except ApiError as err:
        res = {"error": str(err)}
    slim = {k: v for k, v in res.items() if k not in ("telemetry", "trace", "playback", "samples")}
    rec = {"at": time.time(), "program": program, "phase": "atmospheric_reentry", "request": {k: v for k, v in body.items() if k != "script"}, "result": slim}
    with open(ROOT / "data" / "stand_runs.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    return res


if __name__ == "__main__":
    kw = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    out = run(sys.argv[1], **kw)
    tel = out.get("telemetry") or []
    print(json.dumps({k: v for k, v in out.items() if k != "telemetry"}, indent=1)[:3500])
    print("telemetry samples:", len(tel))
    for t in tel[:: max(1, len(tel) // 25)]:
        print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in t.items() if k in ("t", "alt_m", "speed_ms", "g_load", "aoa_deg", "heat_flux_wm2", "v_radial_ms", "ablator_remaining_t", "chutes_deployed", "mass_t", "v_surface_ms")})
