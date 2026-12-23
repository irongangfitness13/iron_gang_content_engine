# Growth Review: design

Status: Josh approved the approach and the outline in chat ("Change within limits"). This file writes it down. Items marked "Builder's call" are choices he has not reviewed yet.

## Why

The engine measures posts but may not act on what it learns (rules/performance.md). Josh wants content that earns saves and shares, builds trust and brings in leads. One weekly agent closes that loop.

## What it does

Every Saturday at 8:37 PM ET, before the Sunday run, one agent:

1. Rechecks any post whose numbers were logged before it was 7 days old. It adds a new Performance row and never edits the old one.
2. Ranks Instagram reels by saves plus shares per person reached. Other platforms are reported, not ranked: Postiz returns no reach for them.
3. Reports comments on guide posts, new email signups and logged leads by source. Counts only, never a name, email or phone number.
4. Decides at most one change, or none.
5. Checks earlier changes that have reached their check date.
6. Flags overdue footage and style tests that did not run.
7. Sends Josh one message under 150 words: what worked, what changed, what to film.

## How a change reaches the feed

The agent never edits the Production Queue. It writes one row in a new tracker tab, "Growth Log". The Sunday run reads active rows when it plans the week after next (step 12b).

Builder's call. The Sunday run rewrites those rows hours later, so a direct edit would be lost. One writer per tab also avoids conflicts.

The delay is real: a change decided on 1/2/2027 first posts the week of 1/18/2027, and its check falls about four weeks after that.

## What it may change

Only unfilmed question videos (Clip Type "Answer clip") in the week being planned:

- OPENING: self test, or movement demo. Never talking first; rules/platforms.md bans it.
- ASK: save, send, or comment.

One active change per lever. At most 2 videos a week carry a change in total, so the other videos stay as the comparison.

It never touches coaching claims, voice, offers, prices, consent, guide weeks, carousels, Quick Cues, the posting schedule, style presets, or any post that is filmed or scheduled.

## The bar for a change

All of these, on Instagram reels at least 7 days old from the last 56 days:

- at least 3 posts with the option and at least 3 without it;
- at least 5 saves plus shares in total for the option;
- a median rate at least 20 percent above the rest;
- the option still leads after its single best post is removed.

Slots that ran filler do not count, because the tracker row describes a video that never posted. If nothing clears the bar, the agent changes nothing and says so. No change before 12/27/2026, when the collection period ends.

Question videos already open on a demo. If demo clears the bar, the agent reports that the default is holding up and changes nothing.

## Checking and undoing

- Check date: 28 days after the first changed post goes live. It needs 3 changed posts at least 7 days old; otherwise it extends once by 14 days, then closes as "No result".
- Clears the same bar against the unchanged posts since it started: "Kept", and the Sunday run keeps applying it. Otherwise: "Dropped".
- Josh undoes any change by setting its Status to "Undo". The Sunday run then skips it, and it stays off until he clears it. Videos already planned keep the change unless he asks.
- A kept change never rewrites a rules file. That still takes Josh's yes.

## Approaches considered

| Approach | Trade off |
|---|---|
| One Saturday agent plus a log the Sunday run reads (picked) | One extra run; changes take two weeks to show |
| Add the work to the Sunday run | No new task, but that run already takes about 90 minutes and does 14 steps |
| Several daily agents per platform | More noise than signal at a few hundred views a post |

Josh picked change within limits over recommend only.

## Limits

- Saves are not leads. Lead counts sit beside post numbers; the agent never claims a post caused a lead.
- It cannot fix late filming. Missing footage is why the first style tests did not run.
- Once every question video opens on a demo, there is little left to compare on OPENING. See the open question.

## Open question for Josh

When nothing clears the bar, may the agent use one video a week as a labeled test of the less used option? The plan leaves this out.

## Public repo

This repo is public. Lead counts, client names and results stay in the sheet and in messages to Josh.
