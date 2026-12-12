# Economy research (read-only), snapshot tick ~2940 (13:15 PT)

Sources: public GETs (/v1/rfps, /v1/market/macro, /v1/market/orderbook, /v1/p2p/listings, /v1/comms, /v1/leaderboard, /v1/catalog), the API spec v18.3, the schema, and our own telemetry.sqlite. Nothing was posted.

## 0. Ground truth about our own position
- whoami: cash $2.634M, NEV $2.645M, assemblies = [] (Compute-2 and Lifter-3 both shattered at tick 2736/2737 at leo_equatorial). All NEV is cash + $10k depot inventory. Compute revenue total $28.2k, and $0/tick now.
- Compute-2 actually earned about $22.0k in 54 ticks = about $410/tick (not $690), with 37 brownout and 76 overheat ticks.
- Idle cash bleed is about $0.5/tick (DSN downlink), so negligible.

## 1. RFPs (GET /v1/rfps) -- ALL CLOSED FOR BIDDING
Every RFP has bid_deadline_tick < 2940, and spec says bids are accepted only before bid_deadline_tick. Nothing is biddable now.

| id | kind | target | ceiling payout | need | bid deadline | exec deadline | bids / award |
|---|---|---|---|---|---|---|---|
| crater_night_power_sla | sustained_power | shackleton_crater | $285k | 65 kW x 180 ticks | 340 | 6200 | 0 |
| earth_reentry_rare_sample | delivery | earth | $680k | 8 t refined_rare, 2 winners | 380 | 7440 | 0 |
| farside_comms_sla | comms | farside_relay | $260k | 100 bw x 240 ticks | 510 | 6760 | 0 |
| hera_apophis_nea_survey | survey | NEAs | $380k | 3 nodes surveyed, 2 winners | 580 | 8020 | 0 |
| leo_constellation_telemetry_sla | comms | leo_return | $225k | bw >= 120 x 180 ticks, 2 winners | 310 | 5780 | Bluehats ask $218k (1 slot) |
| mars_jezero_comms_sla | comms | low_mars_orbit | $460k | bw 115 x 220 | 900 | 8920 | 0 |
| metallic_nea_thorium_return | delivery | earth | $980k | 7 t thorium | 1160 | 9560 | 8090 Inc ask $980k |
| psyche_pgm_return | delivery | earth | $1.25M | 10 t pgms | 1400 | 10000 | 0 |
| wave_rfp_2400 | delivery | earth | $789,750 | 10 t refined_rare, 2 winners | 2550 | 6000 | 8090 Inc ask $631.8k (80% of ceiling) |
| zero_g_semiconductor_return | delivery | earth | $920k | 6 t zero_g_semis, 2 winners | 640 | 8880 | 0 |

- consortiums: [] (none). public_utilities: Bluehats (leo_shipyard_1, printer, beamer at leo_return; llo_shipyard_1 at llo_depot), deepkang svc1_station at leo_return. Tariffs: $0.35/kWh, $40/cmd relay, $3.5-5.5k/t shipyard.
- RFP flow: it is a "wave" system. wave_rfp_2400 was released at tick 2400 with a 150-tick bid window (about 6 min real). A new wave is plausible around 2800/3000/3200 but none had appeared by 2940. Worth polling /v1/rfps every 30-60 s and bidding the instant a feasible one appears. Unfeasible for us: all delivery RFPs need off-Earth industry (refined_rare / pgms / thorium / zero_g semis returned by reentry).
- Uncontested RFPs show bid_count 0 and no winners, so a bid at 35% of ceiling would win by default. That is the exploit-free upside of RFPs, if a feasible one is released.

## 2. How RFPs / contracts settle and hit NEV
Spec gives little; what the API data + schema show:
- submit_rfp_bid: ask_payout between 35% and 100% of ceiling; escrows a 10% performance bond (bond_escrowed = 0.10 x ask, verified: $21.8k on $218k). Reverse auction: lowest effective_score wins (effective_score = ask x about 1.047 for 0.85-reliability bidders). Winner is paid its ask, not the ceiling.
- NEV counts Escrowed Cash, so locking the bond is NEV-neutral. On completion you get ask + bond back (NEV + ask - delivery cost). On failure the bond is forfeited, the leaderboard shows contracts_defaulted and penalties (both subtracted), and you gain nothing. Exact penalty size is NOT documented. Treat as "lose the 10% bond, possibly more".
- P2P (propose_p2p_contract): payment is escrowed from the proposer at proposal time (counts as escrowed cash in NEV until settled). Counterparty gets it on completion. Cancel via cancel_p2p_proposal refunds. 6 term types: blueprint_license, software_license, commodity_delivery, haulage, power_sla, survey_data_transfer. Contracts_completed on the leaderboard counts these (Tau Ceti, Star Fleet have 1 each from licence sales and are not wealthier for it).
- Clearing fee on the orderbook is 0.5%; Earth spot ask is +7% over mid and sells back only 0.5x for non-exports.
- Unexplained: Banjo Aeronautics NEV $35.4M with only $3.77M off-Earth assets, 2 contracts_completed, 0 rfp_wins, 0 defaults. About $31M is unaccounted for and no other company exceeds $5.2M. I could not derive it from any public data (their listings are $5k Messenger licence, $40 intel queries). Possibly an accounting quirk with escrow or P2P. Do not copy blind; ask them in comms/Discord if you want to know.

