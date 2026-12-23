# Growth Review Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A Saturday agent that turns post results into at most one tested change a week.

**Architecture:** `scripts/growth_review.py` does the math on sheet values passed as JSON, so the bar is applied by code and not by judgment. `runs/saturday.md` gathers data, runs the script, writes the Growth Log and messages Josh. The Sunday run applies active log rows when it plans.

**Tech Stack:** Python 3 standard library, `unittest`, Markdown run files, Google Sheets, Postiz and MailerLite connectors.

**Spec:** docs/superpowers/specs/2026-12-23-growth-review-design.md

## Global Constraints

- Public repo: no client names, lead counts, keys or real results in any file or commit message.
- Rate = (saves + shares) / reach. Instagram only. Days Live 7 or more. Last 56 days.
- Bar: 3 posts per side, 5 saves plus shares, median 20 percent higher, still ahead without its best post.
- No change before 2026-12-27. One new change per run. One active change per lever. At most 2 videos a week.
- Messages follow rules/message_style.md: no dash punctuation, no emojis.
- Never invent a number. Blank is "no data", not zero.

## Review Focus

- A slot that ran filler: excluded, even though its row says "Myth clip". (Task 1)
- Blank reach or blank saves: post skipped, never counted as zero. (Task 1)
- Two Performance rows for one post: use the one closest to day 7 from above. (Task 1)
- One viral post in a weak group: no change proposed. (Task 2)
- A lever that already has an active or kept change: no second change on it. (Task 2)

---

### Task 1: Read posts from the sheet values

**Files:** Create `scripts/growth_review.py`, `tests/test_growth_review.py`

**Interfaces:**
- Produces: `parse_date(text: str) -> date | None`; `opening_of(clip_type: str, notes: str) -> str | None`; `ask_of(cta: str) -> str | None`; `load_posts(performance: list[list[str]], queue: list[list[str]]) -> list[dict]` with keys `clip_id, post_date, days_live, reach, actions, rate, opening, ask, growth_id`.

Columns are found by header name. Rows may be shorter than the header.

- [ ] **Step 1: Write failing tests**
  - `parse_date`: "12/3/2026", "01/07/2027" and "2026-12-13" parse; "" gives None.
  - `opening_of`: a note "Opening: self test" or "Opening: demo" wins. Otherwise "Self test clip" is "self test"; "Drill clip", "Proof clip", "Single cue clip" and "Answer clip" are "demo"; "Myth clip" and any type starting "Mechanism clip" are "talk"; "Carousel", "Offer clip" and "Trial Reel" are None.
  - `ask_of`: any "Comment BACK", "SHOULDER" or "KNEE" is "guide"; starts "Save" is "save"; starts "Send" is "send"; contains "comment" or "Tell me" is "comment"; "Posted (before CTA rules)" is None.
  - `load_posts`: keeps IG only; drops Days Live 6; drops blank reach; drops blank saves; treats blank shares as no data and drops the post; drops a row whose Notes contain "FILLER:" and keeps one that only says "per FILLER"; with rows at days 3, 16 and 23 returns the day 16 row; reach 200, saves 3, shares 1 gives actions 4 and rate 0.02; Notes "Growth: G01" gives growth_id "G01".
- [ ] **Step 2:** Run `python3 -m unittest tests.test_growth_review -v`. Expected: import error.
- [ ] **Step 3:** Implement the four functions.
- [ ] **Step 4:** Run the same command. Expected: OK.
- [ ] **Step 5:** Commit "Growth review: read posts from the tracker".

### Task 2: Decide and check

**Files:** Modify `scripts/growth_review.py`, `tests/test_growth_review.py`. Create `.github/workflows/growth-review-tests.yml`

**Interfaces:**
- Consumes: `load_posts` dicts from Task 1.
- Produces: `clears_bar(group: list[dict], rest: list[dict]) -> tuple[bool, str]` (the string is the reason); `decide(posts, log, today) -> dict` with `action` "none" or "change", plus `lever, value, posts, reason`; `check_due(posts, log, today) -> list[dict]` with `id, verdict, reason`. Verdicts: "Kept", "Dropped", "Extend", "No result".
- CLI: `python3 scripts/growth_review.py INPUT.json --today YYYY-MM-DD` prints `{"ranked": [...], "decision": {...}, "checks": [...]}`. INPUT has `performance`, `queue` and `log` as raw sheet values.

