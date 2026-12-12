# Kepler Forge — an evidence-gated autonomous space company

Solo entry, **Swarm Engineering Hackathon** (Anthropic × Microsoft × Durable Intelligence), 2026-12-12.
Space Race: a real-scale shared solar-system sim where every rocket and satellite ships with an empty
Python-subset flight computer. Nobody flies by hand.

## Results
- **3 / 3 live launches reached orbit** on the first try, each one gated by a local physics surrogate
  and the official $2,000 qualification stand (6 / 6 stand passes, incl. 40 m/s wind shear and dispersions).
- Equatorial home pad + azimuth 87.5° → orbit inclination matched to 0.01° (plane-change Δv = 1 m/s).
- First orbital-compute revenue; one satellite lost to a coolant leak, root-caused from our own telemetry
  archive within minutes and fixed with regression tests (see the post-mortem in `docs/FLIGHT_LOG.md`).

## How the swarm works
| Agent | Owns | Gate |
|---|---|---|
| Flight Engineer | `flight/ascent.py`, `flight/compute_site.py` | VM lint + local tests |
| Verifier | `verify/surrogate.py`, `verify/stand.py`, `tests/` | Nothing is uploaded without a stand pass |
| Operator | `ops/` — actions, launches, weather holds | Waits for `clear`; never `weather_override` |
| Chronicler | `STATUS.md`, `docs/DECISIONS.md`, `docs/FLIGHT_LOG.md` | Every step committed |
| Analysts (parallel subagents) | `docs/research/` — economy, leader forensics, web | Read-only; numbers + evidence |

**Durability by design** (the organizer's thesis, applied):
1. **Shared memory that outlives agents** — the server keeps only 32 ticks; `ops/ingestor.py` archives every
   packet to SQLite, so any agent (or a new model) can reconstruct what happened.
2. **Evidence-gated promotion** — a program only reaches hardware after surrogate → stand → (dispersion/wind) passes.
3. **Rules that survive context loss** — `CLAUDE.md`, `HANDOFF.md`, `docs/DECISIONS.md` are re-read by every session.
4. **Failures become tests** — the live coolant-leak loss became 12 regression tests (written RED first).

## Run it
```bash
bash scripts/set_token.sh          # paste the sr- team token (stored in .env, gitignored)
nohup python3 ops/ingestor.py &    # start the telemetry archive
python3 verify/stand.py flight/ascent.py 7    # stand-test with dispersion seed 7
python3 -m venv .venv && .venv/bin/pip install pytest && .venv/bin/python -m pytest -q
```

Continuing on another machine or with another AI: read `HANDOFF.md`.
