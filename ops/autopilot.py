"""Company autopilot: reinvest compute revenue into new satellites while it still pays.

Runs forever (nohup). Every CHECK_S seconds it launches one more guarded satellite via ops/launch_sat.py
only if ALL hold: cash >= reserve + cost, compute clearing price >= MIN_PRICE, a clean orbit exists
(checked inside launch_sat), >= MIN_GAP_S since the last launch, and fewer than MAX_NEW launches so far.
Every decision is appended to data/autopilot.jsonl (the swarm's shared memory).
"""
import json
import subprocess
import sys
import time

sys.path.insert(0, ".")
from ops.client import get  # noqa: E402

RESERVE_USD = 400_000
COST_USD = 625_000
MIN_PRICE = 120.0
MIN_GAP_S = 600
MAX_NEW = 6
CHECK_S = 60
LOG = "data/autopilot.jsonl"


def log(entry):
    entry = {**entry, "ts": time.strftime("%H:%M:%S")}
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(json.dumps(entry), flush=True)


def snapshot():
    w = get("/v1/company/whoami")
    price = get("/v1/market/macro")["macro_economy"]["sectors"]["orbital_compute"]["clearing_price_usd"]
    return {"tick": w["tick"], "cash": round(w["cash_usd"]), "nev": round(w["net_economic_value"]),
            "price": round(price, 1)}


def main(next_n):
    launched, last = 0, 0.0
    while True:
        try:
            s = snapshot()
            ready = (s["cash"] >= RESERVE_USD + COST_USD and s["price"] >= MIN_PRICE
                     and time.time() - last >= MIN_GAP_S and launched < MAX_NEW)
            log({**s, "decision": "launch" if ready else "hold", "n": next_n})
            if ready:
                out = subprocess.run([sys.executable, "ops/launch_sat.py", str(next_n), str(RESERVE_USD)],
                                     capture_output=True, text=True, timeout=600)
                tail = (out.stdout + out.stderr).strip().splitlines()[-1:] or [""]
                log({"launch_n": next_n, "rc": out.returncode, "result": tail[0][:300]})
                last = time.time()
                if out.returncode == 0:
                    launched += 1
                    next_n += 1
        except Exception as exc:  # keep the loop alive across API hiccups
            log({"error": str(exc)[:300]})
        time.sleep(CHECK_S)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
