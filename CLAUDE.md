# Swarm Engineering Hackathon — instructions for every Claude session

Solo entry. Deadline: **submissions close 15:00 PT, 2026-12-12**.

## Before doing anything
1. Read `STATUS.md` (where we are, what is next).
2. Read `docs/CONTEXT.md` (hackathon facts, judges, organizer, strategy).
3. Read `docs/DECISIONS.md` (decisions already made — do not re-litigate).

## After every meaningful step
- Update `STATUS.md` (done / in progress / next / blockers, with time).
- Append new decisions to `docs/DECISIONS.md` with time and reason.
- Commit and push: `git add -A && git commit -m "<type>: <what>" && git push`.

## Working rules
- Use everything-claude-code skills: `/plan` before building, `/tdd` for core logic,
  code-reviewer agent after writing code.
- LLM agents never fly the rocket in real time: they write, verify and promote
  deterministic controllers. Only verified code reaches the shared sim.
- Every failure goes into the failure log (the swarm's shared memory).
- Never commit secrets. Keys live in `.env` (gitignored).
