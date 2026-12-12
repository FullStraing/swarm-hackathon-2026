"""Local surrogate of the Space Race 0.5 s polar RK4 ascent engine (Earth).

Built from the published equations in docs/reference/space-race-api-v18.3.md §4.1.
Purpose: free, unlimited pre-flight testing of `step(telem, mem)` programs before
paying $2,000 per run on the official flight qualification stand.
It is an approximation: the stand is the ground truth.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

MU = 3.986004418e14
R_E = 6_371_000.0
G0 = 9.80665
ATM_TOP = 110_000.0
H_SCALE = 8_400.0
MIN_SAFE_PERI = ATM_TOP + 35_000.0
DT = 0.5


@dataclass(frozen=True)
class Stage:
    prop_t: float
    dry_t: float
    engines: int
    thrust_vac_kn: float  # per engine
    isp_base_s: float
    eps: float = 20.0


@dataclass(frozen=True)
class Vehicle:
    stages: tuple[Stage, ...]
    payload_t: float = 0.0
    fairing_d_m: float = 4.0
    fairing_l_m: float = 10.0
    fairing_t: float = 1.0


@dataclass(frozen=True)
class LaunchSite:
    lat_deg: float = 0.2
    elevation_m: float = 22.0
    azimuth_deg: float = 87.5
    wind_shear_ms: float = 0.0


@dataclass
class Result:
    outcome: str
    t: float
    apoapsis_m: float
    periapsis_m: float
    max_q_pa: float
    fuel_left_t: float
    trace: list = field(default_factory=list)


def atmosphere(h_asl: float) -> tuple[float, float, float]:
    """Return (rho, p_amb, a_sound) per the published barometric model."""
    if h_asl >= ATM_TOP:
        return 0.0, 0.0, 300.0
    h_eff = (1.04 if h_asl < 12_000.0 else 0.90) * H_SCALE
    tau = min(1.0, max(0.0, (ATM_TOP - h_asl) / 6000.0))
    rho = 1.225 * math.exp(-h_asl / h_eff) * tau
    p = 101_325.0 * math.exp(-h_asl / h_eff) * tau
    temp = max(190.0, 288.0 - 0.0055 * min(h_asl, 12_000.0))
    return rho, p, max(180.0, math.sqrt(401.8 * temp))


def drag_cd(mach: float, vehicle: Vehicle, fairing_on: bool) -> tuple[float, float]:
    """Return (C_d, A_ref)."""
    if fairing_on:
        d = max(1.0, vehicle.fairing_d_m)
        area = math.pi * (d / 2.0) ** 2
        fineness = min(12.0, max(1.5, vehicle.fairing_l_m / vehicle.fairing_d_m))
    else:
        area, fineness = 16.0, 2.8
    cd_base = min(0.34, max(0.14, 0.34 / math.sqrt(fineness)))
    cd_trans = 0.28 * math.exp(-(((mach - 1.05) / 0.32) ** 2))
    cd_sup = 0.13 / math.sqrt(max(0.3, mach * mach - 0.85)) if mach > 1.25 else 0.0
    return (cd_base + cd_trans + cd_sup) * (1.0 if fairing_on else 2.75), area


def engine(stage: Stage, p_amb: float) -> tuple[float, float]:
    """Return (F_max_N, Isp_eff_s) with nozzle backpressure losses."""
    eps_norm = min(1.0, max(0.0, math.log(stage.eps / 8.0) / math.log(15.0)))
    isp_vac = stage.isp_base_s * (0.91 + 0.13 * eps_norm)
    loss = min(0.72, max(0.0, (p_amb / 101_325.0) * (0.045 + 0.0072 * stage.eps)))
    eta = max(0.20, 1.0 - loss)
    return stage.engines * stage.thrust_vac_kn * 1000.0 * eta, isp_vac * eta


def apsides(r: float, vr: float, vt: float) -> tuple[float, float, float]:
    """Return (apoapsis_alt, periapsis_alt, e); apo = inf when unbound."""
    energy = 0.5 * (vr * vr + vt * vt) - MU / r
    h = r * vt
    e = math.sqrt(max(0.0, 1.0 + 2.0 * energy * h * h / (MU * MU)))
    if energy >= 0.0:
        return math.inf, -R_E, e
    a = -MU / (2.0 * energy)
    return a * (1.0 + e) - R_E, a * (1.0 - e) - R_E, e


def simulate(step_fn, vehicle: Vehicle, site: LaunchSite = LaunchSite(),
             target_alt_m: float = 220_000.0, t_max: float = 1200.0,
             keep_trace: bool = False) -> Result:
    """Fly `step_fn(telem, mem)` through ascent; return outcome and key numbers."""
    lat = math.radians(site.lat_deg)
    v_rot = 465.1 * math.cos(lat) * math.sin(math.radians(site.azimuth_deg))
    target = max(target_alt_m, MIN_SAFE_PERI)
    r, theta, vr, vt = R_E, 0.0, 0.0, v_rot
    stage_idx, fuel = 0, vehicle.stages[0].prop_t
    fairing_on, fairing_dropped_in_atm = True, False
    mem: dict = {}
    max_q, settled, t = 0.0, 0, 0.0
    trace: list = []

    def mass() -> float:
        upper = sum(s.prop_t + s.dry_t for s in vehicle.stages[stage_idx + 1:])
        fair = vehicle.fairing_t if fairing_on else 0.0
        return vehicle.stages[stage_idx].dry_t + fuel + upper + vehicle.payload_t + fair

    while t < t_max:
        alt = r - R_E
        h_asl = max(0.0, alt) + site.elevation_m
        rho, p_amb, a_snd = atmosphere(h_asl)
        v_air_t = vt - v_rot * (r / R_E) - site.wind_shear_ms * 0.0
        v_air = math.hypot(vr, v_air_t)
        mach, q = v_air / a_snd, 0.5 * rho * v_air * v_air
        apo, peri, ecc = apsides(r, vr, vt)
        stage = vehicle.stages[stage_idx]
        f_max, isp = engine(stage, p_amb)
        m = mass()
        max_q_limit = 14_000.0 if fairing_dropped_in_atm else 52_000.0
        telem = {
            "phase": "ascent", "body_id": "earth", "t": t, "alt_m": alt, "r_m": r,
            "body_radius_m": R_E, "v_radial_ms": vr, "v_tangential_ms": vt,
            "speed_ms": math.hypot(vr, vt), "apoapsis_m": apo if apo != math.inf else 1e12,
            "periapsis_m": peri, "target_alt_m": target, "mach": mach,
            "dyn_pressure_pa": q, "max_q_limit_pa": max_q_limit, "mass_t": m,
            "stage_idx": stage_idx, "stage_fuel_t": fuel, "engine_count": stage.engines,
            "max_thrust_kn": f_max / 1000.0, "isp_eff_s": isp, "min_throttle": 0.32,
            "max_accel_ms2": f_max / (m * 1000.0), "local_g_ms2": MU / (r * r),
            "twr_local": f_max / (m * 1000.0) / (MU / (r * r)),
            "fairing_attached": fairing_on, "atm_pressure_pa": p_amb,
            "rot_vel_ms": v_rot, "orbital_speed_ms": math.hypot(vr, vt),
        }
        cmd = step_fn(telem, mem) or {}
        if cmd.get("fairing_jettison") and fairing_on:
            fairing_on = False
            fairing_dropped_in_atm = h_asl < ATM_TOP
        if cmd.get("stage_sep") and stage_idx + 1 < len(vehicle.stages):
            stage_idx += 1
            fuel = vehicle.stages[stage_idx].prop_t
            continue
        thr_cmd = float(cmd.get("throttle", 0.0))
        throttle = 0.0 if thr_cmd <= 0.0 or fuel <= 0.0 else min(1.0, max(0.32, thr_cmd))
        pitch = math.radians(min(90.0, max(-90.0, float(cmd.get("pitch_deg", 90.0)))))

        fpa = math.atan2(vr, v_air_t) if v_air > 15.0 else math.pi / 2
        aoa = min(math.pi, abs(pitch - fpa)) if v_air > 40.0 else 0.0
        max_q = max(max_q, q)
        if q > max_q_limit:
            return Result("rud_max_q", t, apo, peri, max_q, fuel, trace)
        if q > 5000.0 and q * math.sin(aoa) > 0.30 * max_q_limit:
            return Result("rud_aero_aoa", t, apo, peri, max_q, fuel, trace)
        if alt < -1.0 and t > 5.0:
            return Result("crash", t, apo, peri, max_q, fuel, trace)

        # success check (auto-SECO)
        if peri >= MIN_SAFE_PERI and ecc < 0.22 and apo < 4.0 * target:
            settled = settled + 1 if throttle > 0.0 else 4
            if throttle < 0.01 or settled >= 4:
                return Result("success", t, apo, peri, max_q, fuel, trace)
        else:
            settled = 0

        thrust = f_max * throttle
        mdot_t = thrust / (isp * G0) / 1000.0 if thrust > 0 else 0.0
        cd, area = drag_cd(mach, vehicle, fairing_on)

        def deriv(s, m_now):
            r_, th_, vr_, vt_ = s
            vat = vt_ - v_rot * (r_ / R_E)
            va = math.hypot(vr_, vat)
            rho_, _, _ = atmosphere(max(0.0, r_ - R_E) + site.elevation_m)
            d = 0.5 * rho_ * va * va * cd * area
            dr_ = -d * vr_ / va if va > 1e-6 else 0.0
            dt_ = -d * vat / va if va > 1e-6 else 0.0
            fr, ft = thrust * math.sin(pitch), thrust * math.cos(pitch)
            mk = m_now * 1000.0
            return (vr_, vt_ / r_ - v_rot / R_E,
                    (fr + dr_) / mk - MU / (r_ * r_) + vt_ * vt_ / r_,
                    (ft + dt_) / mk - vr_ * vt_ / r_)

        s0 = (r, theta, vr, vt)
        k1 = deriv(s0, m)
        k2 = deriv(tuple(a + DT / 2 * b for a, b in zip(s0, k1)), m - mdot_t * DT / 2)
        k3 = deriv(tuple(a + DT / 2 * b for a, b in zip(s0, k2)), m - mdot_t * DT / 2)
        k4 = deriv(tuple(a + DT * b for a, b in zip(s0, k3)), m - mdot_t * DT)
        r, theta, vr, vt = (a + DT / 6 * (b + 2 * c + 2 * d + e)
                            for a, b, c, d, e in zip(s0, k1, k2, k3, k4))
        g_load = thrust / (m * 1000.0) / G0
        if g_load > 13.0:
            return Result("rud_g_load", t, apo, peri, max_q, fuel, trace)
        fuel = max(0.0, fuel - mdot_t * DT)
        if keep_trace and int(t * 2) % 20 == 0:
            trace.append((round(t, 1), round(alt), round(vr), round(vt), stage_idx,
                          round(fuel, 2), round(q), throttle, round(math.degrees(pitch), 1)))
        t += DT
    apo, peri, _ = apsides(r, vr, vt)
    return Result("timeout", t, apo, peri, max_q, fuel, trace)
