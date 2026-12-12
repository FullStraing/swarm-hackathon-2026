# Flight & verification log (evidence-gated: nothing flies without a stand pass)

| Time | Test | Result | Evidence |
|---|---|---|---|
| 12:40 | Local surrogate, real Starter Lifter specs | success 230 x 186 km, 33 t left | `verify/surrogate.py` |
| 12:44 | Stand #1, nominal, $2,000 | success 152.8 x 226.6 km, Max-Q 26.9 kPa, 29.2 t left | `data/stand_runs.jsonl` |
| 12:45 | Stand #2, dispersion seed 7 | success 151.5 x 226.5 km, Max-Q 36.0 kPa | same |
| 12:46 | Stand #3, wind shear 40 m/s, seed 11 (live weather was 33.5 m/s caution) | success 149.1 x 226.3 km, Max-Q 34.5 kPa | same |
| 12:47 | **LIVE launch flt-38721 → leo_equatorial, az 87.5°** | **ORBIT ACHIEVED 153.8 x 226.7 km, inc 2.5° (plane change 1 m/s), 29.4 t left** | action_receipt tick 2562 |

Surrogate vs stand: apoapsis within 2%, periapsis error from coast-phase timing; good enough to gate stand spend.
