# Voiceovers

Narration in Josh's cloned voice over videos where nobody talks to camera (Josh, 12/2/2026). Josh
records his voice once in VoiceStudio on his Mac; mac/voiceover_watch.py turns scripts into audio.

## Which videos get one

- YES: feed videos where nobody speaks to camera: Self test clip, Mechanism clip, Drill clip,
  proof and comparison clips, Single cue clip (Saturday Quick Cues).
- NO: talking heads (Clip Type "Myth clip", or What to Film / Notes say talking head), carousels,
  stories, exercise demos, and trial reels (they test one variable against the main reel; a voiceover
  would be a second one). Never use the cloned voice to fake Josh speaking on camera.
- NO when the row's Notes (col S) say "no VO".

## Folders (Dropbox)

- Scripts: /Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt (write with Dropbox create_file)
- Audio back from Josh's Mac: /Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.mp3, plus <Clip ID>.vo.json (word timings) when his VoiceStudio version provides them

## Writing the script

- First line: `# <Clip ID> <idea>` (a note; not spoken). Then the narration, plain sentences.
- Length: 2.5 words per second of the planned video, 25 to 45 words for a feed reel. Never over 60.
- Every cue, mechanism and claim follows rules/feed_wording_sources.md. If a line would need research,
  leave it out and add the usual "JOSH: check wording" note. Rules in rules/coaching_guardrails.md
  apply word for word (big toe wording, squat cues, never invent).
- Josh's voice (Brand Book, iron-gang-voice skill): first person, short, dry, spoken. Write for the
  ear: no abbreviations, no symbols, numbers as words ("three sets"), no lists, no dash punctuation.
  Read it out loud in your head; cut anything Josh wouldn't say in the gym.
- Shape: hook (the problem, in the viewer's words), why it happens in one line, the fix or cue the video
  shows, then the column X CTA said naturally (keyword words BACK, SHOULDER, KNEE only for the free
  guide, per rules/guides_and_ctas.md). No client names. No product mentions.

## Using the audio in the edit

- In the engine spec: "voiceover": {"file": "<Clip ID>.vo.mp3", "timing": "<Clip ID>.vo.json",
  "fit": "hold", "duck": 0.15}. Leave out "timing" when there is no .vo.json; the engine then
  transcribes the narration for the captions, and "captions": {"y": "auto"} so captions follow the narration.
  Engine v1.6.0 or newer (rules/reel_engine.md part a); with an older engine, skip voiceovers.
- Keep the title overlay for the first 2 to 3 s. Drop per-rep cue overlays the narration already says,
  so text never stacks.
- Listen before uploading: transcribe the mixed video (reel-engine transcribe) and compare with the
  script. A missing or garbled sentence: draft the video without the voiceover and flag it.
- Log in Production Queue col S: "<date>: voiceover <Clip ID>.vo.mp3".
