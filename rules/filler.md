# Filler posts when raw footage is late

Josh, 12/15/2026: "If I'm late getting raw video files together, I want you to: 1. Repost higher-performing previous posts/videos 2. Take stories and turn them into reels/posts 3. Run my long-form Riverside videos through the video editor to chop them up into usable short-form content. The idea is that I don't want dead space to happen on my social media and a random post or 2 that doesn't line up exactly with the plan won't have a negative effect (people won't remember what's in the queue and probably don't care anyway). The above list is not in order of how I would want them run - use your best judgement."

Piloted 12/15/2026 on one 41 minute session with a consented client: 5 teaching moments, 3 clips, 1 READY and 2 HOLD. Read "What the pilot found" before building anything.

## When a slot gets a filler

- A FEED VIDEO slot (not the Thursday carousel, not stories, not trial reels) whose raw file is still missing when the LAST run before its post date reaches its gap step.
  - Sunday run (step 12): Monday's slot only. Every later slot this week still has a chance to get its raw before Wednesday.
  - Wednesday run (step 3d): Wednesday's slot (if its 11:30 AM time is still ahead) through Saturday's.
- Never fill an offer post's slot (Clip Type "Offer clip") with a filler, and never put the offer line or its column X CTA on a filler. The offer clip can be built from any finished movement check of Josh's plus the offer line as on screen text (GUIDES AND CTAs, OFFER SPOTS). If there is no such footage, leave the slot empty and flag it.
- Never replace a slot whose raw exists, even if the edit failed: that is a HELD POST, not a gap.
- The planned topic is not lost. Leave its Production Queue row as it is, add "<date>: no raw by <run>; slot filled with <filler id>; topic needs a new date" to col S, and list it under REPLAN in the summary. Josh picks the new date; never re-date a row yourself.

## What fills it, in this order

1. FILLER BANK clip (long-form sessions). New teaching on your feed, Josh's own words, and the biggest supply. Use the oldest READY entry that hasn't been used (see "Used" below) and whose topic isn't the same as a feed post in the last 14 days or the next 7.
2. STORY ARCHIVE reel. Only when no READY bank entry fits. Source: a file in /Iron Gang Content Engine/4 Stories Archive that shows Josh, or a client in Client Consent with col C "Yes" (tied by file name, per consent_and_health.md). A file named only with a date: look at a contact sheet and use it only if it shows Josh alone. Build it like a Saturday Quick Cues clip: muted, 15 to 30 s, the exercise name as a label, and ONE coach cue for that exact exercise taken from Josh's documents (FEED WORDING SOURCES level 1, matched by exercise name). No documented cue for that exercise: skip the file; never write a cue from general knowledge. Never a file used as a feed post in the last 90 days.
3. REPOST. Not before 2027-01-15, and only after rules/performance.md allows recommendations. Candidates: a feed reel at least 60 days old whose Instagram skip rate and saves plus shares both beat Josh's own average for that platform (Performance tab, at least 3 rows to compare). Download it from Postiz or the Edited File Link, give it a NEW title overlay and a new first caption line (same claims, same coaching), and post it on Instagram and Facebook only. Never TikTok or YouTube: both tend to hold back re-uploads. Never repost the same video twice in 90 days.
4. Nothing fits: leave the slot empty and put it at the top of the summary under GAPS NOT FILLED with the reason. An empty day is better than a post that breaks a rule.

## Every filler post

- Keeps the slot's Production Queue col X CTA word for word as the last caption line (Friday's guide ask included). Saturday slots add the col X outro card exactly as a Quick Cues clip does (GUIDES AND CTAs).
- Follows every feed rule: FEED WORDING SOURCES, HEADLINES, VOICE, HUMOR, COACHING GUARDRAILS, consent, music (engine j), cover (engine i), end card, REVIEW (rules/review.md) with the week's other feed posts or as its own batch on Wednesday, and the HOLD rule in runs/sunday.md 7e.
- Bank clips post on all four platforms at the slot's normal times (runs/sunday.md 7c). Reposts post on Instagram and Facebook only.
- No trial reels, no voiceover, no 3D anatomy cutaway unless the clip's own words name a fault engine k covers.
- Stories that point at the slot's video (Monday and Wednesday AM teasers, Friday's teaser) use a still from the filler clip, never from the missing raw.
- Logging: write the filler id ("FILLER: FB03", "FILLER: archive <file name>" or "FILLER: repost <Clip ID>") and its Postiz ids into the original row's col S and col M, so the Performance step measures it. Performance rows for a filler get "filler" in col R Notes.

