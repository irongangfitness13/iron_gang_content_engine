# YouTube packaging

Title and cover rules for YouTube Shorts and the unlisted demo library. Adapted from the yt-package skill in Jakeschincariol/youtube-agent-skill (MIT, Jake Schincariol). Added by Josh on 11/29/2026. Only the rules are used here; never run that repo's scripts or its hook scorer.

The title and the cover are ONE unit. Write them together.

1. LENGTH: every YouTube title stays under 60 characters (desktop search cuts there) and puts the subject in the first 40 (the mobile feed cuts there). Count with code (Python len), never by eye. Demo titles keep their existing format and 100 character hard limit, but still aim under 60.
2. NO REPEAT: the cover text must not repeat the title's words. Different words, same promise. Example: title "Why Your Knees Cave When You Squat", cover "KNEE OVER *TOE*".
3. THREE WORDS: feed video cover text is 3 words or fewer, total, with no subtitle. Exception: demo covers show the exact exercise name, however long, because the library needs it to be findable.
4. CAPS: no more than 2 all caps words in a title. Cover text stays uppercase as it is now.
5. SPECIFIC BEATS VAGUE: a number, a named body part, an exercise name or a date beats any adjective. Never invent a number: use one only if it comes from the Production Queue row, the Video Ideas row or Josh's training documents (rules/feed_wording_sources.md). Never use a client's name.

Before uploading, check every YouTube title and cover against all five. Fix what fails. List any title you could not fix in the run summary.
