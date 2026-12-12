# Reentry capsule research (zero-g cargo return)

Status: VERIFIED on the official stand (6 runs, $12,000). Nothing built or launched live.

## Blueprint
- `bp-40054` `kf-return-capsule-v1`: `frame_orbital` + `heatshield`, `cargo_bay`, `battery_bank`, `thruster`, `comms_relay`.
- Registered via `register_blueprint` (receipt: ok, no cost shown; cash unchanged).
- Reentry vehicle = whatever blueprint is passed to the stand / bound on the assembly. The `heatshield` module sets shield
  area/ablator; `thruster` + tank give optional terminal propellant. Dry mass ~6.0 t; with 5 t cargo ~11 t, under the 14 t chute limit.
- Do NOT load propellant above ~0.1 t per ton of margin: stand run with 7.56 t fuel (18.7 t total) exceeded the 14 t chute limit and hit at 9.6 m/s.
  Keep total mass <= 14 t (fuel_fraction <= ~0.03, or leave tanks empty).

## Program: `flight/reentry.py` (lint clean, ~25 ops/step)
Lift-up AoA 12 deg, bank 0; AoA reduced to 4/0 when g>9/12; negative AoA if climbing above 40 km (anti skip-out); AoA 0 below 25 km;
if fuel remains, 0.6 throttle flare below 60 m while v_surface > 3 m/s. Works with empty tanks too (chutes only).

## Stand results (phase atmospheric_reentry, spaceport earth_pacific_sea_beta, entry 8010 m/s, fpa -3.5 unless noted)
| # | payload t | fuel_fraction | seed | fpa | outcome | touchdown m/s | peak g | peak heat kW/m2 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 0.18 (default, 18.7 t total) | none | -3.5 | rud_crash_impact (over chute mass) | 9.6 | 10.8 | 1536 |
| 2 | 4.5 | 0.0 | none | -3.5 | success | 7.2 | 9.1 | 1155 |
| 3 | 5.0 | 0.03 | 11 | -3.5 | success (old flare, fuel burned early) | 7.4 | 7.5 | 1252 |
| 4 | 5.0 | 0.03 | 12 | -3.5 | success (final program) | 2.8 | 7.5 | 1252 |
| 5 | 5.0 | 0.0 | 13 | -3.5 | success (chutes only) | 7.3 | 7.2 | 1182 |
| 6 | 4.0 | 0.03 | 14 | -4.5 | success | 3.1 | 8.5 | 1406 |
Runs 4-6 used the final `flight/reentry.py`; runs 2,3,5 are the earlier/dry variants (run 5 used final code, no fuel so flare inert). Logged in `data/stand_runs.jsonl`.
Chute-only touchdown is 7.2-7.4 m/s (limit 8): works but thin margin, so carry ~0.5-1 t propellant for the flare (touchdown ~3 m/s).

## End-to-end sequence (not executed live; costs below are estimates)
1. `build_assembly` blueprint `bp-40054`, `packed:true`, `label:"kf-capsule"` on Earth (hardware ~$85k at mfg mult 1.24 -> ~$105k; sum of import_cost: 34k+12k+8.5k+16k+21k+18k).
   Consider dropping `battery_bank`/`comms_relay` to save mass/cost, but then re-verify on the stand.
2. Launch the kit inside the rocket: `launch_transit` with `kits:["kf-capsule"]` to the factory orbit (leo_freeflyer / leo_return); rocket payload <= 12.95 t verified.
3. `deploy_kit` kit `kf-capsule` at the orbit node, with `bind_site_autonomy` in the same batch (survival, per lessons).
4. Cargo: `transfer_cargo {node_id:<orbit>, to_company_id:"co-38537", cargo:{zero_g_biopharma:4.5}}` is the documented self-transfer API;
   UNKNOWN whether it moves node inventory into an assembly hold. Alternative: pass `cargo:{zero_g_biopharma:t}` in `launch_transit` (field exists).
5. `bind_flight_software` `{assembly_id:"kf-capsule", phase:"atmospheric_reentry", program_id:<uploaded reentry program>}` after `upload_flight_software` (free? unverified) with `flight/reentry.py` source.
6. `launch_transit {assembly_id:"kf-capsule", destination_node:"earth", target_body:"earth", target_lat_deg:0.2, target_lon_deg:-120.5, entry_fpa_deg:-3.5, cargo:{zero_g_biopharma:4.5}}`.
   Land-anywhere needs lat/lon; home pad is lat 0.2, lon -120.5. Entry interface matched stand assumptions (speed ~1.03 v_circ).
7. After touchdown: `spot_trade {node:"earth", commodity:"zero_g_biopharma", delta_tonnes:-4.5}`. Export price base ~$241,800/t -> ~$1.09M for 4.5 t before elastic curve P(Q) (provenance-backed return required).

## Unknowns / risks
- Deorbit delta-v: the capsule has a thruster but the docs do not say whether `launch_transit` needs loaded propellant; the stand starts at entry interface. Loading fuel breaks the 14 t chute limit only above ~3 t total; ~0.4-1 t is fine.
- Whether `transfer_cargo` / `launch_transit cargo` works for goods produced at an orbital hub and which assembly holds them; dispersion tested only for 4 seeds, one off-nominal fpa.
- Capsule dry mass (~6 t) was reported by the stand; frame_orbital cargo cap is 18 t, cargo_bay 38 t (not binding).
- Landing near home pad vs anywhere: stand used pad spaceport; live landing location/recovery of cargo untested.

## Costs
- Spent: 6 stand runs x $2,000 = $12,000; blueprint registration $0 (cash not reduced).
- Not spent: any build/launch/trade.
