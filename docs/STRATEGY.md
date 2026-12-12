# Strategy (synthesis of 3 parallel analyst agents, 13:05 PT, tick ~2976)

Sources: `docs/research/economy.md`, `docs/research/leader.md`, `docs/research/web.md`.

## Where we stand
- NEV **$2.645M** (start $4.16M), all cash, no assets alive, rank ~54 / 67.
- Proven: ascent program gnc-38711 (3/3 live orbits, 6/6 stand), FDIR v3 edge-38832 (3/3 autonomy scenarios, 12 tests).
- Lost: 2 compute sats + 3 spent stages, all at leo_equatorial (debris graveyard).

## What the leader does (Banjo, NEV ~$37M)
- Smooth **~$20.2k/tick** income, no steps → continuous infrastructure revenue from **Earth demand**
  (beamed energy and/or orbital compute), not RFPs (0 wins), not trades, not other teams.
- ~90% of NEV is cash; only ~$3.8M of assets → **~0.54%/tick return on assets**, payback ~185 ticks.
- They do not reinvest. Projection at match end ≈ $180M → uncatchable. **Realistic target: 2nd place** (Ad Astra projects ~$51M).

## Market facts (live)
| Sector | Clearing price | Base | Saturation | Verdict |
|---|---|---|---|---|
| orbital_compute | $185 / PFLOP-tick | $620 | 3.63 (oversupplied) | avoid more compute |
| **beamed_energy** | **$373 / MWh** | $480 | **0.44 (headroom)** | **best lane** |
| rare_metals | $105,000 / t | — | 0 supply | needs off-Earth mining (too slow for us) |
| zero_g_manufacturing | $175,000 / t | — | 0 supply | needs return capsule + fab (too slow) |

RFPs: all current bid windows closed; new `wave_rfp_*` appear ~every 400 ticks with ~150-tick bid windows —
poll and bid only on comms/power SLAs we can meet. Bond 10% escrowed (NEV-neutral), forfeited on default.

## Orbits
| Node | Debris t | Risk % | Use |
|---|---|---|---|
| leo_equatorial / sso_polar | 80–95 | 100 | never |
| **leo_return** (400 km, 51.64°, ISS hub) | **0.002–0.03** | ~36 (traffic, evadable) | target; rival assets alive there 1,700+ ticks |
| meo_ring / geo_ring | 0.3 / 2.3 | 3 / 4 | better coupling (0.88–1.0) but out of reach with our 13 t payload |

## Ranked moves
1. **Beamed-power satellite to leo_return (recommended).** frame_orbital + 2× solar_power_transmitter (420 kW gen each)
   + radiator ≈ 11.6 t, kit ≈ $275k + launch ≈ $390k (+8% insurance). Estimate per sat: 2 × 420 kW × 8.64 h × 0.62 LEO
   coupling × ~0.66 sunlit ≈ 3.0 MWh/tick × $373 ≈ **$1.1k/tick** (≈ 2.7× our compute sat's real $410/tick).
   Break-even ≈ 350 ticks (~15 min real). ~7,000 ticks left → upside ≈ +$5–7M if it survives and prices hold.
   Unknowns: exact beaming coupling/target in LEO; verify first tick of revenue before a second launch.
2. **Free money, zero downside:** publish `gnc-38711` (ascent) and `edge-38832` (FDIR) as P2P software listings
   (rivals sell similar code for $5–30k), set a public pad tariff.
3. **Reinvest income into more beamed sats** at leo_return as long as price > ~$250/MWh (Banjo doesn't reinvest).
4. **Keep the company alive after 15:00:** Azure Container Instances, restart policy Always (commands in `docs/research/web.md`).
5. Insured compute sat to leo_return: EV +$0.8–1.8M but compute is saturated — dominated by move 1.

## Durability rules learned (apply to every launch)
- Survey `/v1/catalog nodes[*].orbital_debris_t` before choosing an orbit.
- `deploy_kit` + `bind_site_autonomy` in one batch; bind FDIR to the spent stage too, or scrap it.
- Insure kits (`insured: true`, 45% payout on loss).
- Never `weather_override`; never let an assembly sit unpowered.

## Submission (14:30 hard stop)
Public repo + 60 s video (shot list in `docs/research/web.md`: live NEV → swarm roles → evidence gate → failure
→ fix with tests → result) + architecture notes. Competitor repos for comparison: oneyearhackathon/ARC,
rishabhcli/rocketx, PhongCT1105/microsoft-hackathon.
