# Voiceovers

Narration in Josh's cloned voice over videos where nobody talks to camera (Josh, 12/2/2026). Since
12/8/2026 the audio comes from the Artlist voice clone "Josh v2"; since 12/13/2026 the Wednesday run makes
it and Josh's Mac downloads it into Dropbox (see "Making the audio") (Josh: "Clearly
better than the first clone. Still a little off, but much closer"). The old VoiceStudio route on Josh's Mac
(mac/voiceover_watch.py) is retired: Josh no longer has VoiceStudio. Never use the older Artlist clone "Josh Iron Gang".

## Which videos get one

- YES: feed videos where nobody speaks to camera: Self test clip, Mechanism clip, Drill clip,
  proof and comparison clips, Single cue clip (Saturday Quick Cues).
- NO: talking heads (Clip Type "Myth clip", or What to Film / Notes say talking head), carousels,
  stories, exercise demos, trial reels (a voiceover would change more than the style being tested), and
  a main reel whose trial winner is not J (the version that won had no voiceover). Never use the cloned voice to fake Josh speaking on camera.
- NO: offer posts (Clip Type "Offer clip"). Josh says the offer himself, or it runs as on screen text.
- NO when the row's Notes (col S) say "no VO".
- YES: story reposts (Clip Type "Story repost", rules/platforms.md) that the Wednesday run picked.

## AI labels (Josh, 12/17/2026: "Label AI voice posts")

- Any post whose audio uses the Josh v2 clone gets the platform's AI label: TikTok setting "video_made_with_ai": true (works with DIRECT_POST only), YouTube setting "made_with_ai": true. Check integrationSchema first; if a setting is missing or renamed, create that post as a draft and list it under HELD POSTS.
- Posts without the clone (no voiceover, Josh's own voice, a trial reel) get no label.
- Log "AI label: TT, YT" in Production Queue col S.

## Folders (Dropbox)

- Scripts: /Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt (write with Dropbox create_file)
- Audio: /Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.url (the link, from Wednesday) and
  <Clip ID>.vo.mp3 (downloaded by Josh's Mac). If Josh drops in a <Clip ID>.vo.mp3 himself, it counts the same.

## Making the audio (Wednesday run, since 12/13/2026)

The scheduled runs' cloud machine can't download from Artlist (its file hosts are blocked there, and
Postiz and Firecrawl won't fetch mp3 files). So the Wednesday run makes the audio, and a helper on
Josh's Mac (mac/vo_fetch.py, mac/README.md) downloads it into Dropbox for Sunday.

- Which rows: every row that has a script written for next week (runs/wednesday.md 3b) and gets a
  voiceover per "Which videos get one". The trial winner isn't known until Sunday, so make it for each
  such row; a row whose winner isn't J just doesn't use it.
- Skip a row whose /7 Voiceovers/<Clip ID>.vo.url already exists and is newer than its script.
- Artlist tools (the generate_voiceover, get_generation_status and list_voices tools of the Artlist
  connector, listed as ElevenLabs). Find the voice with list_voices custom true and pick the one NAMED
  "Josh v2"; never hard code an id, never use any other voice. If the connector or the voice is
  missing, skip voiceovers and say so.
- Text = the script without its "#" note lines. generate_voiceover with that voice and text, default
  settings (English, speed 1). Then get_generation_status until it completes and take the mp3 link
  from the result (or list_generations kind "voice": the item's fileUrl, an https link on
  cms-toolkit-artifacts.artlist.io).
- Save the link with Dropbox create_file as /Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.url,
  two lines: "# <Clip ID> <date> Josh v2" and the link. Overwrite an older .vo.url for that clip.
  Never try to curl the mp3 in the run; it is blocked.
- Cost: about 22 to 33 credits per voiceover. If a call answers "confirmation_required", do NOT confirm
  (nobody is there to approve): skip that voiceover and list it. Stop once the run has spent 400 credits
  on voiceovers, and say so.

## Using the audio (Sunday run)

- For each row that gets a voiceover and whose picked style is J: look for
  /7 Voiceovers/<Clip ID>.vo.mp3 and download it with Dropbox download_link and curl (Dropbox hosts are
  allowed). Never generate a voiceover on Sunday: the run can't download it.
- Missing mp3 but a .vo.url exists: Josh's Mac didn't download it in time. Missing both: Wednesday
  didn't make it. Script (/6 Voiceover Scripts) modified after the mp3: the audio is stale. In all
  three cases edit the video without a voiceover and list it under VOICEOVERS MISSING with that reason.
- Check it: transcribe the .vo.mp3 (reel-engine transcribe) and compare with the script. A missing,
  garbled or mispronounced word: edit without the voiceover and list it (it can't be regenerated in
  time). If transcribe can't run (no speech model), keep the voiceover, hold that reel as a draft
  (runs/sunday.md 7e) and say the check was skipped.
- HOLD (Josh, 12/8/2026): every reel with a cloned voiceover stays a Postiz draft through the 12/20/2026 run,
  so Josh hears the first two weeks before they post (runs/sunday.md 7e). From 12/27/2026 they schedule
  like every other post.

## Writing the script

- First line: `# <Clip ID> <idea>` (a note; not spoken). Then the narration, plain sentences.
- Length: 2.5 words per second of the planned video, 25 to 45 words for a feed reel. Never over 60.
- Every cue, mechanism and claim follows rules/feed_wording_sources.md. If a line would need research,
  leave it out and add the usual "JOSH: check wording" note. Rules in rules/coaching_guardrails.md
  apply word for word (big toe wording, squat cues, never invent).
- Josh's voice (Brand Book, iron-gang-voice skill): short, dry, spoken straight to one viewer as "you", never about Josh or
  his clients ("Talk to the viewer, not about Josh", rules/headlines.md). Write for the
  ear: no abbreviations, no symbols, numbers as words ("three sets"), no lists, no dash punctuation. Full sentences only
  and no work or job metaphors (VOICE rule, rules/hard_rules.md).
  Read it out loud in your head; cut anything Josh wouldn't say in the gym.
- Shape (Josh, 12/26/2026): Problem, Pain, Disrupt, Solution, in that order, one or two short sentences each,
  written the way rules/headlines.md "Hooks and disrupts" shows. Problem: a question from the viewer's day.
  Pain: a line that makes it sting. Disrupt: the real reason, hedged once. Solution: the way out, with the cue
  the video shows if it has one. Running long? Cut words, never a step. Put the four steps in review.json with
  the script (rules/review.md step 1); the lint blocks a script that misses one. End on the column X CTA said naturally (keyword words BACK, SHOULDER, KNEE only for the free
  guide, per rules/guides_and_ctas.md). No client names. No product mentions.

## Using the audio in the edit

- In the engine spec: "voiceover": {"file": "<Clip ID>.vo.mp3", "timing": "<Clip ID>.vo.json",
  "fit": "hold", "duck": 0.15}. Artlist gives no word timings, so leave out "timing"; the engine then
  transcribes the narration for the captions, and "captions": {"y": "auto"} so captions follow the narration.
  Engine v1.6.0 or newer (rules/reel_engine.md part a); with an older engine, skip voiceovers.
- Keep the title overlay for the first 2 to 3 s. Drop per-rep cue overlays the narration already says,
  so text never stacks.
- Listen before uploading: transcribe the mixed video (reel-engine transcribe) and compare with the
  script. A missing or garbled sentence: draft the video without the voiceover and flag it.
- Log in Production Queue col S: "<date>: voiceover <Clip ID>.vo.mp3".
