# Web research (2026-12-12)

## Public Space Race activity (other teams, public repos pushed today)
- oneyearhackathon/ARC (https://github.com/oneyearhackathon/ARC): raw REST+WS ground segment, SQLite packet store keyed (stream_epoch, seq), Kepler ephemeris + Hohmann + Lambert/porkchop in `groundseg/astro/`, local RK4 twin, VM linter, spending off by default via policy.json. Its STATE.md shows an uncontrolled Starter Lifter shattering in LEO (Kessler) at t634: do not leave craft unpowered/unautonomous in LEO.
- rishabhcli/rocketx (https://github.com/rishabhcli/rocketx): 5-person team; tick = 2.5 s, default_match_ticks 10,080, 50 teams; single-writer daemon, idempotency keys, NEV pricer, payback rows, "Called Shots" prediction ledger, Kill-It recovery demo (duplicate_actions=0), Azure Container Apps deploy (deploy/redeploy.sh). Includes a 60 s pitch outline (docs/demo-panels.md).
- PhongCT1105/microsoft-hackathon (https://github.com/PhongCT1105/microsoft-hackathon): ground recorder over wss://space-race.durableintel.com/ws/company/stream, strategy/evaluate.py (hold-cash vs repeat-solar Monte Carlo; found repeating solar pair is NEV-negative; computing price fell 56%).
- Organizers: https://x.com/Durable_Intel ; https://mntnview-hack.durableintel.com ; Lindell Cumes LinkedIn (token-level non-bypassable guardrails, "belief state detector", durability layer).
- Event page: credits $1,200/team ($500 Anthropic, $500 Durable Intelligence API, $200 Azure); credit codes, match URL, passcodes dropped in event Discord at check-in / 10:30. No public mention of "Nenya".

## Tools
- lamberthub: `pip install lamberthub` (GPLv3; numpy). poliastro is ARCHIVED (py3.8-3.10): avoid. ARC repo already has pure-numpy Lambert; own Izzo/universal-variable ~60 lines is lower risk.
- Superpowers: `/plugin install superpowers@claude-plugins-official` (or `/plugin marketplace add obra/superpowers-marketplace` then `/plugin install superpowers@superpowers-marketplace`).
- Cookbooks: plan-big-execute-small (orchestrator on big model, cheap workers, cumulative list_cost budget cap); outcome grader (`user.define_outcome` with description + rubric; stateless grader, max_iterations default 3; rubric must demand concrete evidence) : maps directly to evidence-gated verification. Dynamic workflows: fan-out + adversarial skeptic verifier.
- Microsoft template: https://github.com/rjygraham/Systems-of-Intelligence (scripts/bootstrap-team.sh, creates trial sub, 5 Entra users, rg `hack-rg`; Azure + MS Learn MCP).

## Azure: simplest persistent Python loop = Container Instances (restart Always)
```
az acr create -g hack-rg -n <acrname> --sku Basic --admin-enabled true
az acr build -r <acrname> -t ops:1 .
az container create -g hack-rg -n ops-loop --image <acrname>.azurecr.io/ops:1 \
  --registry-login-server <acrname>.azurecr.io --registry-username <acrname> \
  --registry-password "$(az acr credential show -n <acrname> --query 'passwords[0].value' -o tsv)" \
  --restart-policy Always --cpu 1 --memory 1.5 \
  --secure-environment-variables SPACERACE_API_TOKEN="$SPACERACE_API_TOKEN" ANTHROPIC_API_KEY="$ANTHROPIC_API_KEY" \
  --environment-variables SPACERACE_BASE_URL=https://space-race.durableintel.com
az container logs -g hack-rg -n ops-loop --follow
```
Alt: Container Apps with `--min-replicas 1` (rocketx approach). Persist state on Azure Files or external DB; ACI disk is ephemeral.

## Demo (60 s) shot list
1. 0-5s: one-line claim + live NEV/cash/tick on screen (real sim, not mock).
2. 5-20s: swarm view: roles, parallel workers, live action log, a launch/transfer in progress.
3. 20-35s: evidence gate: agent claims -> independent grader rejects/accepts with receipt/packet refs; archive of verified attempts.
4. 35-48s: durability: kill the worker, it resumes from log, no duplicate actions.
5. 48-57s: result number + what it learned (rule written to shared archive, reused).
6. 57-60s: repo URL. Show live logs, not slides; captions on.
Architecture notes (<=2000 chars): loop diagram in words, roles, verification gate, durability (idempotency keys, replay), cost control, results, honest failures.
