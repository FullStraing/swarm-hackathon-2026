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

| 13:09 | Stand, az 38.36° (leo_return), payload 12.6 t, seed 3 | success 163.2 x 227.4 km, 15.1 t left | data/stand_runs.jsonl |
| 13:10 | Tried beamed-power sat (2x solar_power_transmitter) | **rejected by server: requires an orbital shipyard + off-Earth materials** (refined_rare, zero_g_semiconductors) | receipt tick 3103 |
| 13:11 | **LIVE launch flt-39378 → leo_return, az 38.4°, insured compute-kit-3** | ORBIT 182.2 x 229.6 km, inc 51.6° (plane change 0 m/s), 15.0 t left | tick 3112 |
| 13:12 | One batch: deploy KF-Compute-3 + bind FDIR v3 + scrap spent stage | sat alive, health 1.0, bus 263 K; stage scrapped → +21.2 t metals, +14.2 t parts at hub | tick 3118 |
| 13:14 | Revenue check | ~$690/tick orbital compute; health 1.0 after 25+ ticks | whoami |
| 13:15 | Published software licenses lst-39448 (ascent $12k) and lst-39449 (FDIR $9k) | free upside | tick 3154 |
| 13:16 | Debris survey: leo_return jumped 0.02 → 4.7–11.9 t (someone's breakup), risk ~65%; KF-Compute-3 health 1.0 → 0.915 | **stop launching to leo_return** | catalog tick 3253 |
| 13:16 | Public pad tariff: launch $6k, dish peering $40 | free income | pad-co-38537-home |
| 13:17 | Stand az 61.5° (inc 28.5°, leo_freeflyer) payload 12.9 t, seeds 5 and 13 | both success, ~16.2 t fuel left | data/stand_runs.jsonl |
| 13:18 | **LIVE launch flt-39621 → leo_freeflyer (560 km, 0.31 t debris)** with insured compute-kit-4 | ORBIT 174.7 x 228.5 km, inc 28.5°, plane change 0 m/s | tick 3273 |
| 13:19 | Deploy KF-Compute-4 (asm-39630) + bind FDIR v3 + scrap stage in one batch | health 0.998 nominal | tick 3277 |
| 13:21 | Two sats → ~$1,040/tick combined compute revenue | NEV $2.00M, cash $1.54M | whoami tick 3305 |
| 13:31 | ops/launch_sat.py (guarded one-shot: clean-orbit pick, reserve check, deploy+bind+scrap) | **LIVE flt-40050 → leo_freeflyer, KF-Compute-5 (asm-40062)** | tick 3482 |
| 13:34 | **LIVE flt-40115 → leo_freeflyer, KF-Compute-6 (asm-40136)** | 8/8 orbits in a row | tick 3503 |
| 13:37 | 4 sats, revenue $1,856/tick; compute price fell to $149 (saturation 4.85) | stop adding compute; KF-Compute-3 at leo_return health 0.52 (16 t debris) | whoami |
