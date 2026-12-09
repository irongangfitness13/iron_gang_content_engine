# Voiceovers

Narration in Josh's cloned voice over videos where nobody talks to camera (Josh, 12/2/2026). Since
12/8/2026 the Sunday run makes the audio itself with the Artlist voice clone "Josh v2" (Josh: "Clearly
better than the first clone. Still a little off, but much closer"). The VoiceStudio route on Josh's Mac
(mac/) is retired: Josh no longer has VoiceStudio. Never use the older Artlist clone "Josh Iron Gang".

## Which videos get one

- YES: feed videos where nobody speaks to camera: Self test clip, Mechanism clip, Drill clip,
  proof and comparison clips, Single cue clip (Saturday Quick Cues).
- NO: talking heads (Clip Type "Myth clip", or What to Film / Notes say talking head), carousels,
  stories, exercise demos, trial reels (a voiceover would change more than the style being tested), and
  a main reel whose trial winner is not J (the version that won had no voiceover). Never use the cloned voice to fake Josh speaking on camera.
- NO when the row's Notes (col S) say "no VO".

## Folders (Dropbox)

- Scripts: /Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt (write with Dropbox create_file)
- Audio: made by the Sunday run (below), kept locally for the edit. /Iron Gang Content Engine/7 Voiceovers is
  no longer filled (it was the Mac's drop folder); if Josh ever puts a <Clip ID>.vo.mp3 there himself, use his file instead.

## Making the audio (Sunday run)

- Artlist tools (the generate_voiceover, get_generation_status and list_voices tools of the Artlist connector).
  Find the voice with list_voices custom true and pick the one NAMED "Josh v2"; never hard code an id, never
  use any other voice. If the connector or the voice is missing, skip voiceovers and say so.
- Text = the script without its "#" note lines. generate_voiceover with that voice and text, default settings
  (English, speed 1). Then get_generation_status until it completes, and download the mp3 from the result's
  asset URL with curl (hosts cms-toolkit-artifacts.artlist.io and mcp.artlist.io are allowed). Save it as
  <Clip ID>.vo.mp3 next to the raw clip.
- Cost: about 22 credits per 13 seconds of speech. If a call answers "confirmation_required", do NOT confirm
  (nobody is there to approve): skip that voiceover and list it. Stop making voiceovers in a run once they
  total 400 credits, and say so.
- Check it: transcribe the .vo.mp3 (reel-engine transcribe) and compare with the script. A missing, garbled
  or mispronounced word: regenerate once; still wrong, edit without the voiceover and list it.
  If transcribe can't run (no speech model), keep the voiceover, hold that reel as a draft (runs/sunday.md 7e)
  and say the check was skipped.
- HOLD (Josh, 12/8/2026): every reel with a cloned voiceover stays a Postiz draft through the 12/20/2026 run,
  so Josh hears the first two weeks before they post (runs/sunday.md 7e). From 12/27/2026 they schedule
  like every other post.

## Writing the script

- First line: `# <Clip ID> <idea>` (a note; not spoken). Then the narration, plain sentences.
- Length: 2.5 words per second of the planned video, 25 to 45 words for a feed reel. Never over 60.
- Every cue, mechanism and claim follows rules/feed_wording_sources.md. If a line would need research,
  leave it out and add the usual "JOSH: check wording" note. Rules in rules/coaching_guardrails.md
  apply word for word (big toe wording, squat cues, never invent).
- Josh's voice (Brand Book, iron-gang-voice skill): first person, short, dry, spoken. Write for the
  ear: no abbreviations, no symbols, numbers as words ("three sets"), no lists, no dash punctuation. Full sentences only
  and no work or job metaphors (VOICE rule, rules/hard_rules.md).
  Read it out loud in your head; cut anything Josh wouldn't say in the gym.
- Shape: hook (the problem, in the viewer's words), why it happens in one line, the fix or cue the video
  shows, then the column X CTA said naturally (keyword words BACK, SHOULDER, KNEE only for the free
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
