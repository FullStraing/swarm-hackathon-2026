"""One-shot, guarded compute-satellite launch: pick clean orbit -> build -> fuel -> launch -> deploy+bind+scrap.

Usage: python3 ops/launch_sat.py <label-number> [min_cash_after_usd]
Aborts (exit 1) before spending if: no orbit has < 2 t debris, or cash would drop below the reserve.
"""
import json
import sys
import time

sys.path.insert(0, ".")
from ops.client import get  # noqa: E402
from ops.actions import submit_and_wait  # noqa: E402

ORBITS = {"leo_freeflyer": 61.5, "leo_return": 38.36}  # destination -> launch azimuth (deg) from our pad
SAT_BLUEPRINT = "bp-38831"
ASCENT_GNC = "gnc-38711"
SITE_FDIR = "edge-38832"
EST_COST_USD = 625_000
FUEL = {"lox": 414.1, "lch4": 90.2, "lh2": 15.8}
MAX_DEBRIS_T = 2.0


def pick_orbit():
    raw = get("/v1/catalog")["nodes"]
    nodes = raw if isinstance(raw, dict) else {n.get("id"): n for n in raw}
    scored = sorted((nodes[k]["orbital_debris_t"], nodes[k]["collision_risk_pct"], k) for k in ORBITS)
    debris, risk, node = scored[0]
    print(f"orbit choice {node}: debris {debris:.2f} t, risk {risk:.1f}%")
    return node if debris < MAX_DEBRIS_T else None


def created(receipts, prefix):
    """Return the first created id with prefix; abort if any receipt in the batch failed."""
    found = None
    for r in receipts:
        d = r.get("data") or {}
        print(json.dumps(d)[:220])
        if r.get("kind") == "action_receipt" and d.get("ok") is False:
            sys.exit(f"ABORT: action failed: {d.get('summary', '')[:200]}")
        cid = str(d.get("created_id") or "")
        if found is None and cid.startswith(prefix):
            found = cid
    return found


def wait_clear(max_wait_s=150):
    deadline = time.time() + max_wait_s
    while True:
        wx = get("/v1/company/whoami")["home_spaceport"]["weather"]
        if wx["clearance"] == "clear" or (time.time() > deadline and wx["clearance"] == "caution"):
            return
        time.sleep(3)


def wait_arrival(asm, node, timeout_s=240):
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        a = get("/v1/company/telemetry").get("assemblies", {}).get(asm, {})
        if a.get("node_id") == node and not a.get("in_transit"):
            return True
        time.sleep(3)
    return False


def main(n, reserve):
    tag = f"{n}-{int(time.time()) % 100000}"  # unique labels: bind-by-label must never hit an old asset
    node = pick_orbit()
    if not node:
        sys.exit("ABORT: no clean orbit")
    cash = get("/v1/company/whoami")["cash_usd"]
    if cash - EST_COST_USD < reserve:
        sys.exit(f"ABORT: cash {cash:.0f} - cost would break reserve {reserve:.0f}")
    batch = [{"kind": "build_assembly", "blueprint_id": "bp_starter_lifter_mk1", "node_id": "earth", "label": f"Lifter-{tag}"}]
    batch += [{"kind": "spot_trade", "node_id": "earth", "commodity": c, "delta_tonnes": t} for c, t in FUEL.items()]
    rec = submit_and_wait(batch, f"kf-l{tag}-build")
    asm = created(rec, "asm-")
    rec = submit_and_wait([{"kind": "build_assembly", "blueprint_id": SAT_BLUEPRINT, "node_id": "earth",
                            "packed": True, "label": f"compute-kit-{tag}", "insured": True}], f"kf-k{tag}-build")
    kit = created(rec, "kit-")
    if not (asm and kit):
        sys.exit(f"ABORT: asm={asm} kit={kit}")
    submit_and_wait([
        {"kind": "bind_flight_software", "assembly_id": asm, "phase": "ascent", "program_id": ASCENT_GNC},
        {"kind": "refuel_assembly", "assembly_id": asm, "lox_tonnes": 414.07, "lch4_tonnes": 90.2, "lh2_tonnes": 15.73},
    ], f"kf-l{tag}-fuel")
    wait_clear()
    rec = submit_and_wait([{"kind": "launch_transit", "assembly_id": asm, "destination_node": node,
                            "launch_azimuth_deg": ORBITS[node], "kits": [kit], "weather_override": False}],
                          f"kf-l{tag}-launch", timeout_s=40)
    created(rec, "trn-")
    if not wait_arrival(asm, node):
        sys.exit("WARN: not arrived; deploy manually")
    label = f"KF-Compute-{tag}"
    rec = submit_and_wait([
        {"kind": "deploy_kit", "kit_id": kit, "label": label},
        {"kind": "bind_site_autonomy", "assembly_id": label, "program_id": SITE_FDIR},
        {"kind": "scrap_assembly", "assembly_id": asm},
    ], f"kf-d{tag}")
    sat = created(rec, "asm-")
    print(json.dumps({"n": n, "node": node, "rocket": asm, "kit": kit, "sat": sat}))


if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 400_000)
