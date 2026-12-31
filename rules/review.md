# Review before scheduling

(Josh, 12/13/2026: an independent check on every piece before it goes out. The writer and the reviewer are never the same pass.)

WHEN: before each batch goes out. A batch is one of: the week's feed posts and carousel (before Postiz), stories (before any draft is switched to scheduled), trial reels (before Postiz), emails (before the MailerLite campaigns are created and scheduled), late feed clips on Wednesday. Run REVIEW once per batch, not per piece.

## Step 1: the lint (mechanical)

1. Write every piece of copy in the batch into review.json, one entry per piece: {"id": "<Clip ID or story date and slot> <what it is>", "kind": "<kind>", "text": "<exact words>"}. Add "offer": true to a piece that is one of the OFFER SPOTS, and to nothing else. Kinds are listed at the top of scripts/copy_lint.py (overlay for on screen titles, hooks, covers; label for card headers and exercise names; subject; youtube_title; caption; caption_tiktok; description for a YouTube description or a trial reel caption; slide; story_text; script; spoken_hook for a trial reel's spoken first line; email; gbp). Every feed caption (caption, caption_tiktok) and every whole script also needs its four steps: "problem", "pain", "disrupt" and "solution", each copied word for word from "text", in that order (one hook sentence may be split into problem and pain). The lint blocks one with a missing step (Josh, 12/26/2026). If it blocks, rewrite the copy; never relabel a feed caption as description or a script as spoken_hook to get past it. Every story (clip, card, guide or photo) goes in as kind "story" with its four steps spelled out ("Write the four steps first", rules/story_text_formula.md), never as overlay or story_text. Only the exempt stories listed there use story_text.
2. Run python3 scripts/copy_lint.py review.json --names "<first names from the Client Consent tab, comma separated>". Never print the names list in a message.
3. Fix every BLOCK and run it again until there are none. Look at every WARN and fix it or leave a one line reason in the summary.

## Step 2: the reviewer (judgment)

Spawn ONE fresh subagent (Agent tool, general purpose) for the batch. Give it only: the path to this file, the path to review.json, and the clone path so it can open rules/headlines.md, rules/story_text_formula.md, rules/hard_rules.md, rules/coaching_guardrails.md and rules/guides_and_ctas.md. Do not give it your reasoning, your drafts' history or why you wrote anything. Ask it to answer, for each piece, PASS or FIX with the checklist line it failed and a one sentence reason. It does not rewrite anything and it does not touch Postiz, Dropbox, MailerLite or the sheet.

If the Agent tool isn't available, do the checklist yourself as a separate pass: reread review.json from the file, not from memory, and answer the checklist for every piece before you fix anything.

The checklist (each piece):
1. Clear before clever (Josh, 12/30/2026; rules/headlines.md). Do this first, before reading the rest of the piece: read each title once and write what it means in your own plain words. FIX if you had to read it twice, if it could mean two things, if it holds two thoughts, or if it points at something it doesn't name ("machine reps"). Then the half asleep test: would someone scrolling with one thumb get it in one second and see their own problem?
2. Plain words everywhere: no anatomy or coaching jargon in a headline or the first three spoken lines, and none anywhere else unless the same sentence explains it (item 15).
3. Full sentences: every line Josh says or posts has a subject and a verb. Labels (exercise names, card headers, end card) are exempt. (VOICE, rules/hard_rules.md)
4. One idea per headline, and Problem → Pain → Disrupt → Solution in every piece (rules/headlines.md). FIX a one line headline with no felt problem in it (the pain may be the very next line, "Clear before clever"), and FIX a caption or script that skips a step or puts the hedge after the fix. The lint only sees that each step is there, so read the four steps it was given: FIX one whose words don't do that step's job ("Hooks and disrupts", rules/headlines.md), and FIX a feed caption or script filed under a kind that skips the steps.
5. The disrupt carries exactly one hedge (probably, most likely, for most people). Safety lines, red flags and guardrails carry none.
6. Humor: one joke at most, never in a headline, cue or CTA, never about work, jobs, crimes or the reader; it points at the mechanism or the mistake. (HUMOR, rules/hard_rules.md)
7. Coaching: nothing against rules/coaching_guardrails.md (hip driven knees, big-toe ball and inside heel, no sit back in a squat, no invented drill, test or claim, no diagnosis).
8. CTA: the column X line word for word where a caption needs it (a filler follows "Filler CTA" in rules/filler.md: FIX a closing question that isn't about what its own video shows); "free guide" only; no paid offer in a post, except the three OFFER SPOTS, which use the offer line word for word and no price but $400. No hashtags except #ad. (rules/guides_and_ctas.md)
9. Nothing private: no client name, handle or health detail beyond what consent allows.
10. Does it make sense with zero context? Subject lines especially.
11. On screen text (story cards included): one plain idea, understood on the first read. FIX any line that argues both sides of the advice (a contrast in the pain line, "strong in the gym, but slow where it counts", is fine), uses a double negative or needs the caption. (On screen text carries one plain idea, rules/headlines.md)
12. Viewpoint: if the piece takes a side, is it Josh's side, stated first and plainly, as advice to the viewer? FIX a piece that defends what he sees no value in, or puts his view as THE LIE. (Josh's view decides the advice, rules/headlines.md)
13. Viewer first: does every line talk to one person about their problem? FIX any line about Josh, his clients or how he trains people. (Talk to the viewer, not about Josh, rules/headlines.md)
14. Stories, step by step (rules/story_text_formula.md). Read "shows", then answer each one in the reason. FIX if any answer is no:
    a. Problem: does it put the viewer in a real scene, and would a stranger answer it out loud?
    b. Pain: does it make line 1 sting (what they gave up, the gap, the fix that never lasts) and not repeat it?
    c. Disrupt: does it name the real reason, not only "it isn't being used", and does it still make sense while watching what "shows" describes? A line that only says what the exercise or muscle does is a FIX.
    d. Solution: does it give a way out of line 1 that feels doable, for someone who never does the exercise on screen? A bare "train X to do Y" is a FIX. A setup or form cue is a FIX (a cue card may use a cue they can try right away).
    (A teaser has no solution line: the video holds it. On a talking clip, his spoken words can carry a step.)
    e. Read them out loud: do they sound like one short conversation about line 1?
    f. First read test, every line and not only the first (Josh, 12/31/2026; "Every line on screen, not only the title", rules/headlines.md): write what each line means in your own plain words, as someone who doesn't train. FIX a line you had to read twice, one that doesn't name the thing it's about, or one that uses coaching shorthand or a figure of speech for what the body does ("chases the weight forward"). Story cards count in full, small body lines included ("aren't holding your ribs down" is a FIX). Do the same for the on screen lines of a reel.
15. Clear and useful, every social piece, the whole text (Josh, 12/31/2026; "Clear and useful in all social copy", rules/headlines.md). FIX if any answer is no:
    a. Clear: could someone who doesn't train read each sentence once and say what it means? Quote the sentence that fails.
    b. Useful: finish "After this, the viewer can ___" from the text alone. If you can't, or the ending is vague ("have better form"), it's a FIX.
    c. No fluff: is there a sentence you could delete with nothing lost? Quote it.
    d. Layout: captions in paragraphs of one or two short sentences with a blank line between them; slides with one point each, said first.

## Step 3: fix and record

Fix every FIX, run the lint again, and only then schedule. If you disagree with a FIX, keep your version only when a rules file backs it, and name the rule in the summary. Items 1, 14 and 15 have no override: rewrite the piece until it passes, or leave the slot empty and say so. In the summary to Josh add one line per batch: "Review: N pieces, N fixed (lint N, reviewer N), N kept with reason." Keep review.json out of Dropbox and the repo.
