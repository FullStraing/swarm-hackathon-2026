def pick_coolant_loop(telem, mem):
    # Isolate a leaking loop. Leak = low pressure or fast decay since last tick.
    a = telem.get("loop_a_kpa", 250.0)
    b = telem.get("loop_b_kpa", 250.0)
    prev_a = mem.get("prev_a", a)
    prev_b = mem.get("prev_b", b)
    mem["prev_a"] = a
    mem["prev_b"] = b
    bad_a = a < 200.0 or (prev_a - a) > 15.0 or mem.get("bad_a", False)
    bad_b = b < 200.0 or (prev_b - b) > 15.0 or mem.get("bad_b", False)
    code = telem.get("anomaly_code", None)
    if code != None and code != "":
        if "loop_a" in code or "loop-a" in code or "Loop-A" in code:
            bad_a = True
        if "loop_b" in code or "loop-b" in code or "Loop-B" in code:
            bad_b = True
    mem["bad_a"] = bad_a
    mem["bad_b"] = bad_b
    if bad_a and not bad_b:
        return 2
    if bad_b and not bad_a:
        return 1
    return 3


def step_site(telem, mem):
    # Onboard FDIR for an orbital compute satellite (runs every tick, zero light lag).
    # Keeps the compute cluster in its 218..335 K junction window and online.
    bus = telem.get("bus_temp_k", 290.0)
    battery = telem.get("battery_pct", 1.0)
    if battery > 1.5:
        battery = battery / 100.0
    cmd = {"enabled": True, "priority": 3, "auto_repair": True}
    cmd["coolant_loop"] = pick_coolant_loop(telem, mem)

    # Duty: gentle ramp from cold start, proportional back-off when warm.
    duty = mem.get("duty", 0.15)
    if bus < 300.0:
        duty = duty + 0.1
    elif bus > 318.0:
        duty = duty - 0.25
    elif bus > 310.0:
        duty = duty - 0.1
    duty = clamp(duty, 0.0, 1.0)
    if battery < 0.15 and telem.get("last_power_ratio", 1.0) < 0.9:
        duty = min(duty, 0.4)
    if bus > 340.0:
        # Thermal emergency: shed every heat source until back in the window.
        duty = 0.0
        cmd["enabled"] = False
        cmd["auto_repair"] = False
        cmd["repair_kw"] = 0.0
    mem["duty"] = duty
    cmd["duty_cycle"] = duty

    cmd["heater_kw"] = clamp((252.0 - bus) * 3.0, 0.0, 60.0) if bus < 248.0 else 0.0
    if telem.get("sel_latched", False):
        cmd["avionics_power_cycle"] = True
    if telem.get("edac_seu_count", 0) > 0:
        cmd["edac_scrub"] = True
    if telem.get("collision_risk_pct", 0.0) > 0.5 or telem.get("in_conjunction", False):
        cmd["evade_conjunction"] = True
    return cmd
