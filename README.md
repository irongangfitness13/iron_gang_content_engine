# Iron Gang Content Engine

Prompts, rules and scripts for the Iron Gang Fitness social media engine. The engine runs as Claude Code scheduled tasks in the cloud. This repo is where their instructions live, so a rule changes in one place and every run picks it up.

## Layout

- `snapshots/2026-11-29/` Baseline copy of the five live scheduled task prompts as of 11/29/2026. Reference only; nothing reads these at run time.
- `docs/handoff_2026-11-29.md` Full handoff from the claude.ai chat that built the engine: brand book snapshot, voice skill, corrections log, state, weak spots.

Coming next:

- `rules/` Shared rules every run reads (coaching guardrails, feed wording sources, guides and CTAs, story text formula, voice, corrections log).
- `runs/` One short file per scheduled task with only the steps unique to that run.
- `scripts/` Deterministic checks (banned words, dash punctuation, sheet vs Postiz ID matching).

## Rules for this repo

- Never commit secrets. The Postiz API key lives outside the repo.
- The Google Sheet "Iron Gang Video Idea Tracker" stays the source of truth for content state. This repo holds instructions, not state.

## Scheduled tasks (America/New_York)

| Task | Schedule |
|---|---|
| Sunday Content Check-In | Sun 7:47 AM |
| Wednesday Stories Run | Wed 7:23 AM |
| Tracker Status Sync | Daily 5:13 AM |
| Daily Shot List | Mon to Sat 4:38 AM |
| Daily Recording Rundown | Mon to Sat 4:30 AM |
