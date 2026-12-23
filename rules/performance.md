# Performance tracking

How runs measure feed posts. Added by Josh on 11/29/2026. The reading rules borrow from the analytics-and-reporting and experimentation-and-ab-testing skills in vendor/social-media-skills, mapped to Postiz (those skills assume a scheduler called WoopSocial, which Josh does not use; ignore every WoopSocial instruction in them).

## What Postiz returns (checked 11/29/2026)

- Instagram: Views, Reach, Saves, Likes, Comments, Shares, Reposts, Interactions, Average Seconds Watched, Minutes Watched, Skip Rate. The richest source.
- TikTok: Views, Likes, Comments, Shares. No watch time.
- YouTube: Views, Likes, Comments, Favorites. No watch time.
- Facebook: Plays, Reactions, Engagement only.
- Google Business: nothing (empty result).
- Style: Performance col S holds the preset code posted on that platform (rules/platforms.md). Platform champions are picked from it.
- Stories: not checked yet. Try once; if empty, log one Notes line and stop asking for story data.

Watch time, retention, profile visits and link clicks for TikTok, YouTube and Facebook live only in each app's own dashboard. Never estimate them.

## Signal over vanity

The numbers that matter, in order:
1. Skip Rate (IG): does the hook stop the scroll. Lower is better.
2. Average Seconds Watched (IG), compared with the video's length: does the video hold.
3. Saves plus Shares (all platforms that report them): did people find it worth keeping or sending.
4. Guide keyword comments on Friday posts: leads, the engine's real goal.
Views and likes are context, not goals.

## Reading honestly

- Never invent, estimate or round a number into existence. An empty result is "no data", not zero. Zero is a real value only when Postiz returns it.
- One post is noise, especially at Josh's current reach (about 100 to 500 views a post). A pattern needs at least 3 posts showing the same thing, on the same platform, with an effect of roughly 20 percent or more.
- Compare a post with Josh's own recent posts on the same platform, never with other accounts or industry benchmarks.
- Correlation is not cause. Say "posts with X tended to do Y", never "X caused Y".
- COLLECTION PERIOD: until 2026-12-27 (four weeks of data), report the numbers only and make NO recommendations.
- After that, at most 3 recommendations per week, each naming the posts that support it. Recommendations go to Josh. The only change a run makes on its own because of the numbers is the one rules/growth_review.md allows (Josh, 12/23/2026). Never change a rule, the schedule, the Series Playbook, or a filmed or scheduled post because of them.
