# Implementation Plan: Space Race solo company (DRAFT — awaiting approval)

## Requirements
- Score = Net Economic Value (NEV) at match end (~17:30). Submission (public repo + ≤60 s video) by 15:00.
- Start: $4M, 0 propellant, 1 dry Starter Lifter Mk-I, no flight software. 62/63 companies have not flown.
- Goal: first orbit fast with verified flight code, persisted telemetry, visible swarm structure, submission.

## Swarm (Claude Code subagents, files as shared memory)
| Role | Job | Writes |
|---|---|---|
| Flight Engineer | Writes `step()` GNC programs | `flight/*.py` |
| Verifier | Local RK4 surrogate → flight stand; gate: nothing uploads without a pass | `verify/`, `docs/FAILURES.md` |
| Ops | Stream ingestor → SQLite, buys propellant, launches, watches weather | `ops/`, `data/` |
| Chronicler | STATUS / DECISIONS / FAILURES, commit + push | `docs/` |

## Phases
### Phase 0 — Connect (12:45–13:00)
- Create company → `sr-` token in `.env` (gitignored). `claude mcp add spacerace`.
- `whoami`, `/v1/catalog` (Starter Lifter specs, home spaceport, azimuth corridor, prices).
- Start background ingestor: WebSocket/HTTP stream → SQLite (server keeps only 32 ticks).

### Phase 1 — Local surrogate + ascent program (13:00–13:40)
- Port published 0.5 s polar RK4 equations (atmosphere, drag, Isp/backpressure, Q/heat/g limits, auto-SECO) to `verify/surrogate.py` — free unlimited tests instead of $2,000 stand runs.
- Ascent `step()`: vertical rise → linear pitch-over → Q-limited throttle → stage sep on empty → fairing jettison above 110 km → horizontal burn to raise periapsis ≥145 km. Stay within 4,000 ops/step.
- Tests: surrogate reproduces orbit on nominal + a few dispersions.

### Phase 2 — Verify and fly (13:40–14:05)
- Flight stand: ≤5 runs (≤$10k), deterministic first, then 2 dispersion seeds. Log every failure.
- `upload_flight_software` + `bind_flight_software`, `spot_trade` propellant, `launch_transit` → `leo_equatorial` on clear weather.
- Confirm via `action_receipt` + `whoami` (`earth_orbit_achieved`).

### Phase 3 — NEV boost (14:05–14:30), pick by catalog prices
- Option A: booster recovery program (−62% stage-1 cost on relaunch).
- Option B: second launch carrying an orbital asset (solar / compute) — off-Earth infra counts 1.10× in NEV.

### Phase 4 — Submit (14:30–14:55)
- README + architecture notes (≤2,000 chars), make repo public (user OK), 60 s video (broadcast + logs), `POST /v1/company/submission`.
- After 15:00: keep ops loop running on laptop (Azure if time allows) until match end.

## Risks
- HIGH: failed live launch loses the only vehicle and cash → surrogate + stand gate before any live launch.
- HIGH: time (2h15m) → Phase 3 is optional; Phase 4 starts at 14:30 no matter what.
- MEDIUM: weather scrub at home pad → never use `weather_override`; wait or re-time.
- MEDIUM: solo participation rule → ask #ask-organizers in parallel.
- MEDIUM: VM limits (Python subset, no try/except, 4,000 ops/step) → compile errors on stand are free ($0).
- LOW: token leak → `.env` only, never committed (repo goes public).

## Complexity: HIGH for the time available; minimum shippable = Phases 0, 1, 2, 4.