Growth Log columns: ID, Decided, Lever, Value, Posts Behind It, Status, First Post Date, Check Date, Result, Notes. Statuses: Active, Undo, Kept, Dropped, No result.

- [ ] **Step 1: Write failing tests**
  - `clears_bar`: 2 posts fails; 4 total actions fails; 19 percent higher fails; 20 percent higher passes; a rest median of 0 passes when the group is above 0; rates 0, 0, 0.05 fail once the best is removed.
  - `decide`: on 2026-12-26 gives "none" with reason "collecting data"; a clear winner gives "change"; "talk" and "guide" never win; "demo" clearing the bar gives "none" with reason "already the default"; an Active or Kept row on a lever blocks that lever, and an Undo row blocks that same value for 56 days after Decided; if both levers clear, the larger median gap wins; posts older than 56 days are ignored.
  - `check_due`: ignores future check dates; 3 changed posts that clear the bar against posts without a growth_id since First Post Date give "Kept"; 3 that do not give "Dropped"; 2 give "Extend"; 2 with Notes "Extended" give "No result".
  - CLI: empty `log` works; a missing `queue` header exits 2 and names the column.
- [ ] **Step 2:** Run the tests. Expected: the new ones fail.
- [ ] **Step 3:** Implement the functions and the CLI.
- [ ] **Step 4:** Add a workflow that runs the tests on changes to the script, the tests or itself. Match copy-lint-selftest.yml.
- [ ] **Step 5:** Run the tests. Expected: OK. Commit "Growth review: decide and check one change a week".

### Task 3: The Saturday run and its rules

**Files:** Create `rules/growth_review.md`, `runs/saturday.md`. Modify `rules/performance.md` (last bullet), `rules/sources.md` (add the Growth Log tab, the Leads sheet and its read only limit), `runs/sunday.md` (reading list and step 12b), `README.md`, `docs/corrections_log.md` (row 70).

- [ ] **Step 1:** `rules/growth_review.md` holds the levers, limits, bar, statuses and undo rule from the spec, plus the Growth Log columns.
- [ ] **Step 2:** `rules/performance.md` last bullet becomes: recommendations still go to Josh, at most 3 a week; the only automatic change is the one rules/growth_review.md allows; never change a rule, the schedule or a filmed or scheduled post because of the numbers.
- [ ] **Step 3:** `runs/saturday.md` steps: read the rules; read the tabs; recheck posts logged under 7 days and append rows with "recheck" in Notes; run the script; write or close Growth Log rows; count leads by source, signups and guide comments; flag overdue footage and missing trial sets; send one message. If the script or a sheet fails, change nothing and say which failed.
- [ ] **Step 4:** `runs/sunday.md` step 12b: read Growth Log rows marked Active or Kept; apply each to at most 2 Answer clip rows in the planned week, never a guide Friday; write "Growth: <ID>" and "Opening: self test" or "Opening: demo" in col S; on first use fill First Post Date and Check Date (28 days later). A self test opening needs a test in Josh's own notes; with none, skip it and say so.
- [ ] **Step 5:** Check: `git grep -n "Never change the Production Queue"` returns nothing; every file named in runs/saturday.md exists; `python3 scripts/copy_lint.py --self-test` passes.
- [ ] **Step 6:** Commit "Growth review: Saturday run, rules and Sunday hook".

### Task 4: Dry run, then go live

- [ ] **Step 1:** Run the script on the live tabs with today's date and with 2027-01-02. Read only. Keep the input and output in the scratchpad, not the repo. Compare the ranking by hand for 3 posts.
- [ ] **Step 2:** Show Josh the dry run message and decision.
- [ ] **Step 3:** After his yes: merge to main (runs clone main), add the Growth Log tab with its header row, and create the scheduled task "Iron Gang Saturday Growth Review", `CRON_TZ=America/New_York 37 20 * * 6`, a fresh session each time, with the Google Sheets, Postiz and MailerLite connectors. Use the launcher prompt without the Postiz key, since this run never uploads.
- [ ] **Step 4:** Read the task back. After the first run, confirm its message arrived and the Production Queue is unchanged.
