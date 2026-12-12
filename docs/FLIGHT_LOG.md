# Flight & verification log (evidence-gated: nothing flies without a stand pass)

| Time | Test | Result | Evidence |
|---|---|---|---|
| 12:40 | Local surrogate, real Starter Lifter specs | success 230 x 186 km, 33 t left | `verify/surrogate.py` |
| 12:44 | Stand #1, nominal, $2,000 | success 152.8 x 226.6 km, Max-Q 26.9 kPa, 29.2 t left | `data/stand_runs.jsonl` |
| 12:45 | Stand #2, dispersion seed 7 | success 151.5 x 226.5 km, Max-Q 36.0 kPa | same |
| 12:46 | Stand #3, wind shear 40 m/s, seed 11 (live weather was 33.5 m/s caution) | success 149.1 x 226.3 km, Max-Q 34.5 kPa | same |
| 12:47 | **LIVE launch flt-38721 → leo_equatorial, az 87.5°** | **ORBIT ACHIEVED 153.8 x 226.7 km, inc 2.5° (plane change 1 m/s), 29.4 t left** | action_receipt tick 2562 |

Surrogate vs stand: apoapsis within 2%, periapsis error from coast-phase timing; good enough to gate stand spend.
| 12:49 | Stand, payload 11.95 t, seed 5 | success 180.8 x 229.5 km, 17.7 t left | data/stand_runs.jsonl |
| 12:49 | **LIVE launch flt-38797 with compute-kit-1** (waited out a scrub, gusts to 58 m/s) | ORBIT 166.8 x 227.7 km | tick 2623 |
| 12:50 | Deploy KF-Compute-1, bind FDIR v1 | earned first $6.1k orbital compute | tick 2629–2632 |
| 12:51 | **LOSS of KF-Compute-1** | Loop-A coolant leak at deploy (tick 2632) not handled → bus 329→638 K in 6 ticks → thermal runaway → Kessler shatter (tick 2646). Unpowered spent stage asm_starter_lifter_1 also shattered by debris. | telemetry.sqlite events |

## Post-mortem → fixes (evidence-gated)
- Root cause: FDIR v1 ignored coolant-loop anomaly; gate tested only `high_heat`, not a loop leak.
- Fix: FDIR v3 isolates a leaking loop (pressure < 200 kPa, decay > 15 kPa/tick, or anomaly text), ramps compute from 15% duty, sheds load above 340 K, evades conjunctions at > 0.5% risk.
- 12 regression tests (`tests/test_compute_site.py`) written first (7 RED) → GREEN.
- Autonomy stand v3: high_heat max 338 K / 0 overheat ticks (v1: 418 K), kessler_debris and orbital_conjunction survived at health 1.0.
- Process fix: deploy_kit and bind_site_autonomy go in the SAME action batch so the satellite is never unmanaged; every spent stage gets an FDIR too.
