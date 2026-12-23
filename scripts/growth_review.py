#!/usr/bin/env python3
"""Pick at most one content change a week from tracker results.

Usage: python3 scripts/growth_review.py INPUT.json --today YYYY-MM-DD

INPUT.json holds raw sheet values, header row first:
{"performance": [[...]], "queue": [[...]], "log": [[...]]}
The rules behind the numbers live in rules/growth_review.md.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta
from statistics import median

START = date(2026, 12, 27)  # the collection period ends here (rules/performance.md)
WINDOW = timedelta(days=56)
UNUSED_AFTER = timedelta(days=28)
MIN_POSTS, MIN_ACTIONS, MIN_LIFT = 3, 5, 1.2
LEVERS = {"OPENING": ("opening", ("self test", "demo")),
          "ASK": ("ask", ("save", "send", "comment"))}
DEFAULTS = {("OPENING", "demo")}


def parse_date(text):
    for fmt in ("%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(text).strip(), fmt).date()
        except ValueError:
            pass
    return None


def number(text):
    """A float, or None for a blank cell. Blank means no data, never zero."""
    try:
        return float(str(text).replace(",", "").strip())
    except ValueError:
        return None


def opening_of(clip_type, notes):
    tagged = re.findall(r"Opening: (self test|demo)", notes, re.I)
    if tagged:
        return tagged[-1].lower()
    kind = clip_type.strip().lower()
    if kind == "self test clip":
        return "self test"
    if kind in ("drill clip", "proof clip", "single cue clip", "answer clip"):
        return "demo"
    if kind == "myth clip" or kind.startswith("mechanism clip"):
        return "talk"
    return None


def ask_of(cta):
    if re.search(r"comment (back|shoulder|knee)\b", cta, re.I):
        return "guide"
    text = cta.strip().lower()
    for word in ("save", "send"):
        if text.startswith(word):
            return word
    if re.search(r"\bcomment\b|\btell me\b|\?$", text):
        return "comment"
    return None


def rows_by_name(values, names, tab):
    """Rows as dicts. A header matches when it starts with the wanted name."""
    header = [str(h).strip() for h in values[0]] if values else []
    where = {}
    for name in names:
        exact = [i for i, h in enumerate(header) if h == name]
        found = exact or [i for i, h in enumerate(header) if h.startswith(name)]
        if not found:
            raise ValueError(f"{tab}: no column named {name}")
        where[name] = found[0]
    return [{n: str(row[i]) if i < len(row) else "" for n, i in where.items()}
            for row in values[1:]]


def load_posts(performance, queue):
    """Instagram reels with usable numbers, one entry per clip."""
    plan = {r["Clip ID"]: r for r in rows_by_name(
        queue, ["Clip ID", "Clip Type", "Notes", "CTA"], "queue") if r["Clip ID"]}
    best = {}
    for r in rows_by_name(performance, ["Clip ID", "Post Date", "Clip Type", "Platform",
                                        "Days Live", "Reach (IG)", "Saves (IG)", "Shares",
                                        "Notes"], "performance"):
        row = plan.get(r["Clip ID"])
        posted = parse_date(r["Post Date"])
        days, reach, saves, shares = (number(r[k]) for k in (
            "Days Live", "Reach (IG)", "Saves (IG)", "Shares"))
        if (r["Platform"] != "IG" or not row or not posted or not reach
                or None in (days, saves, shares) or days < 7
                or r["Clip Type"].strip().lower() == "trial reel"
                or "filler" in r["Notes"].lower() or "FILLER:" in row["Notes"]):
            continue
        opening = opening_of(row["Clip Type"], row["Notes"])
        if opening is None:  # carousels, offers and filler rows are not compared
            continue
        gid = re.search(r"Growth: (G\d+)", row["Notes"])
        post = {"clip_id": r["Clip ID"], "post_date": posted, "days_live": int(days),
                "reach": int(reach), "actions": int(saves + shares),
                "rate": (saves + shares) / reach, "opening": opening,
                "ask": ask_of(row["CTA"]), "growth_id": gid.group(1) if gid else None}
        old = best.get(post["clip_id"])
        if old is None or post["days_live"] < old["days_live"]:
            best[post["clip_id"]] = post
    return list(best.values())


def clears_bar(group, rest):
    if len(group) < MIN_POSTS or len(rest) < MIN_POSTS:
        return False, f"needs {MIN_POSTS} posts on each side, has {len(group)} and {len(rest)}"
    total = sum(p["actions"] for p in group)
    if total < MIN_ACTIONS:
        return False, f"needs {MIN_ACTIONS} saves plus shares, has {total}"
    rates = sorted(p["rate"] for p in group)
    mine, other = median(rates), median(p["rate"] for p in rest)
    summary = f"median {mine:.2%} against {other:.2%}"
    if mine <= other or mine < other * MIN_LIFT - 1e-12:
        return False, f"{summary}, not 20 percent higher"
    if median(rates[:-1]) <= other:
        return False, f"{summary}, but one post carries it"
    return True, summary


def read_log(log):
    if not log:
        return []
    rows = [r for r in rows_by_name(log, ["ID", "Decided", "Lever", "Value", "Status", "Closed",
                                          "First Post Date", "Check Date", "Notes"], "log")
            if r["ID"]]
    for r in rows:
        for name in ("Decided", "First Post Date", "Check Date", "Closed"):
            if r[name].strip() and parse_date(r[name]) is None:
                raise ValueError(f"log {r['ID']}: can't read {name} {r[name]!r}")
    return rows


def is_blocked(lever, value, rows, today):
    for r in rows:
        if r["Lever"].strip().upper() != lever:
            continue
        status, closed = r["Status"].strip().lower(), parse_date(r["Closed"])
        if status in ("active", "kept"):
            return True
        if r["Value"].strip().lower() != value:
            continue
        # An undo lasts until Josh clears it. Other endings expire 56 days after they closed.
        if status == "undo" or closed is None or closed >= today - WINDOW:
            return True
    return False


def decide(posts, log, today):
    if today < START:
        return {"action": "none", "reason": "collecting data"}
    recent = [p for p in posts if p["post_date"] >= today - WINDOW]
    rows, winners, notes, default_leads = read_log(log), [], [], False
    for lever, (key, values) in LEVERS.items():
        known = [p for p in recent if p[key]]
        for value in values:
            group = [p for p in known if p[key] == value]
            rest = [p for p in known if p[key] != value]
            ok, why = clears_bar(group, rest)
            if ok and (lever, value) in DEFAULTS:
                default_leads = True
            elif ok and not is_blocked(lever, value, rows, today):
                gap = median(p["rate"] for p in group) - median(p["rate"] for p in rest)
                winners.append((gap, lever, value, [p["clip_id"] for p in group], why))
            else:
                notes.append(f"{lever} {value}: {'already in the log' if ok else why}")
    if winners:
        _, lever, value, clips, why = max(winners)
        used = [int(m.group(1)) for r in rows if (m := re.fullmatch(r"G(\d+)", r["ID"].strip()))]
        return {"action": "change", "id": f"G{max(used, default=0) + 1:02d}", "lever": lever,
                "value": value, "posts": clips, "reason": why}
    reason = "already the default" if default_leads else "nothing clears the bar"
    return {"action": "none", "reason": reason, "details": notes}


def check_due(posts, log, today):
    checks = []
    for r in read_log(log):
        if r["Status"].strip().lower() != "active":
            continue
        gid = r["ID"].strip()
        first, due, decided = (parse_date(r[k]) for k in ("First Post Date", "Check Date", "Decided"))
        tagged = any(p["growth_id"] == gid for p in posts)
        if (first is None and tagged) or (first and due is None):
            raise ValueError(f"log {gid}: First Post Date or Check Date is missing")
        if first is None:
            if decided and today - decided >= UNUSED_AFTER:
                checks.append({"id": gid, "verdict": "No result", "reason": "never used on a post"})
            continue
        if due is None or due > today:
            continue
        since = [p for p in posts if p["post_date"] >= first]
        group = [p for p in since if p["growth_id"] == gid]
        rest = [p for p in since if p["growth_id"] is None]
        ok, why = clears_bar(group, rest)
        if len(group) < MIN_POSTS or len(rest) < MIN_POSTS:
            verdict = "No result" if "extended" in r["Notes"].lower() else "Extend"
        else:
            verdict = "Kept" if ok else "Dropped"
        checks.append({"id": gid, "verdict": verdict, "reason": why})
    return checks


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input")
    ap.add_argument("--today", required=True, type=date.fromisoformat)
    args = ap.parse_args()
    try:
        with open(args.input) as f:
            data = json.load(f)
        posts = load_posts(data["performance"], data["queue"])
        out = {"ranked": sorted(posts, key=lambda p: -p["rate"]),
               "decision": decide(posts, data["log"], args.today),
               "checks": check_due(posts, data["log"], args.today)}
    except (KeyError, ValueError, OSError) as e:
        print(f"growth_review: {e}", file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