## 3. Markets
- Orbital compute is SATURATED: clearing price $198/PFLOP-tick vs $620 base (saturation 3.28, world supply 330 vs capacity 100.6). One 4.5 PFLOP cluster at full duty = about $890/tick, realistic $410-700 with throttling. Capacity grows to about 128 by match end but supply is growing faster. Beamed energy: $376/MWh, saturation 0.43 (healthy).
- Rare_metals / zero_g_manufacturing clearing = base (nobody has supplied): Earth pays $105k/t pgms, $92k thorium, $58.5k refined_rare, $137.7k zero-g semis, $175k zblan, $241.8k biopharma, but only for physically returned provenance-backed goods. Requires in-orbit shipyard_core (4.2 t + frame 14 t) plus reentry capsule: not a 90-minute job. Earth refined_rare ask is about $62.6k/t.
- Orderbook (tiny): metals offers $1,850-6,000/t, structural_parts $3,990-8,000/t at leo_freeflyer / sso_polar; one buyer for 4 t refined_rare at $80k at leo_freeflyer (Ad Astra, $320k escrowed). Launch cost per tonne is about $29k (rocket $247k + propellant $144k)/13.5 t, so shipping goods up for these margins loses money.
- Services listings: rideshare $400-$4.5k/launch (Vandenberg $400, Wallops $2k, Alcantara $3.8k, Mojave $4.5k) and Heavy-A $26k/t. Software licences $5k-35k (about 12 competing ascent GNCs, 3 booster-landing GNCs at $9-19k, FDIR $7-25k, bundle $35k). Intel $20-99. Almost all 55 non-orbiting companies sit at the starting $4.159M (idle), so real buyer demand is about 15 active teams.
- Utility revenue earned so far across the field: BnL $21.7k, Bluehats $15.9k, deepkang $10k, Fiberglass $5.4k. That is the realistic scale of tariff income (tens of thousands over the whole match).
- /v1/comms: empty (no broadcasts in the last 32 ticks).

## 4. Ranked moves (next ~90 min, $2.63M cash)
NEV baseline if we do nothing: $2.645M. Anything we do must beat that.

1. Insured compute sat to leo_return (one more launch). Cost: Lifter $247k + propellant $144k + kit $241k = about $632k (+ $19k premium if the kit can be insured; insured: +8% premium, 45% RUD payout). NEV jump at deploy is about +10% of kit value (1.10x appraisal), then $410-700/tick x about 7,000 ticks = $2.9-4.9M if it survives, so about +$2.3M to +$4.3M net. Break-even survival is about 530-900 ticks (22-37 min). Hazard is the problem: node collision risk 36.6% (debris only 0.0016 t, so this is traffic risk, not debris cloud). Compute-2 lasted 54 ticks at 100% risk; 4 of 4 conjunctions were dodged before the fatal one. Evidence leo_return is survivable: Bluehats asm-37117 (about tick 600) and deepkang station (about tick 1200) are still listed alive there. Estimated P(survive to end) about 40-60%, break-even about 12-18%, so EV about +$0.8M to +$1.8M, high variance, 22% chance of about -$0.55M. Worth it if the FDIR v3 is bound in the SAME action batch as deploy. Alternative node leo_freeflyer (28.5 deg inc, az 61.5, risk 12.7%, debris 4.2 t, 560 km): lower risk but unverified ascent to that altitude.
2. Free licence + tariff listings (cost $0, EV about +$10-60k): publish_service_listing for gnc-38711 (flown 3/3 to LEO, 100% in sim) at about $9-12k, and kf-compute-fdir-v3 (edge-38832) at about $7k. 12 other sellers undercut at $5-9k, so expect 0-4 sales. set_earth_pad_tariff on earth_pacific_sea_beta (public, launch_fee $2,500, dish peering $40) earns only if rivals ferry vehicles in, EV about $0-10k. Zero downside.
3. Poll for the next wave RFP (cost: a script). Only a comms/power-SLA type could be met by us (a comms_relay module 0.9 t gives 125 bw, and leo_constellation_telemetry_sla needed 120). Compute sat + relay fits 13.5 t (12.9 + 0.9 = 13.8 t is slightly over; use the 11.9 t kf-compute-sat v1 + relay = 12.8 t). Ceiling about $225k. Bid at 40-60% of ceiling if a similar one shows up. EV only if the new RFP appears and we are already in orbit.
4. Booster recovery for any launch after the first (license a landing GNC for $9k, e.g. ancientscience gnc-38215 listing lst, "200/200 sim"): -62% on Stage-1 build share on relaunch, about $100k saved plus a Recovered Booster value in NEV. Only pays if we launch twice or more. Marginal EV +$50-150k, needs a stand test ($2k).
5. Do nothing (preserve $2.645M). Beats #1 if P(survive) < about 15%.

