def clampf(x, lo, hi):
    return lo if x < lo else (hi if x > hi else x)


def step(telem, mem):
    # Ascent GNC for the Space Race VM (restricted Python subset, see API ref 6.1).
    # Phases: vertical rise -> gravity-turn pitch program (Q-limited) -> coast to
    # apoapsis -> horizontal circularisation burn. Stage sep on empty stage.
    alt = telem.get("alt_m", 0.0)
    vr = telem.get("v_radial_ms", 0.0)
    vt = telem.get("v_tangential_ms", 0.0)
    r = telem.get("r_m", 6371000.0)
    apo = telem.get("apoapsis_m", 0.0)
    peri = telem.get("periapsis_m", -6371000.0)
    q = telem.get("dyn_pressure_pa", 0.0)
    qmax = telem.get("max_q_limit_pa", 52000.0)
    stage = telem.get("stage_idx", 0)
    fuel = telem.get("stage_fuel_t", 0.0)
    acc = telem.get("max_accel_ms2", 10.0)
    g = telem.get("local_g_ms2", 9.8)
    target = telem.get("target_alt_m", 220000.0)
    radius = telem.get("body_radius_m", 6371000.0)
    n_stages = mem.get("n_stages", 2)
    turn_end = mem.get("turn_end_m", 60000.0)
    turn_start = mem.get("turn_start_m", 1200.0)
    shape = mem.get("turn_shape", 0.55)
    peri_goal = mem.get("peri_goal_m", 160000.0)

    cmd = {"throttle": 1.0, "pitch_deg": 90.0}

    if fuel <= 0.02 and stage < n_stages - 1:
        cmd["stage_sep"] = True
        cmd["throttle"] = 0.0
        return cmd
    if telem.get("fairing_attached", False) and alt > 118000.0:
        cmd["fairing_jettison"] = True

    if peri >= peri_goal:
        cmd["throttle"] = 0.0
        cmd["pitch_deg"] = 0.0
        return cmd

    if alt < turn_end and stage == 0:
        # Gravity turn: pitch falls from 90 to ~5 deg between turn_start and turn_end.
        if alt < turn_start:
            pitch = 90.0
        else:
            frac = clampf((alt - turn_start) / (turn_end - turn_start), 0.0, 1.0)
            pitch = 90.0 - 85.0 * (frac ** shape)
        cmd["pitch_deg"] = pitch
        thr = 1.0
        if q > 0.75 * qmax:
            thr = clampf(1.0 - (q - 0.75 * qmax) / (0.2 * qmax), 0.32, 1.0)
        cmd["throttle"] = thr
        return cmd

    # High-TWR shortcut: apoapsis already at target and a short burn finishes the job,
    # so coast to apoapsis and circularise there.
    r_apo = radius + apo
    v_apo = (r * vt) / r_apo
    dv = max(0.0, sqrt(3.986004418e14 / r_apo) - v_apo)
    burn_t = dv / max(0.1, acc)
    if apo >= target and burn_t < 60.0 and alt > 110000.0:
        t_to_apo = vr / max(0.1, g) if vr > 0.0 else 0.0
        if t_to_apo > 0.55 * burn_t + 2.0:
            cmd["throttle"] = 0.0
            cmd["pitch_deg"] = 0.0
            return cmd

    # Closed-loop altitude-hold steering: thrust radially just enough to cancel
    # (gravity - centrifugal) plus a correction driving v_r toward a target rate
    # that converges on the target altitude; the rest of the thrust goes prograde.
    hold_alt = mem.get("hold_alt_m", target)
    vr_goal = clampf((hold_alt - alt) / 60.0, -60.0, 250.0)
    a_need = g - (vt * vt) / r + 0.08 * (vr_goal - vr)
    s = clampf(a_need / max(0.1, acc), -0.6, 0.97)
    pitch = degrees(asin(s))
    if alt < 110000.0:
        pitch = max(pitch, degrees(atan2(vr, vt)) - 8.0)
    cmd["pitch_deg"] = pitch
    cmd["throttle"] = 1.0
    return cmd
