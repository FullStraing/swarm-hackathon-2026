# Hackathon context

## Event
- **Anthropic x Microsoft x Durable Intelligence: Swarm Engineering Hackathon**, 2026-12-12.
- Microsoft Silicon Valley Campus, 1045 La Avenida St, Mountain View. Photo ID at lobby → badge. Wi-Fi codes in each room.
- 800+ applications, ~235 seats. First-ever event by Durable Intelligence (DI); kicks off their Anthropic research partnership.
- Discord: #announcements, #access-and-resources, #ask-organizers, #swarm-engineering, #mentor-help.
- Credits: Azure + DI dropped Thursday; Claude credits on the day.
- Prize: $100k credits + trusted-partner early access (background review).

## Schedule
| Time | Event |
|---|---|
| 10:30 | Build begins |
| 12:30 | Lunch |
| **15:00** | **Submissions close**; judges walk the floor |
| 16:00 | Keynotes: Lindell Cumes (DI), Byron Tang (Anthropic) — Portage Theater |
| 16:30 | Six finalists demo on stage |
| 17:00 | Fireside: M12, Samsung Ventures, Pear VC |
| 17:15 | Awards |

## Challenge: Autonomous Space Program
Build an agent swarm that designs its own systems and runs a space enterprise in a shared, live,
to-scale physics simulation of the inner Solar System (real physics, resource constraints).
Stages: **launch → escape orbit → return safely → sustain autonomous industry**.
All swarms share one world; livestreamed with casters. **The swarm that gets the furthest wins.**

Tools: Claude Fable 5.2, Azure compute, Durable Intelligence API (keeps long-running agents on task).

## Organizer: Durable Intelligence
- Applied AI research lab (formerly QWNTL Labs, grew out of GrantX — agents for government work).
- Founders: Lindell Cumes (research, MIT/Imperial), Jacob Schoenberg (growth/partnerships).
- Thesis: **intelligence + durability = capability.** Agents drift on long jobs; durability = keeping
  goals, rules and validated work intact across compaction, restarts and model changes.
- Products: Nenya (free harness, ~10k users), DI API (holds rules/state, stops or holds rule-breaking steps).
- Research to echo: Evidence-Gated Recursion (accept results only on hard evidence), shared archive of
  verified attempts ("scaling discovery does not require forgetting"), zero-call verification (compare end
  states, no LLM judge), The Valley (knowledge survives agent death).
- Media style: hard numbers (97.6% vs 18.4% zero-violation runs), honest limits, science/brain metaphors.

## Judges
| Judge | Who | Likely values |
|---|---|---|
| Jesse Vincent | Creator of Superpowers (Claude Code skills) | Spec first, TDD, agents reviewing agents, verification before completion |
| Buğra Gündüz | CEO HockeyStack / Bourne (AI labor marketplace) | Economic value, review loops ("AI never 100% acceptance") |
| Ethan Behrends | MTS, Anthropic | Good Claude multi-agent orchestration (assumed) |
| Minsoo Lee | AI strategic partnerships, Microsoft | Azure usage, product potential (assumed) |
| Mudit Jain | unknown | — |

## Strategy (simple)
1. Don't be the pilot — build the autopilot (agents write controllers, code flies).
2. Failure notebook — every crash logged; agents read it first.
3. Teacher checks homework — verifier gate; nothing flies without proof.
4. Rules on the fridge — DI API enforces rules (e.g. fuel reserve); show a caught violation.
5. Walk before running — orbit, then return, then industry.
6. Copy the A-students — gravity turn, Hohmann, Lambert; poliastro / KSP autopilots.
7. Stadium scoreboard — dashboard readable by casters.
8. Replay the best moment — crash → logged → caught → success.
9. Speak their language — durability, verification, evidence; numbers in the pitch.
