# Story text formula

(every story VIDEO of Josh or a client from 3 Stories Raw/Me or /Clients, including manual stories; not gear stories, Graphics files or RECURRING files. Cards and photos follow "Write the four steps first" below)
- The on screen lines ARE the four steps of Problem → Pain → Disrupt → Solution (rules/headlines.md; Josh, 12/26/2026: "Identify the problem → highlight the pain → disrupt the thinking → provide the (a possible) solution"). Four lines, shown ONE AT A TIME (never stacked), each 8 words or fewer, uppercase, in this order:
  1. PROBLEM: something the viewer would complain about to a friend, in their words, tied to a moment they know (stairs, a squat, the morning after). Pass: "DO YOUR HIPS ALWAYS FEEL TIGHT?" Fail: "HIPS FEEL WOBBLY ON ONE LEG?" (vague, nobody complains about it, no cost).
  2. PAIN: what that problem costs them: wasted effort, no results, it keeps coming back, something they've stopped doing. No fear, no medical claims. Pass: "YOU STRETCH THEM AND IT COMES RIGHT BACK."
  3. DISRUPT: the likely reason they haven't thought of, hedged once. It names what isn't being used, isn't in position to be used, or isn't being trained. It must still be true and clear while they watch THIS exercise. Pass: "YOUR INNER THIGHS PROBABLY AREN'T BEING USED." Fail on a Copenhagen side plank: "YOUR INNER THIGH PROBABLY HOLDS YOU UP." (that's what the exercise does, so it names no problem).
  4. SOLUTION: a possible fix for line 1: what to train, change or stop, and what it's for. The viewer can use it without doing the exercise on screen. Pass: "TRAIN YOUR INNER THIGHS TO STEADY YOUR HIPS." Fail: "PRESS YOUR TOP LEG INTO THE BOX." (a setup cue; it belongs in an exercise description video). Never promise a result.
- Problem and pain may share one line only when both are plainly in it ("DO YOUR HIPS FEEL TIGHT EVEN AFTER STRETCHING?"). Then the clip has three lines. Disrupt and solution never share a line, and no step is ever dropped.
- The pass lines above show the shape. Josh hasn't approved them, so never post them word for word.
- Read the lines top to bottom before the edit: line 2 is about line 1, line 3 explains line 1, line 4 fixes line 1. If they don't connect, rewrite them.
- NO REAL PROBLEM, NO STORY. If you can't name a problem and pain this clip honestly answers, use the next unused clip, then an s_cue card. Leave the skipped clip in its folder and name it in the summary. There is no "WHAT THIS TRAINS" version anymore.
- Clip length 12 to 15 s for four lines, 9 to 15 s for three, so each line gets about 3 s on screen. If the usable footage is shorter, slow it (not below 0.75x) or freeze the best rep to fill the gap; never loop.
- Source the words from the matching Video Ideas row (F problem, H why it happens, L coach cue) when the clip shows that topic. When it doesn't, look for the problem in the other Video Ideas and Client Questions rows (what hurts, what isn't working, what they've tried) and rules/coaching_guardrails.md. Col L is a cue: use it to pick the best rep, not as line 4.
- Write to the viewer ("you"). For a client clip whose Client Consent row has col D "Yes", line 1 or 2 may name what the client is training around, per CLIENT HEALTH CONTEXT in rules/consent_and_health.md (e.g. "DOES A CRANKY KNEE KEEP YOU FROM SQUATTING?"). Never results, cures or names.
- One plain idea across all the lines, and Josh's side stated plainly as advice to the viewer ("Talk to the viewer, not about Josh", "Josh's view decides the advice" and "On screen text carries one plain idea", rules/headlines.md). If the idea needs a "but", it goes in a caption or carousel, not here.
- Voice: Josh's, blunt, dry, short (the James Smith style of plain talk). Lead with the payoff (the Hormozi rule: call out who it's for in the first second, then deliver, no wind up). Full sentences only and no work or job metaphors (VOICE rule, rules/hard_rules.md): "DOES YOUR HIP DROP ON ONE LEG?", not "HIP DROPS ON ONE LEG?"; "YOUR LOW BACK TAKES OVER WHEN YOUR ABS DON'T HOLD", not "YOUR LOW BACK NEVER CLOCKS OUT". No dashes, hashtags, emojis, names or handles.
- If Josh is talking to camera with captions on: show only the problem line (with its pain) at the top for the first 3 s and let his words carry the rest; if his words skip the pain, the disrupt or the solution, add that line as an overlay when the captions pause. In review.json use "card": "talking" and put his spoken words in the step they cover.
- Placement "y": "auto"; never over the face or the coached joint; out of the sticker band on manual stories. Log the lines in Stories col E separated by " / ".

## Write the four steps first (every story, both runs)

Before any edit or render, write each story into review.json as kind "story": {"id": "<date and slot> story", "kind": "story", "card": "clip", "shows": "<what the viewer sees, in plain words>", "problem": "...", "pain": "...", "disrupt": "...", "solution": "...", "text": "<the on screen lines, separated by / >"}. Each step holds the exact words that appear in "text". scripts/copy_lint.py blocks a story with a missing step, and the reviewer checks each step (rules/review.md item 14). No story is rendered before the lint passes, and none is scheduled, or handed to Josh as a manual story, before the reviewer passes it.

Story cards follow the same order:
- s_teaser ("card": "teaser"): title = problem plus pain, body = the disrupt, pointer = the video, which holds the solution (leave "solution" out).
- s_cue ("card": "cue"): the big line ("cue") = problem plus pain, body = the disrupt, then the solution. Here the solution may be Josh's cue, but only when it answers the problem on the card and the viewer can try it right where they are.
- Myth cards ("card": "myth"): use s_teaser with "tag": "MYTH CHECK", because s_myth has no room for the problem. Title = the problem plus pain the myth leaves people with, body = the disrupt (the myth, turned around), then the solution. Example: "Do your hamstrings still feel tight after you stretch? / Your hip position is probably keeping them tight. / Strengthen your hamstrings in a range you control."
- s_ask ("card": "ask"): pick a question that names a felt problem. Question = problem, answer lines = the pain, the disrupt, then the solution in short. The pointer holds the long version.
- Guide story ("card": "guide"): all four steps, and the solution is the free guide.
- Photos ("card": "photo"): all four steps in three or four short lines. A non RECURRING Graphics file goes up as is only when its own text already has the four steps; otherwise leave it in its folder and tell Josh in the summary.
- The teaser is the only story that leaves a step off the screen, because the video it points to holds the solution.
- Exempt: the offer story, the weekly email story (fixed text in the run file), gear stories and RECURRING graphics. In review.json give an exempt one "offer": true or "exempt": "email" or "exempt": "gear".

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
