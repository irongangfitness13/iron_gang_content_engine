# Iron Gang Content Engine

Prompts, rules and scripts for the Iron Gang Fitness social media engine. The engine runs as Claude Code scheduled tasks in the cloud. This repo is where their instructions live, so a rule changes in one place and every run picks it up.

## Layout

- `snapshots/2026-11-29/` Baseline copy of the five live scheduled task prompts as of 11/29/2026. Reference only; nothing reads these at run time.
- `docs/handoff_2026-11-29.md` Full handoff from the claude.ai chat that built the engine: brand book snapshot, voice skill, corrections log, state, weak spots.

- `rules/` Shared rules every run reads: hard rules, sources, coaching guardrails, consent and health, myths, feed wording sources, guides and CTAs, email list, gear, manual stories, story text formula, Reel Studio Engine, message style.
- `runs/` One file per scheduled task with only that run's steps. Done: `sunday.md`, `wednesday.md`. Still on snapshots: Tracker Status Sync, Daily Shot List, Daily Recording Rundown (small and self contained, so they move last).
- `vendor/social-media-skills/` Third party social media skills (MIT), pinned to one commit. rules/skills.md says which ones runs may load and that Josh's rules win.
- Voiceovers: rules/voiceover.md, Wednesday step 3b (scripts) and Sunday step 3b (audio in the edit). `mac/` holds the helper that turns scripts into Josh's cloned voice with VoiceStudio; setup in mac/README.md.
- Performance tracking: rules/performance.md plus Sunday step 13b log Postiz stats for each post to the tracker's Performance tab, one week after it goes live.
- Growth review: runs/saturday.md picks at most one small change a week from the Performance tab (rules/growth_review.md, scripts/growth_review.py), logs it in the Growth Log tab, and Sunday step 12b applies it.
- `docs/corrections_log.md` Every correction Josh has given and the rule it made.
- `docs/launcher_prompt.md` The short prompt each scheduled task gets when it switches to this repo.

Coming next: `scripts/` for checks a script does better than a prompt (banned words, dash punctuation, sheet vs Postiz ID matching).

## Changing a rule

Edit the one file in `rules/` that owns it. Both runs read it on their next start. Add the correction to `docs/corrections_log.md` in the same commit.

## Rules for this repo

- Never commit secrets. The Postiz API key lives outside the repo.
- The Google Sheet "Iron Gang Video Idea Tracker" stays the source of truth for content state. This repo holds instructions, not state.

## Scheduled tasks (America/New_York)

| Task | Schedule |
|---|---|
| Sunday Content Check-In | Sun 7:47 AM |
| Saturday Growth Review | Sat 8:37 PM |
| Wednesday Stories Run | Wed 7:23 AM |
| Tracker Status Sync | Daily 5:13 AM |
| Daily Shot List | Mon to Sat 4:38 AM |
| Daily Recording Rundown | Mon to Sat 4:30 AM |
