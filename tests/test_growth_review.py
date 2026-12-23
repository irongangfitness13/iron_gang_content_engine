import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import growth_review as g  # noqa: E402

PERF = ["Clip ID", "Post Date", "Clip Type", "Platform", "Days Live",
        "Reach (IG)", "Saves (IG)", "Shares", "Notes"]
QUEUE = ["Clip ID", "Clip Type", "Notes", "CTA (exact line)"]
LOG = ["ID", "Decided", "Lever", "Value", "Posts Behind It", "Status",
       "First Post Date", "Check Date", "Result", "Notes", "Closed"]
TODAY = date(2027, 1, 30)


def perf(clip="A", days="8", reach="200", saves="3", shares="1", platform="IG",
         posted="1/4/2027", notes="", kind="Answer clip"):
    return [clip, posted, kind, platform, days, reach, saves, shares, notes]


def load(rows, notes="", kind="Self test clip", cta="Save this"):
    return g.load_posts([PERF] + rows, [QUEUE, ["A", kind, notes, cta]])


def post(rate, opening="demo", ask="save", days_ago=20, gid=None, reach=1000):
    return {"clip_id": "X", "post_date": TODAY - timedelta(days=days_ago),
            "days_live": 8, "reach": reach, "actions": round(rate * reach),
            "rate": rate, "opening": opening, "ask": ask, "growth_id": gid}


def log(status="Active", lever="OPENING", value="self test", decided="1/2/2027",
        first="1/2/2027", check="1/30/2027", notes="", gid="G01", closed=""):
    return [LOG, [gid, decided, lever, value, "", status, first, check, "", notes, closed]]


class Reading(unittest.TestCase):
    def test_dates(self):
        self.assertEqual(g.parse_date("12/3/2026"), date(2026, 12, 3))
        self.assertEqual(g.parse_date("01/07/2027"), date(2027, 1, 7))
        self.assertEqual(g.parse_date("2026-12-13"), date(2026, 12, 13))
        self.assertIsNone(g.parse_date(""))

    def test_opening(self):
        self.assertEqual(g.opening_of("Answer clip", "x. Opening: self test."), "self test")
        self.assertEqual(g.opening_of("Self test clip", "Opening: demo"), "demo")
        for kind, want in {"Self test clip": "self test", "Drill clip": "demo",
                           "Proof clip": "demo", "Single cue clip": "demo",
                           "Answer clip": "demo", "Myth clip": "talk",
                           "Mechanism clip (both drills stacked)": "talk",
                           "Carousel": None, "Offer clip": None, "Trial Reel": None}.items():
            self.assertEqual(g.opening_of(kind, ""), want, kind)

    def test_ask(self):
        for cta, want in {"Comment BACK and I'll send you the free guide.": "guide",
                          "Outro card: FREE LOW BACK GUIDE / COMMENT BACK": "guide",
                          "Knee guide is coming. Comment KNEE": "guide",
                          "Save this for your next session": "save",
                          "Send this to the friend who complains about their back": "send",
                          "Comment the next lie you want busted": "comment",
                          "Which side drops? Tell me in the comments.": "comment",
                          "Does your hip drop on one leg?": "comment",
                          "Posted (before CTA rules)": None, "": None}.items():
            self.assertEqual(g.ask_of(cta), want, cta)

    def test_rate_and_growth_id(self):
        [p] = load([perf()], "Growth: G01. Opening: self test")
        self.assertEqual((p["actions"], p["rate"], p["growth_id"]), (4, 0.02, "G01"))

    def test_dropped_rows(self):
        for row in (perf(platform="TT"), perf(days="6"), perf(reach=""),
                    perf(reach="0"), perf(saves=""), perf(shares=""),
                    perf(notes="filler"), perf(kind="Trial Reel")):
            self.assertEqual(load([row]), [], row)
        self.assertEqual(load([perf()], kind="Carousel"), [])

    def test_short_row_is_dropped(self):
        self.assertEqual(load([["A", "1/4/2027", "x", "IG", "8", "200"]]), [])

    def test_filler(self):
        self.assertEqual(load([perf()], "slot filled with FILLER: FB01"), [])
        self.assertEqual(len(load([perf()], "fills the slot per FILLER if missing")), 1)

    def test_closest_to_day_seven(self):
        [p] = load([perf(days="23"), perf(days="3"), perf(days="16")])
        self.assertEqual(p["days_live"], 16)


