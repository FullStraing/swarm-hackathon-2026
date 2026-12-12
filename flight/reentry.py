def step(telem, mem):
    # Lifting descent - shallow lift-up profile, trim g, never skip out,
    # then a gentle propellant-assisted flare under the parachutes when fuel remains.
    alt = telem["alt_m"]
    g = telem["g_load"]
    vr = telem["v_radial_ms"]
    vs = telem["v_surface_ms"]
    fuel = telem["stage_fuel_t"]
    aoa = 12.0
    if g > 9.0:
        aoa = 4.0
    if g > 12.0:
        aoa = 0.0
    if vr > 0.0 and alt > 40000.0:
        aoa = -10.0
    if alt < 25000.0:
        aoa = 0.0
    throttle = 0.0
    if alt < 60.0 and fuel > 0.05 and vs > 3.0:
        throttle = 0.6
    return {"aoa_cmd_deg": aoa, "bank_deg": 0.0, "throttle": throttle}
