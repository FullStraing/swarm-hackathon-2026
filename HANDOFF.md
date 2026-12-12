# HANDOFF — pick this up from any AI / any machine

_Last updated: 2026-12-12 13:00 PT. Read this file first, then `STATUS.md`, `docs/CONTEXT.md`, `docs/DECISIONS.md`, `docs/FLIGHT_LOG.md`, `docs/STRATEGY.md`._

## 1. What this is
Solo entry ("Kepler Forge") in the **Swarm Engineering Hackathon** (Anthropic × Microsoft × Durable Intelligence),
Microsoft Silicon Valley, Mountain View, 2026-12-12. Challenge = **Space Race**: run an autonomous space company in a
shared real-scale physics sim. **Score = Net Economic Value (NEV) at match end** (~17:30 PT).
**Submission deadline 15:00 PT**: public GitHub repo + public ≤60 s video + architecture notes (≤2,000 chars).

## 2. Access (no secrets in this repo)
| What | Where / how |
|---|---|
| GitHub repo | https://github.com/FullStraing/swarm-hackathon-2026 (private until submission; must be made **public** before 15:00). `gh auth login` as the repo owner, then `gh repo clone FullStraing/swarm-hackathon-2026` |
| Space Race team token (`sr-…`) | Stored only in `.env` (gitignored) as `SPACERACE_API_TOKEN`. To recreate on a new machine: open https://space-race.durableintel.com → Team Console (company **Kepler Forge**) → reveal/copy the `sr-` token → run `bash scripts/set_token.sh` and paste. Never commit it. |
| Company | `co-38537`, home spaceport `earth_pacific_sea_beta` (Horizon Sea-Launch Beta, lat 0.2°, lon −120.5°, azimuth 0–180°, mfg ×1.24, propellant ×1.21) |
| Claude Code MCP (optional) | `claude mcp add --transport http spacerace https://space-race.durableintel.com/mcp --header "Authorization: Bearer $SPACERACE_API_TOKEN"` |
| Discord | Event server invite https://discord.gg/kqV6GRUrue — channels #announcements, #ask-organizers, #access-and-resources, #mentor-help |
| Credits (not claimed yet — user arrived late) | Anthropic $500, Durable Intelligence API $500, Azure $200 — codes/logins were posted in Discord at 9:30 check-in; ask in #ask-organizers |

## 3. Links
- Simulation & team console: https://space-race.durableintel.com (Live view `#/live`, console `#/console`)
- API docs: https://space-race.durableintel.com/llms.txt (local copy `docs/reference/space-race-api-v18.3.md`), schema `/v1/schema` (local `docs/reference/space-race-schema.json`)
- Event site: https://mntnview-hack.durableintel.com/
- Azure starter repo: https://github.com/rjygraham/Systems-of-Intelligence
- Anthropic cookbooks: see `docs/DISCORD_ANNOUNCEMENTS.md`
- Organizer: https://durableintel.com (research: Evidence-Gated Recursion, Dawn of Durable Intelligence)

## 4. Repo map
| Path | Purpose |
|---|---|
| `flight/ascent.py` | Verified ascent GNC `step(telem, mem)` — uploaded as **gnc-38711** (`kf-ascent-v1`). 100% orbit success (3 live, 6 stand). Use azimuth 87.5° for leo_equatorial (2.5°), **38.4° for leo_return (51.64°)**. |
| `flight/compute_site.py` | Compute-satellite FDIR `step_site` v3 — uploaded as **edge-38832**. Isolates coolant leaks, ramps duty, sheds load >340 K, evades conjunctions. |
| `verify/surrogate.py` | Local RK4 ascent surrogate from published equations (free tests) |
| `verify/vm_loader.py` | Runs VM programs locally with VM builtins + lint for forbidden syntax |
| `verify/stand.py` | Runs official $2,000 flight stand, logs to `data/stand_runs.jsonl` |
| `ops/client.py` | REST client (reads token from `.env`) |
| `ops/actions.py` | Queue actions + wait for `action_receipt` |
| `ops/ingestor.py` | Persists the 32-tick stream to `data/telemetry.sqlite` (gitignored). **Running on the user's laptop** (`nohup python3 ops/ingestor.py &`). Restart it on any new machine immediately. |
| `tests/test_compute_site.py` | 12 FDIR regression tests (`.venv/bin/python -m pytest -q`) |
| `docs/research/*.md` | Agent research reports (economy, leader forensics, web) |