class Deciding(unittest.TestCase):
    def test_bar(self):
        rest = [post(.01)] * 3
        self.assertFalse(g.clears_bar([post(.05)] * 2, rest)[0])
        self.assertFalse(g.clears_bar([post(.05)] * 3, rest[:2])[0])
        self.assertFalse(g.clears_bar([post(.05, reach=20)] * 3 + [post(.05, reach=20)], rest)[0])
        self.assertFalse(g.clears_bar([post(.0119, reach=10000)] * 3, rest)[0])
        self.assertTrue(g.clears_bar([post(.012)] * 3, rest)[0])
        self.assertTrue(g.clears_bar([post(.01)] * 3, [post(0)] * 3)[0])
        self.assertFalse(g.clears_bar([post(0), post(0), post(.05)], [post(0)] * 3)[0])
        self.assertFalse(g.clears_bar([post(.001), post(.02), post(.2)], [post(.015)] * 3)[0])

    WIN = [post(.05, "self test")] * 3 + [post(.01)] * 3

    def test_collection_period(self):
        out = g.decide(self.WIN, [], date(2026, 12, 26))
        self.assertEqual((out["action"], out["reason"]), ("none", "collecting data"))

    def test_winner(self):
        out = g.decide(self.WIN, [], TODAY)
        self.assertEqual((out["action"], out["lever"], out["value"], out["id"], len(out["posts"])),
                         ("change", "OPENING", "self test", "G01", 3))
        self.assertEqual(g.decide(self.WIN, log("Dropped", "ASK", "send", gid="G07"), TODAY)["id"], "G08")

    def test_not_allowed_to_win(self):
        for posts in ([post(.05, "talk")] * 3 + [post(.01)] * 3,
                      [post(.05, ask="guide")] * 3 + [post(.01)] * 3):
            self.assertEqual(g.decide(posts, [], TODAY)["action"], "none")

    def test_demo_is_default(self):
        out = g.decide([post(.05)] * 3 + [post(.01, "talk")] * 3, [], TODAY)
        self.assertEqual((out["action"], out["reason"]), ("none", "already the default"))

    def test_blocked(self):
        for status in ("Active", "Kept"):
            self.assertEqual(g.decide(self.WIN, log(status, value="demo"), TODAY)["action"], "none")
        for status in ("Dropped", "No result"):
            for closed, want in {"1/29/2027": "none", "12/5/2026": "none",
                                 "12/4/2026": "change", "": "none"}.items():
                rows = log(status, decided="10/1/2026", closed=closed)
                self.assertEqual(g.decide(self.WIN, rows, TODAY)["action"], want, (status, closed))

    def test_undo_blocks_until_cleared(self):
        rows = log("Undo", decided="1/2/2026", closed="1/3/2026")
        self.assertEqual(g.decide(self.WIN, rows, TODAY)["action"], "none")

    def test_larger_gap_wins(self):
        posts = self.WIN + [post(.01)] * 2 + [post(.2, "demo", "send")] * 3
        self.assertEqual(g.decide(posts, [], TODAY)["lever"], "ASK")

    def test_old_posts_ignored(self):
        old = [dict(p, post_date=TODAY - timedelta(days=57)) for p in self.WIN]
        self.assertEqual(g.decide(old, [], TODAY)["action"], "none")

    def check(self, n, rate, **kw):
        posts = [post(rate, gid="G01")] * n + [post(.01)] * 3
        return [c["verdict"] for c in g.check_due(posts, log(**kw), TODAY)]

    def test_checks(self):
        self.assertEqual(self.check(3, .05, check="1/31/2027"), [])
        self.assertEqual(self.check(3, .05, status="Undo"), [])
        self.assertEqual(self.check(3, .05), ["Kept"])
        self.assertEqual(self.check(3, .01), ["Dropped"])
        self.assertEqual(self.check(2, .05), ["Extend"])
        self.assertEqual(self.check(2, .05, notes="Extended"), ["No result"])

    def test_check_ignores_older_and_other_changed_posts(self):
        posts = [post(.05, gid="G01")] * 3 + [post(.5, days_ago=40)] * 3 \
            + [post(.5, gid="G02")] * 3 + [post(.01)] * 3
        self.assertEqual(g.check_due(posts, log(), TODAY)[0]["verdict"], "Kept")
        self.assertEqual(g.check_due(posts[:9], log(), TODAY)[0]["verdict"], "Extend")

    def test_never_used(self):
        self.assertEqual(self.check(0, 0, first="", check=""), ["No result"])
        self.assertEqual(self.check(0, 0, first="", check="", decided="1/3/2027"), [])

    def test_two_digit_year(self):
        self.assertEqual(self.check(3, .05, first="1/2/27", check="1/30/27"), ["Kept"])

    def test_bad_or_missing_dates_stop_the_run(self):
        for kw in ({"first": "Jan 2, 2027"}, {"check": "soon"}, {"decided": "x"},
                   {"first": ""}, {"check": ""}):
            with self.assertRaises(ValueError, msg=kw):
                self.check(3, .05, **kw)


class Cli(unittest.TestCase):
    def run_cli(self, data):
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            json.dump(data, f)
            f.flush()
            return subprocess.run([sys.executable, str(ROOT / "scripts/growth_review.py"), f.name,
                                   "--today", "2027-01-30"], capture_output=True, text=True)

    def test_empty_log(self):
        r = self.run_cli({"performance": [PERF, perf()],
                          "queue": [QUEUE, ["A", "Self test clip", "", "Save this"]], "log": []})
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual((len(out["ranked"]), out["decision"]["action"], out["checks"]), (1, "none", []))

    def test_missing_header(self):
        r = self.run_cli({"performance": [PERF], "queue": [["Clip ID", "Notes", "CTA"]], "log": []})
        self.assertEqual(r.returncode, 2)
        self.assertIn("Clip Type", r.stderr)


if __name__ == "__main__":
    unittest.main()
