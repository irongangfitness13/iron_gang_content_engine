# Story text formula

(every story VIDEO of Josh or a client from 3 Stories Raw/Me or /Clients, including manual stories; not gear stories, AM cards, Graphics files, RECURRING files or photos)
- Three on-screen beats, shown ONE AT A TIME (never stacked), each 8 words or fewer, uppercase:
  1. PROBLEM (first 2.5 to 3 s): call out the viewer's problem in their own words, as a blunt question or statement, in the first second. Examples: "KNEES CAVE WHEN YOU SQUAT?" "LOW BACK DOES ALL YOUR DEADLIFTS?"
  2. WHY IT MATTERS (next 3 s): the concrete cost of ignoring it. No fear, no medical claims. Example: "THAT'S WHERE YOUR STRENGTH LEAKS OUT."
  3. HOW THIS HELPS (rest of the clip, timed to the best rep or the freeze): what this clip shows that fixes it, as a cue or the drill name. Example: "SOFTEN THE KNEES. KNEE TRACKS OVER THE BIG TOE."
- Clip length 9 to 15 s so each beat gets about 3 s on screen. If the usable footage is under 9 s, slow it (not below 0.75x) or freeze the best rep to fill the gap; never loop.
- Source the words from the matching Video Ideas row (F problem, H why it happens, L coach cue) when the clip shows that topic. Otherwise build them from what the clip clearly shows and rules/coaching_guardrails.md. Beat 1 carries the problem and its pain, beat 2 the disrupt, beat 3 the fix (Problem → Pain → Disrupt → Solution, rules/headlines.md). If you can't name a real problem the clip addresses, use the "WHAT THIS TRAINS" version (beat 1 the result people want, beat 2 why most people miss it, beat 3 the cue) and flag it in the summary.
- Write to the viewer ("you"). For a client clip whose Client Consent row has col D "Yes", beat 1 or 2 may name what the client is training around, per CLIENT HEALTH CONTEXT in rules/consent_and_health.md (e.g. "TRAINING AROUND A CRANKY KNEE?" / "WE DON'T SKIP SQUATS. WE CHANGE THEM."). Never results, cures or names.
- One plain idea across all three beats, and Josh's side stated plainly as advice to the viewer ("Talk to the viewer, not about Josh", "Josh's view decides the advice" and "On screen text carries one plain idea", rules/headlines.md). If the idea needs a "but", it goes in a caption or carousel, not here.
- Voice: Josh's, blunt, dry, short (the James Smith style of plain talk). Lead with the payoff (the Hormozi rule: call out who it's for in the first second, then deliver, no wind up). Full sentences only and no work or job metaphors (VOICE rule, rules/hard_rules.md): "DOES YOUR HIP DROP ON ONE LEG?", not "HIP DROPS ON ONE LEG?"; "YOUR LOW BACK TAKES OVER WHEN YOUR ABS DON'T HOLD", not "YOUR LOW BACK NEVER CLOCKS OUT". No dashes, hashtags, emojis, names or handles.
- If Josh is talking to camera with captions on: show only beat 1 at the top for the first 3 s and let his words carry the rest; if his words don't cover why it matters and the fix, add beats 2 and 3 as overlays when the captions pause.
- Placement "y": "auto"; never over the face or the coached joint; out of the sticker band on manual stories. Log the three beats in Stories col E separated by " / ".

## Background people (Josh, 12/24/2026)

(every story: videos, photos, card stills, manual, gear, guide, email and offer stories, and any story reused as a repost)
- A bystander is anyone in frame who isn't Josh or the client being coached. No bystander a viewer could recognize goes out sharp: face visible and large enough to know who it is.
- Look twice. Before the edit: a contact sheet of the raw stretch, one frame per second. After the render: full size frames, one per second, with the background enlarged. Small thumbnails hide faces.
- If someone is recognizable, fix it in this order and stop at the first one that works:
  1. Use another stretch of the same clip without them.
  2. Crop them out with "zoom" and "focus_x", keeping the whole movement and the coached joint in frame.
  3. Blur the whole background, gently (Josh, 12/25/2026: "If we blur the background, make it a gentle blur of the entire background"). Blurring only the bystander, or only the area they move through, looked fake, so never do that. Josh or the client stays sharp with a soft, feathered edge, like a phone's portrait mode, and everything behind them gets the same light blur: about a 7 px Gaussian on a 1080 wide frame (scripts/blur_full.py, sigma 14 on a 4K source, applied to the raw cut before the engine render so the text stays sharp). Don't make it stronger to hide someone, and don't skip the clip because a face still shows through the gentle blur: post it (Josh, 12/25/2026: "Drop the skip rule"). The audio stays. Check the blurred file at least 3 frames per second at full size: the whole background is evenly soft, and there's no ragged edge or halo on Josh or the client.
  4. Skip the file only when the blur can't keep Josh or the client clean (a ragged edge or halo that a second try doesn't fix). Never skip only because a bystander is still recognizable through the blur. Name the skipped file and why in the summary.
- Reflections in mirrors and windows count.
- Log it in Stories col J: "Bystander: none", "cropped", "blurred" or "skipped <file>". If the raw clip still shows them, add "blur the whole background if reused". Never describe or name the person.
