# Status

_Last updated: 2026-12-12 13:21 PT_

## Money (watch this)
- NEV $2.87M (start $4.16M). Cash $2.63M. Compute revenue so far $25k (~$690/tick while a sat is alive).
- Spent: 3 rockets $741k, propellant ~$405k, 2 compute sats $470k, stand runs ~$15k.
- Rule from now on: no launch unless the destination node is survivable (debris < 1 t) and the payload FDIR passed the stand.

## Where things are
- 14:50: **SUBMITTED** (complete: true). Repo public: https://github.com/FullStraing/swarm-hackathon-2026 · video https://youtu.be/pXtjiGx1hvQ · notes 1,882 chars. Finalist demos 16:30.
- 14:45: Kessler cascade at leo_freeflyer (31 t debris) destroyed all 4 sats (ticks 4418–4528). Autopilot stopped. NEV $1.38M, cash $1.08M. Demo video rendered by video/make_video.py. Submitting.
- 13:55: 4 sats at leo_freeflyer, $1,424/tick, NEV $1.67M, cash $0.70M, compute price ~$100 (autopilot holding at <$120). Rideshare listing lst-41598. See docs/STRATEGY.md update.
- 13:42: Reentry capsule verified on stand (5/6, $12k). Zero-g lane parked (unprofitable with Starter Lifter). Autopilot written (ops/autopilot.py), pending user OK to run unattended.
- 13:37: 4 sats (Compute-4/5/6 at leo_freeflyer healthy, Compute-3 at leo_return 0.52). Revenue $1,856/tick. NEV $1.43M, cash $0.58M. Compute price $149 and falling → paused. Reentry-capsule agent running (zero-g biopharma lane).
- 13:21: 2 sats earning ~$1,040/tick: KF-Compute-4 at leo_freeflyer (healthy), KF-Compute-3 at leo_return (debris 12 t, health 0.915). NEV $2.00M, cash $1.54M. Next sat only if freeflyer stays clean ~100 ticks.
- 13:15: KF-Compute-3 alive at leo_return (health 1.0, ~$690/tick). NEV $2.28M, cash $2.03M. Breakeven ≈ 535 ticks (~22 min).
- 3 successful orbital launches (100% ascent success, verified program gnc-38711).
- KF-Compute-1 lost (coolant leak → thermal runaway). Fixed in FDIR v3 + 12 regression tests.
- KF-Compute-2 and Lifter-3 destroyed by debris at leo_equatorial (tick ~2736). No live assets. NEV $2.645M (all cash).
- Spent stages are liabilities in LEO (unpowered hulks get shattered and feed debris).

## Node survey (12:58)
| node | debris t | collision % |
|---|---|---|
| leo_equatorial | 94.9 | 100 |
| sso_polar | 81.5 | 100 |
| leo_freeflyer | 8.6 | 26 |
| **leo_return** (400 km, 51.64°) | **0.03** | 35 |
| meo_ring | 0.3 | 3 (out of reach with a 13 t payload) |

## Next (pending user decision) — see docs/STRATEGY.md
0. Recommended: beamed-power sat (2x solar_power_transmitter) to leo_return, ~$665k, ~$1.1k/tick.
1. Option A: one more compute sat to leo_return (az 38.4°), cost ≈ $630k, sat value counts 1.10× in NEV, breakeven ≈ 530 ticks (~22 min real), upside ≈ +$5M by match end.
2. Option B: stop spending, keep NEV, focus on submission.
3. 14:30 hard stop: README, public repo, 60 s video, POST submission.

## Reentry research (agent) - done
- `bp-40054` kf-return-capsule-v1 + `flight/reentry.py` verified on stand (success on 5 of 6 runs; the failure was a mass over-chute-limit run, fixed by keeping total mass <= 14 t). See `docs/research/reentry.md`. Spent $12,000 on stand runs.
