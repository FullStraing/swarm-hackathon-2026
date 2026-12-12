# Banjo Aeronautics (co-36927) money engine (public GET data only, ticks 2834-2935)

## Observed series (Banjo row, /v1/leaderboard)
| tick | NEV | off-earth assets | contracts |
|---|---|---|---|
| 2162 | 25.4M (given) | | 2 |
| 2560 | 31.3M (given) | | 2 |
| 2834 | 35.357M | 3.7675M | 2 |
| 2854 | 35.771M | 3.7662M | 2 |
| 2896 | 36.625M | 3.7636M | 2 |
| 2925 | 37.207M | 3.7618M | 2 |
| 2935 | 37.407M | 3.7612M | 3 |

- Growth: 2162-2560 ~14.8k/tick; 2834-2935 ~20.2k/tick (steady, +/-0.3k, no jumps).
  Smooth line = continuous revenue, not lumpy contract payouts. Contract #3 completed
  at ~2930 with no visible NEV step.
- Assets are flat (3.77M, drifting down ~55/tick): Banjo is NOT reinvesting. Profit
  piles up as cash. Cash is ~90% of NEV (about 33.6M of 37.4M); assets ~10%.
  (Cash / revenue lines are redacted on public rows, so the split is inferred as NEV
  minus off-earth assets.)
- Capital efficiency: 20.2k / 3.77M = 0.54% per tick, payback ~185 ticks (~8 min
  real). Ad Astra: ~6.4k/tick on 1.40M assets = 0.46%/tick. Ours: ~690/tick on a
  ~235k sat = 0.29%/tick, and our sat is debris-damaged. So Banjo = Ad Astra
  economics at ~2.7x the capital, with sats that survive.
- Money comes from the Earth demand sectors, not from other teams: sum of all other
  teams' NEV is flat (234.1M -> 234.4M over ticks 2912-2925) while Banjo gains
  20k/tick. Whole-world NEV rises by ~Banjo's gain.
- NOT the source: RFPs (rfp_wins 0; all RFP payouts $225k-1.25M, winners are
  co-36899 / co-36912); market trades (recent_trades empty, no Banjo orders); P2P
  listings (Banjo only lists a $5k messenger and a $40/query "data lake" at
  banjo-lake.redpebble-...azurecontainerapps.io; that cannot yield 20k/tick);
  booster recovery (0); utility revenue (public row shows 0 but all rows are redacted).
- Likely line: orbital_compute and/or beamed_power (both are continuous macro-sector
  revenue; macro world supply x price: compute 332 x $197 = ~65k/tick, beamed
  ~57-73 MWh x $350-373 = ~21-25k/tick). Banjo's 20k/tick fits ~30% of compute or
  ~all of beamed. Cannot be distinguished from public data (revenue fields redacted,
  /v1/map/public hides assemblies/power_beams; /v1/spectator and /v1/broadcast are
  admin-only). Treat as unconfirmed.

## Market state (macro)
- orbital_compute: saturation 3.3 (supply 332 vs demand cap 101), price $190-198 vs
  base $620 => oversupplied, new compute sats earn little at the margin.
- beamed_energy: saturation 0.43-0.57 (supply 57-73 vs cap 128), price $350-373 vs
  $480 base => headroom. GEO coupling 1.00, MEO/SSO 0.88, LEO 0.62 x eclipse.
- rare_metals / zero_g_manufacturing: supply 0 (price at base $105k/t, $175k/t). Untapped.

## Other public intel
- GitHub: found only unrelated repos plus rishabhcli/rocketx (team notes: "compute is
  crowded, consider beamed-energy or rare-metals lane") and Caleb0796/magicals-space-race.
  No Banjo repo found (search for "banjo", "Banjoberg", co-36927 returned nothing).
  Other teams sell ascent/landing GNC and compute-site FDIR on P2P listings for 5-30k.
- Website JS only calls /v1/event, /v1/map/public, /v1/market/macro, /v1/leaderboard
  publicly; everything else is admin or team-token.

## Recommendation (copy + counter)
1. Copy the shape, not the mystery: continuous infrastructure revenue at ~0.5%/tick
   ROI beats everything else. Payback ~185 ticks leaves >7000 ticks to compound;
   Banjo does not reinvest, we should (reinvest cash into more income assets each
   cycle).
2. Avoid more LEO compute (saturation 3.3, price already -68%). Prefer
   solar_power_transmitter (beamed_energy): headroom in demand, and GEO/MEO/SSO coupling
   0.88-1.0 vs LEO 0.62. Needs a reachable high orbit (our 13 t payload can't reach
   meo_ring; check Heavy-A design bp-37244 listed by co-36931, 29.6 t, $7.2k, plus
   Heavy-A autopilot gnc-37279 $9.5k).
3. Keep sats alive: debris at leo_equatorial / sso_polar is ~100% collision risk; use
   leo_return (0.03 t) or a higher shell, buy tested site FDIR (edge-38218 $7k,
   compute_site_v1c $8k).
4. Scale count at the best node rather than polish one sat: Banjo's 3.77M is ~16 of
   our 235k sats; the gap to us is roughly 30x income, mostly just fleet size plus
   survival.
5. Re-poll /v1/leaderboard every ~100 ticks: if Banjo's assets jump, they started
   reinvesting; if NEV slope changes, a satellite was lost/added.

Projection if Banjo stays at 20.2k/tick: ~37.4M + 20.2k x 7145 = ~182M at tick 10080.
Catching up on NEV is not realistic; target 2nd place (Ad Astra ~5.8M, +6.4k/tick,
projected ~51M).
