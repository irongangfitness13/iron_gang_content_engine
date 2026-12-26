# Guides and CTAs

(Josh, 11/22/2026; source: Brand Book > CTA Copy > "Free guide CTAs (social posts)", plus the Series Playbook "Guide CTA rules" and "Email list rules" rows)
- Every post's CTA is in Production Queue column X. Use it word for word as the closing line of every caption on every platform (TikTok lowercase). If column X is blank, use the series engagement CTA from the Series Playbook. Only a filler post may swap the line, per "Filler CTA" in rules/filler.md.
- Friday posts carry the week's guide ask ("Comment BACK and I'll send you the free guide."). Extra guide mentions are fine when the place or wording differs: the Saturday Quick Cues outro card, the last carousel slide in low back weeks, the Tuesday guide story, and the Friday Google Business post.
- Guide weeks (Josh, 12/16/2026): BACK in weeks 9, 10, 14 and 16, SHOULDER in week 11. Every other week from week 6 to 17 the Friday post asks a question, and Saturday has no guide card. Column X always has the exact line. From week 8 the weeks are question led (rules/client_questions.md): the guide weeks stay, and the run puts a low back question (BACK) or a shoulder question (SHOULDER) in that week's Friday slot so the guide line fits.
- Keyword words BACK, SHOULDER and KNEE in posts only ever mean "send me the free guide". Never put them next to buying, presale, price or "plan". Josh's nurture emails use reply BACK for a paid presale, so posts must never sound like that.
- The viewer's own training may be called "your program" ("You don't have to change your whole program", Josh 12/26/2026). That is the only use of the word outside the OFFER SPOTS.
- Say "free guide". Outside the OFFER SPOTS below, never write "plan" or "program" anywhere in a post, caption, carousel, story or Google Business post. Never name Rebuild Plans (Low Back Rebuild, Shoulder Rebuild, Knee Rebuild), The Foundation Build, a price, booking, or the website sales CTAs (Apply for Coaching, Book the consult, See if you're a fit). Where It Hurts is the video series; Rebuild Plans are the paid product; keep the names apart.
- Knee guide: until Josh says it is live, never point anyone to app.irongangfit.com/knee. Use the column X fallback instead.
- Saturday Quick Cues: when column X has outro card text (for example FREE LOW BACK GUIDE / COMMENT BACK), add it as a full screen card for about 2.5 s just before the standard end card. No card text in column X means no guide card.
- END CARD (Josh, 11/22 and 12/16/2026): every feed video and demo ends on TRAIN WITH IRON GANG / irongangfit.com. Only an offer post (Clip Type "Offer clip") ends on APPLY FOR COACHING. The engine's own card asset reads APPLY FOR COACHING, so:
  - Offer clip: "endcard": true.
  - Everything else: "endcard": false, then add the card after the render with python3 scripts/outro_card.py IN.mp4 OUT.mp4 --font <Engine Assets fonts Inter Black .ttf> --logo "<banner logo png>". Add --guide "<column X card text>" for a Saturday guide card. Look at the last 3 seconds before uploading.
- No hashtags on any post, caption, story, title or email, on any platform, TikTok included (Josh, 12/16/2026). The only exception is the required "#ad" on affiliate mentions (GEAR).
- Before uploading, scan every caption, on screen text and slide for the banned words above and fix them. In the lint, mark offer pieces "offer": true.
- Golf: skip any Client Questions row whose topic contains Golf or KGP; golf belongs to Killer Golf Performance.

## OFFER SPOTS

(Josh, 12/16/2026: educate and help first, promote second. 19 of every 20 feed posts teach.)

The paid offer is named in these three places and nowhere else:
1. ONE WEDNESDAY FEED POST every fourth week: 1/6/2027, 2/3/2027 and 3/3/2027. Its Production Queue row has Clip Type "Offer clip" and Series "Offer". No other row is ever an offer post.
2. ONE SUNDAY STORY a week, 5:30 PM ET, with a Link sticker to irongangfit.com/apply (runs/wednesday.md 2c2).
3. THE LAST LINE of the Tuesday newsletter (runs/sunday.md 9b).

- Offer line, word for word: "Before I write you anything, I watch you move. The Foundation Build is a movement assessment and a custom four-week program. It's $400, one time, and I take six a month. Apply at irongangfit.com/apply. You'll hear back within two business days." The story and the newsletter may use fewer of its sentences, never different ones.
- Sentences may be split across screens or beats. Never add a discount, a deadline, a countdown, a result, a testimonial or a claim about spots left.
- The only price ever written is $400, once, for The Foundation Build. Never write any other coaching price, what comes after The Foundation Build, or a price for in person or hybrid coaching. Never say the $400 is credited toward anything.
- Everything points to irongangfit.com/apply. Never a call, a consult or a DM.
- Never put BACK, SHOULDER or KNEE in an offer spot, and never put the offer in a guide post.
- Offer clips: no trial set, no cloned voice, no filler in their place, no Google Business version.
- Teaching posts, carousels, stories, demos, trials and Google Business posts keep every ban above.
