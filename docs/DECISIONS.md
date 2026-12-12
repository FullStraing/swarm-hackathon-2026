# Decisions log

| Time | Decision | Why |
|---|---|---|
| 12:22 | Go solo; Claude agents are the team | Could not find a team after arriving ~2h late |
| 12:22 | Private GitHub repo holds all context (STATUS, CONTEXT, DECISIONS) | Never lose context across sessions / compaction |
| 12:22 | LLMs write and verify controllers; deterministic code flies | Sim is real-time physics; LLM latency is seconds |
| 12:22 | Priority order: orbit → return → industry | Score = how far the swarm gets; one working flight beats ten ideas |
| 12:22 | Showcase: verifier gate + shared failure log + DI API rule enforcement + live dashboard | Matches organizer research (evidence-gated, shared archive, durability) and judges' values |
| 13:07 | Pivot from compute to beamed energy | Compute price $185 (3.6x oversupplied), beamed $373 (44% loaded) |
| 13:10 | Beamed sat impossible from Earth → insured compute sat v2 to leo_return | solar_power_transmitter needs orbital shipyard + off-Earth BOM; rocket was already fueled |
| 13:12 | Scrap spent stages immediately after deploy | Unmanaged stages become debris; scrap yields metals counted in NEV |
| 13:14 | Wait ~150 ticks of survival before buying a second sat | Prove leo_return survivability before spending another ~$630k |
| 13:16 | Survey debris before every launch; pick the cleanest reachable shell | leo_return turned dirty within 10 min; debris moves |
| 13:18 | Second sat to leo_freeflyer (az 61.5°), not leo_return | 0.31 t debris / 8% risk vs 12 t / 65% |
| 13:21 | Keep ≥ $1.2M cash reserve; next sat only after Compute-4 survives ~100 ticks | user: "максимум, но без глупых поступков" |
| 13:28 | User: take more risk for big upside → reserve lowered to $400k, 2 more compute sats | each live sat ≈ +$3M over the match at current prices |
| 13:28 | Zero-g biopharma (7x input value, 0 supply) explored via reentry-engineer subagent, stand-only | 5+ unproven steps; verify before spending |
| 13:37 | Pause compute launches | price $185 → $149 in 15 min; marginal sat ≈ $460/tick |
| 13:42 | Drop zero-g biopharma lane for now | With the 13 t Starter Lifter a full cycle (shipyard + feedstock + capsule launches) nets ≈ $0; capsule bp-40054 + flight/reentry.py stay verified for later |
| 13:42 | ops/autopilot.py: reinvest into compute sats while price ≥ $120, cash ≥ $1.025M, ≥10 min apart, max 6 | company keeps compounding after 15:00 without a human |
| 13:50 | Refined_rare arbitrage attempt failed (Earth won't sell space commodities); fueled rocket reused for KF-Compute-7 | don't strand a fueled rocket; script now aborts on any failed receipt |
| 13:54 | launch_sat.py: unique labels + idempotency keys per launch | label/key reuse would mis-bind FDIR or dedup a launch |
| 13:55 | Publish launch_rideshare at $32k/t | free upside; rivals charge $26–45k/t |
| 14:50 | Repo made public and submission posted (user sent video link) | deadline 15:00; history scanned: no tokens |
