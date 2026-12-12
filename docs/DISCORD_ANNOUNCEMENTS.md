# Discord #announcements — full digest (read 2026-12-12 12:35 PT)

Channel has 6 messages total. #access-and-resources mirrors the same posts.

1. **Dec 9, lindell-durable — Official site live:** https://mntnview-hack.durableintel.com/
2. **Dec 10, rjygraham (Microsoft) — Azure head start:** template repo
   https://github.com/rjygraham/Systems-of-Intelligence (Azure free trial, team Entra users,
   `hack-rg`, recommended services, MCP servers: Microsoft Learn + Azure MCP; dev container / Codespaces).
3. **Dec 11, lindell-durable:** @everyone ping for the Azure repo.
4. **Dec 11, Conrad (Anthropic) — Claude starter pack:**
   - Orchestrate subagents at scale (up to 1,000 subagents, 16 parallel default, up to 256):
     https://platform.claude.com/cookbook/claude-agent-sdk-08-dynamic-workflows ,
     https://code.claude.com/docs/en/workflows
   - Make credits last — big model plans, cheap models execute:
     https://platform.claude.com/cookbook/managed-agents-cma-plan-big-execute-small ,
     https://platform.claude.com/docs/en/managed-agents/workflow-runs
   - Keep agents on track in long runs (memory, compaction, tool clearing):
     https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools
   - Agents check their own work: https://platform.claude.com/cookbook/managed-agents-cma-verify-with-outcome-grader
   - Prompting Fable 5.2: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
   - Create a Console account at platform.claude.com; set model to `claude-fable-5-2`.
5. **Dec 11, rjygraham:** setup scripts updated (resource provider registration), idempotent; Codespaces supported.
6. **Dec 12 10:02, lindell-durable:** #announcements and #ask-organizers are mainline today.
   **Event links: https://space-race.durableintel.com/ (the simulation) and https://mntnview-hack.durableintel.com/**

## Event site facts (mntnview-hack.durableintel.com)
- $1,200 credits per team: Anthropic $500 (Fable 5.2 + Claude Code), DI API $500, Azure $200 — codes dropped in Discord at check-in.
- Shared REST + WebSocket physics server; 3D broadcast. Blank Python-subset flight computers — **your code flies the hardware**.
- 50 Earth spaceports with weather; custom vehicles; nuclear/electric only in vacuum (assemble in orbit).
- Player-run economy: Earth buys beamed power, orbital compute, returned metals. No NPC supply off Earth.
- Server keeps only a short rolling window — **save the stream locally** or lose history.

## Space Race server facts (live check 12:35 PT)
- `GET /v1/event`: registration **open, no passcode**, 63 companies, tick 2162 / 10,080, 2.5 s real per tick
  (8.64 sim hours), ~7-hour match ≈ 10 sim years → match outlives the 15:00 deadline; keep the company running (Azure).
- **Scoring: Net Economic Value (NEV) at match end.** NEV = cash + escrow + 1.10× active off-Earth infra + fleets/boosters/pads + stockpiles − debt.
- Leaderboard at 12:35: #1 Banjo Aeronautics $25.4M; **everyone else ≈ $4.16M (nobody else has flown yet).**
- **Submission (required):** public GitHub repo + public ≤60 s demo video + optional architecture notes (≤2,000 chars),
  via website console or `POST /v1/company/submission` with the `sr-...` company token.
- Full API reference: `docs/reference/space-race-api-v18.3.md`; schema: `docs/reference/space-race-schema.json`.