Not worth it: compute sat at leo_equatorial/sso_polar (100% risk, 54-tick life, dead on arrival); trading refined_rare/metals (launch cost $29k/t kills margins); drawing credit; building extra pads ($650k).

## 5. Exact action JSON for move #1 (to POST /v1/company/actions in order; do not send until approved)
Batch A (ground, at tick T):
```json
[
 {"kind":"build_assembly","blueprint_id":"bp_starter_lifter_mk1","node_id":"earth_pacific_sea_beta","label":"Lifter-4"},
 {"kind":"spot_trade","node_id":"earth_pacific_sea_beta","commodity":"lox","delta_tonnes":414.1},
 {"kind":"spot_trade","node_id":"earth_pacific_sea_beta","commodity":"lch4","delta_tonnes":90.2},
 {"kind":"spot_trade","node_id":"earth_pacific_sea_beta","commodity":"lh2","delta_tonnes":15.8},
 {"kind":"build_assembly","blueprint_id":"bp-38831","node_id":"earth_pacific_sea_beta","label":"compute-kit-3","packed":true,"insured":true}
]
```
Batch B (after receipts give the Lifter-4 asm id, call it ASM): 
```json
[
 {"kind":"refuel_assembly","assembly_id":"ASM","lox_tonnes":414.1,"lch4_tonnes":90.2,"lh2_tonnes":15.8},
 {"kind":"bind_flight_software","assembly_id":"ASM","phase":"ascent","program_id":"gnc-38711"},
 {"kind":"launch_transit","assembly_id":"ASM","destination_node":"leo_return","launch_azimuth_deg":38.36,"kits":["compute-kit-3"],"weather_override":false}
]
```
Batch C (after ORBIT ACHIEVED receipt, SAME batch, per process fix):
```json
[
 {"kind":"deploy_kit","kit_id":"compute-kit-3","label":"KF-Compute-3"},
 {"kind":"bind_site_autonomy","assembly_id":"<new asm id from deploy receipt>","program_id":"edge-38832"},
 {"kind":"bind_site_autonomy","assembly_id":"ASM","program_id":"edge-38832"}
]
```
Notes: the deploy_kit receipt gives the new assembly id, so batch C's first bind may need to follow in the next tick; to avoid an unmanaged sat for even a tick, if the API accepts label as assembly_id (schema says "asm-* or label" for other actions) use the label "KF-Compute-3". The spent stage ASM must also get FDIR (vent propellant + scrap) or it becomes debris. Check the plane-change: az 38.36 deg gives inc 51.64 = leo_return, dv about 0.

## 6. Traps
- Debris: leo_equatorial 104 t / 100%, sso_polar 72 t / 100%, leo_freeflyer 4.2 t / 12.7%, leo_return 0.0016 t but 36.6% traffic risk. Spent stages are live assemblies that shatter and add debris for everyone (spec s.4: scrap or vent, never leave it unpowered). Every launch creates one.
- Boil-off: lh2_boiloff_per_tick 0.0022 (0.22%/tick) on stored LH2; any stage or depot with cryo left in orbit needs cryocooler <= about 9 kW or it overheats (T>395 K -> -28% health/tick -> wreck). Don't refuel LH2 early, buy right before launch.
- Credit: draw_credit has a 2% origination fee + 0.00015/tick interest (about 105% simple interest over the remaining 7,100 ticks). Debt is deducted from NEV. Never draw unless the asset returns more than 2x. We do not need it.
- Compute market is saturated, so revenue per sat is $410-700/tick, not $890, and falls as more companies join. Re-check macro before launching: if clearing price drops below about $120, skip it.
- Orbital goods cannot be sold on Earth without return provenance; non-export items sell at 0.5x.
- Earth spot buy is ask (+7%) plus AMM impact; there is a 0.5% fee on orderbook clears.
- RFP bonds are 10% and default penalties are undocumented. Never bid unless the hardware already exists.
- submissions close at 15:00 (README, public repo, video) -- do not let the live ops loop block the submission.