## Used

Never edit a filler_bank file after it is saved; the Production Queue is the record: an entry is used when any col S cell contains "FILLER: <its id>". Check that before picking.

## Keeping the bank stocked (Wednesday run, step 3d)

Target: at least 4 READY entries that haven't been used. When there are fewer, and the run has time after its own steps, process ONE session from /Iron Gang Content Engine/8 Long Form Raw that no filler_bank file lists as a source yet (oldest first). Sessions take about 6 minutes to download (3 to 5 GB) and 15 minutes to transcribe per 40 minutes of footage, so this is the last thing the run does; stop when the run is running long and say so.

1. People first. Every person who talks or is clearly visible must be Josh or a client with Client Consent col C "Yes", tied to the session by its file name. The 12/15 pilot found that the person in the file name isn't always the only one in frame. A session whose file name names someone not in Client Consent: skip it whole and ask Josh.
2. Download the session into its own folder, extract the audio (ffmpeg -vn -ac 1 -ar 16000 audio.wav) and run reel-engine transcribe on the WAV. Never let the engine transcribe the whole video during a render: render from a cut (step 5).
3. Pick moments where Josh explains ONE point out loud in 30 to 75 s, with a clean first sentence and a clean last sentence. Skip any moment with swearing, small talk, a client's health detail beyond Client Consent col D, golf (that is Killer Golf Performance), or a claim that isn't in Josh's documents (cut around it, as FB03 cut a quad muscle claim, or skip it).
4. Frame check each moment: a contact sheet every 10 s through it. A bystander who is clearly identifiable (face visible and large enough to recognize) must be cropped out with "zoom" and "focus_x" and checked again on the render; if a crop can't do it, skip the moment. Josh leaving the frame for more than a few seconds: skip it, or mark it HOLD.
5. Render once to check it: cut the moment first, ffmpeg -ss <in minus 1> -i SOURCE -t <length plus 2> -c:v libx264 -preset veryfast -crf 16 -c:a copy cut.mp4, then render cut.mp4 with in/out shifted by the same amount. Spec defaults from rules/reel_engine.md engine c (auto_correct, auto_frame, color auto, captions and overlays "y": "auto", dead_time speech 0.6, watermark, "endcard": false, loudnorm, music at 0.12). Look at 5 frames of the render: hook readable, captions off the face, Josh in frame, no bystander.
6. Write the copy: hook (3 to 8 words, HEADLINES), caption body (no CTA line; the slot adds it), YouTube title. Every cue and claim in the copy must be something Josh says in the clip itself or that his documents cover (FEED WORDING SOURCES). Run REVIEW (lint and reviewer) on the batch.
7. Save the batch as a NEW Dropbox file /Iron Gang Content Engine/10 Filler Bank/filler_bank_<YYYY-MM-DD>.json, in the format of filler_bank.json there (id, topic, source, people, status, notes, hook, caption_body, youtube_title, cta, review, engine_spec with "source": "SOURCE", used_on). Ids continue from the highest existing FB number. Status READY only with no open question; anything Josh must decide is "HOLD: <reason>" and goes in the summary under FILLER BANK HOLDS.
8. Delete the downloaded session and the renders before the run ends.

## Building a filler at fill time

Download the entry's source, cut each clip in its engine_spec as in step 5 above, download the music track named in the spec from /Royalty Free Music, render, look at 5 frames, then the TRAIN WITH IRON GANG card (GUIDES AND CTAs, END CARD; set "endcard": false even if the saved spec says true), cover, captions with the slot CTA, review and schedule like any feed video. About 15 minutes per filler including the download.

## What the pilot found (12/15/2026)

- About 1 usable clip per 14 minutes of session; most losses were bystanders in frame or Josh walking out of a handheld shot.
- The engine transcribes the whole source video before rendering a clip unless you render from a cut; on a 41 minute 4K file that is 15 minutes.
- The cloud machine needed libEGL for pose tracking (apt-get install -y libegl1) and the Engine Assets folder for the speech model.
- The engine's end card (Engine Assets/brand/iron-gang/endcard.mp4) reads APPLY FOR COACHING, which only offer posts may use. Answered 12/16/2026: fillers get the TRAIN WITH IRON GANG card (GUIDES AND CTAs, END CARD).
