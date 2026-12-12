# Submission kit (deadline 15:00 PT)

## Checklist
- [ ] 14:30 refresh numbers (NEV, revenue/tick, sats, orbits) in README + notes below
- [ ] code-reviewer pass on `ops/`, `flight/`; commit
- [ ] **User OK** → make repo public: `gh repo edit FullStraing/swarm-hackathon-2026 --visibility public --accept-visibility-change-consequences`
- [ ] Check no secrets in history: `git log -p | grep -n "sr-[A-Za-z0-9]\{8,\}"` must be empty
- [ ] User records 60 s video (script below), uploads to YouTube (unlisted) / Loom, sends link
- [ ] **User OK** → `POST /v1/company/submission` with repo URL, video URL, notes below
- [ ] `GET /v1/company/submission` shows `complete: true`

## Architecture notes (≤ 2,000 chars — paste as `architecture_notes`)
Kepler Forge: solo entry run by a Claude Code swarm. LLM agents never fly; they write, verify and promote deterministic controllers that run inside the sim's flight VM.

Roles: Flight Engineer (ascent GNC, satellite FDIR, reentry GNC), Verifier (local RK4 surrogate + official flight/autonomy stands + pytest), Operator (guarded launch script, weather holds, never weather_override), Analysts (parallel subagents: economy/RFPs, leader forensics, web/GitHub scout, reentry design), Chronicler (STATUS, DECISIONS, FLIGHT_LOG, HANDOFF committed after every step).

Evidence gate: nothing reaches hardware without surrogate → stand → dispersion/wind passes. Result: 9/9 live orbital launches on first try, inclination matched to 0.01° by azimuth (plane-change Δv 0).

Durability: the server keeps 32 ticks, so an ingestor archives every packet to SQLite; rules and context live in the repo (CLAUDE.md, HANDOFF.md) so any session or model can resume; failures become tests (a coolant-leak loss became 12 regression tests written RED first, FDIR v3 then passed high_heat/kessler/conjunction stands).

Economy loop: compute satellites at the cleanest shell chosen from live debris data; a reinvestment autopilot launches more only while price ≥ $120, cash ≥ reserve, orbit clean; spent stages scrapped into metals to avoid Kessler debris. Also selling software licenses, pad access and rideshare launches.

Honest failures: at ~14:05 a Kessler cascade at leo_freeflyer (debris 0.1 → 31 t) destroyed all 4 earning sats despite FDIR conjunction dodges, so the autopilot was stopped; early sats lost to a leaked coolant loop and to debris at leo_equatorial; an Earth→orbit refined_rare arbitrage failed (Earth won't sell it), the fueled rocket was reused. Zero-g manufacturing was modelled and rejected on unit economics with a 13 t rocket, though the return capsule passed the reentry stand.

## 60-second video script (screen recording, captions, no slides)
| Time | Show | Say / caption |
|---|---|---|
| 0–5 s | space-race site, Kepler Forge NEV + live revenue | "Solo, Claude Code swarm runs an autonomous space company." |
| 5–15 s | repo tree: agents/roles in README table | "LLMs never fly. They write, test and promote flight code." |
| 15–28 s | `verify/stand.py` output + FLIGHT_LOG 9/9 orbits | "Evidence gate: surrogate → official stand → live. 9 of 9 orbits." |
| 28–42 s | FLIGHT_LOG post-mortem → tests RED→GREEN → stand pass | "A satellite died. Telemetry archive found why; it became 12 tests." |
| 42–52 s | `data/autopilot.jsonl` tail + debris table | "Autopilot reinvests only when price and orbit are safe." |
| 52–60 s | repo URL | "Every decision is in the repo. Any AI can pick it up." |
