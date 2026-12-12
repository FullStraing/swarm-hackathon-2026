# Status

_Last updated: 2026-12-12 12:40 PT_

## Time left
Submissions close **15:00**. Match itself runs ~7h (until ~17:30) — company must keep running after 15:00.

## Done
- 12:22 Repo created, context files written.
- 12:35 Read Discord #announcements fully → `docs/DISCORD_ANNOUNCEMENTS.md`.
- 12:38 Found sim API docs (`/llms.txt`) → `docs/reference/`.

## Key facts
- Score = Net Economic Value at match end. Only 1 of 63 companies has flown. First orbit ≈ top 2.
- Start: $4M cash, 0 propellant, 1 dry Starter Lifter Mk-I on home pad, no flight software.
- Flight stand test = $2,000/run (deterministic, no dispersion seed = repeatable).
- Submission needs **public** repo + ≤60 s public video.

## Next
1. Create company → get `sr-...` token (needs user OK; token goes to `.env`, never committed).
2. Ingestor: persist stream to SQLite (server keeps only 32 ticks).
3. Ascent `step()` program → verify on flight stand → upload/bind → buy propellant → launch to `leo_equatorial`.
4. Then: booster recovery, orbital asset (solar/compute) for NEV.
5. 14:30: make repo public, record 60 s video, submit.

## Blockers / open questions
- Company not created yet (no token).
- Solo participation not confirmed with organizers.