## 5. Live assets & ids (13:00)
- Blueprints: `bp_starter_lifter_mk1` (rocket), `bp-38768` kf-compute-sat (2 radiators, lost), `bp-38831` kf-compute-sat-v2 (3 radiators).
- Programs: ascent `gnc-38711`; site FDIR v1 `edge-38769`, v2 `edge-38817`, **v3 `edge-38832` (use this)**.
- Assemblies (13:21): **KF-Compute-4 `asm-39630` at leo_freeflyer (az 61.5°, clean)**; **KF-Compute-3 `asm-39390` at leo_return** (now dirty, health falling) (insured, FDIR v3 bound, ~$690/tick). Hub inventory at leo_return: 21.2 t metals, 14.2 t structural_parts. Listings lst-39448, lst-39449. Blueprint `bp-39340` kf-beam-sat is NOT buildable on Earth (needs orbital shipyard).
- Launch recipe (one rocket): `build_assembly bp_starter_lifter_mk1` → `bind_flight_software` gnc-38711 → `spot_trade` lox 414.1 / lch4 90.2 / lh2 15.8 → `refuel_assembly` lox 414.07 lch4 90.2 lh2 15.73 → wait for `clearance == clear` → `launch_transit` (kits optional). Payload ≤ 12.95 t verified.
- Satellite recipe: `build_assembly <bp> packed:true label:X` → launch with `kits:[kit-id]` → **one batch**: `deploy_kit` + `bind_site_autonomy assembly_id:<label>`.

## 6. Hard-won lessons (do not repeat)
1. leo_equatorial and sso_polar are debris graveyards (~95 t, 100% risk) — anything there dies from shrapnel within ~1 min real time.
2. Unpowered/unmanaged assemblies get shattered and add debris. Bind FDIR to everything, or scrap/vent spent stages.
3. Satellites can die in ~6 ticks (15 s real) — FDIR must be bound in the same batch as `deploy_kit`.
4. Check `/v1/catalog` → `nodes[*].orbital_debris_t / collision_risk_pct` before choosing an orbit.
5. Never `weather_override`. Waiting for `clear` costs seconds.
6. The leader makes money through **contracts** (`contracts_completed`), not hardware — see `docs/research/leader.md`.

## 7. Rules for any AI continuing this
- Read `CLAUDE.md`. Update `STATUS.md` + `docs/DECISIONS.md` + commit/push after every meaningful step.
- Ask the human before spending > $250k of in-game cash, making the repo public, or submitting.
- At **14:30**: README, architecture notes, make repo public (with user OK), record 60 s video, `POST /v1/company/submission`.

## 8. Orbit selection rule (13:21)
leo_freeflyer = 560 km, inc 28.5°, azimuth **61.5°** from our pad. Check `/v1/catalog` debris right before launch; pick the cleanest of leo_freeflyer / leo_return. Public pad tariff live ($6k launch, $40 peering).

## 9. Fleet (13:37)
KF-Compute-4 asm-39630, KF-Compute-5 asm-40062, KF-Compute-6 asm-40136 (all leo_freeflyer, FDIR edge-38832); KF-Compute-3 asm-39390 (leo_return, damaged). Launch another: `python3 ops/launch_sat.py <n> <reserve_usd>`.

## 10. Background processes on the laptop (13:45)
- `ops/ingestor.py` (telemetry archive) and `ops/autopilot.py 7` (reinvestment loop, decisions in `data/autopilot.jsonl`).
- Stop the autopilot: `pkill -f ops/autopilot.py`. Restart: `nohup python3 ops/autopilot.py <next_sat_number> &`.
- Limits in the file: reserve $400k, price >= $120, >= 10 min apart, max 6 new sats.
