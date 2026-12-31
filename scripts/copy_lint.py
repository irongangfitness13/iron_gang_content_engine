#!/usr/bin/env python3
"""Mechanical copy check for Iron Gang runs (rules/review.md, step 1).

Input: a JSON list of pieces, each {"id": "...", "kind": "...", "text": "..."}.
Kinds:
  story          every story clip, card, guide or photo (rules/story_text_formula.md). Also needs
                 "card" (clip, talking, cue, myth, ask, guide, teaser, photo), "shows" (what the viewer sees) and
                 the four steps "problem", "pain", "disrupt", "solution", in the exact words of "text"
  overlay        on screen title, hook, cover text, carousel cover
  label          exercise names, card headers, end card (exempt from length and sentence checks)
  subject        email subject line
  youtube_title  YouTube title
  caption        Instagram or Facebook feed caption. Also needs "problem", "pain", "disrupt" and "solution",
                 each in the exact words of "text", in that order.
                 Paragraphs of 30 words at most, with a blank line between them (same for TikTok)
  caption_tiktok TikTok feed caption (same four steps)
  description    YouTube description or trial reel caption (too short for the four steps; never a feed caption)
  slide          carousel slide body
  story_text     story text exempt from the four steps (offer, or "exempt": "email" or "gear")
  script         whole talking head or voiceover script (same four steps as a caption)
  spoken_hook    a trial reel's spoken first line on its own
  email          email body (ends on the apply line)
  gbp            Google Business post

Add "offer": true to a piece that is one of the OFFER SPOTS in rules/guides_and_ctas.md (the offer post,
the weekly offer story, the newsletter). It may name The Foundation Build and $400, and no other price.

Usage:
  python3 scripts/copy_lint.py review.json [--names "Name1,Name2"]
  python3 scripts/copy_lint.py --self-test

Prints one line per finding: BLOCK (must fix before scheduling) or WARN (look again).
Exit code 1 if any BLOCK. It never prints anything but the piece id, the rule and the matched words.
"""
import json
import re
import sys

POST_KINDS = {"overlay", "label", "subject", "youtube_title", "caption", "caption_tiktok",
              "slide", "story_text", "story", "script", "gbp", "description", "spoken_hook"}
STEP_KINDS = {"caption", "caption_tiktok", "script"}
HEADLINE_KINDS = {"overlay", "subject", "youtube_title"}

I = re.IGNORECASE

# (pattern, rule, severity, kinds it applies to or None for all)
CHECKS = [
    (re.compile(r"[‒–—―]"), "dash character (no dashes)", "BLOCK", None),
    (re.compile(r"\s--?\s"), "hyphen used as a dash", "BLOCK", None),
    (re.compile(r"\bJOSH:"), "JOSH: placeholder left in", "BLOCK", None),
    # Guides and CTAs (posts only; pieces marked "offer" skip the rules in OFFER_OK)
    (re.compile(r"\b(plans?|(?<!your )(?<!your whole )(?<!your entire )(?<!your current )programs?)\b", I), "say free guide, never plan or program", "BLOCK", POST_KINDS),
    (re.compile(r"\b(rebuild plans?|low back rebuild|shoulder rebuild|knee rebuild|foundation build)\b", I),
     "paid offer named in a post", "BLOCK", POST_KINDS),
    (re.compile(r"\b(apply for coaching|book the consult|see if you'?re a fit)\b", I),
     "website sales CTA in a post", "BLOCK", POST_KINDS),
    (re.compile(r"(\$\s?\d|\bprice\b|\bpresale\b)", I), "price or presale in a post", "BLOCK", POST_KINDS),
    (re.compile(r"\$\s?\d[\d,]*\s*(/|a |per )\s*mo(nth)?\b", I), "monthly price in public copy", "BLOCK", None),
    (re.compile(r"irongangfit\.com/knee", I), "knee guide is not live", "BLOCK", None),
    (re.compile(r"\b(?i:reply)\s+(?i:with\s+)?[\"']?(BACK|SHOULDER|KNEE)\b"), "emails never ask readers to reply BACK, SHOULDER or KNEE", "BLOCK", {"email"}),
    # Coaching guardrails
    (re.compile(r"\btripod\b", I), "tripod cue (say big-toe ball and inside heel)", "BLOCK", None),
    (re.compile(r"\b(metatarsals?|pinky)\b", I), "foot wording (say big-toe ball and inside heel)", "BLOCK", None),
    (re.compile(r"\b(knees out|spread the floor)\b", I), "knees out cue", "BLOCK", None),
    (re.compile(r"\b(big toe heavy|(press|push|drive)(ing)? (down )?(through|into) the big toe|pressure on the big toe)\b", I),
     "big toe pressure cue (say big-toe ball and inside heel)", "BLOCK", None),
    (re.compile(r"\b(sit|sitting)( your| the)? hips back\b", I), "sit the hips back cue", "BLOCK", None),
    (re.compile(r"\b(push|pushing|send|sending)( your| the)? hips back\b", I), "hips back cue: fine for a hinge, never for a squat", "WARN", None),
    # Talk to the viewer, not about Josh (rules/headlines.md)
    (re.compile(r"\b(my clients?|(people|clients) I (train|coach|work with)|I (don'?t )?(train|coach)|I want them|in my experience)\b", I),
     "about Josh (say it to the viewer as you)", "BLOCK", None),
    # Work and job metaphors (VOICE rule)
    (re.compile(r"\b(overtime|clock(s|ed|ing)? (in|out)|call(s|ed|ing)? in sick|job description|corner office|payroll|paying the bill|demoted|promotion)\b", I),
     "work or job metaphor", "BLOCK", None),
    (re.compile(r"\b(day off|doing (its|their|his|her|the) job|fill(s|ed|ing)? in for|cover(s|ed|ing)? for|\bboss\b|employee|fired|hired|quit(s|ting)?)\b", I),
     "possible work or job metaphor", "WARN", None),
]

OFFER_OK = {"say free guide, never plan or program", "paid offer named in a post",
            "website sales CTA in a post", "price or presale in a post"}
OFFER_BAD = re.compile(r"\b(plans?|rebuild plans?|low back rebuild|shoulder rebuild|knee rebuild|book the consult|"
                       r"see if you'?re a fit|presale|discount|credited|spots? left)\b", I)
PRICE = re.compile(r"\$\s?(\d+(?:,\d{3})*)")
# Clear and useful in all social copy (Josh, 12/31/2026, rules/headlines.md)
SHORTHAND = re.compile(r"\b(anterior|posterior|proximal|distal|rib flare|ribs? (flare[sd]?|flaring|down)|(hold|holds|holding|keep|keeps|keeping) your ribs down|"
                       r"diaphragm|(internal|external)(ly)? rotat(e|es|ion)|femurs?|femoral|lumbar|thoracic|erectors?|QL|serratus|"
                       r"scapulas?|scapular?|pronat(e|es|ion)|supinat(e|es|ion)|eccentric|concentric|isometric|hypertrophy|"
                       r"propriocepti\w+|kinetic chain|(frontal|sagittal|transverse) plane|stay stacked|pressure management)\b", I)
PARA_KINDS = {"caption", "caption_tiktok"}
PARA_WORDS, SLIDE_WORDS = 30, 40

KEYWORD = re.compile(r"\b(BACK|SHOULDER|KNEE)\b(?=.{0,40}\bguide\b)")

EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]")
HASHTAG = re.compile(r"(?<![\w&])#(\w+)")
HEDGE = re.compile(r"\b(probably|most likely|for most people|might|may)\b", I)
DISRUPT = re.compile(r"\b(isn'?t|is not|aren'?t|won'?t|not your|not the|never|stop)\b", I)

# Stories: Problem, Pain, Disrupt, Solution, in that order (Josh, 12/26/2026)
STORY_STEPS = {c: ("problem", "pain", "disrupt", "solution") for c in ("clip", "talking", "cue", "myth", "ask", "guide", "photo")}
STORY_STEPS["teaser"] = ("problem", "pain", "disrupt")
STORY_ID = re.compile(r"\bstor(?:y|ies)\b|\b(?:AM|PM|Midday)\b", I)
STORY_EXEMPT = {"email", "gear"}


def words(text):
    return [w for w in re.split(r"\s+", re.sub(r"[^\w'\s]", " ", text)) if w]


def flat(text):
    return " ".join(words(str(text or "").lower().replace("\u2019", "'")))


def lint_steps(p, pid, text):
    """A caption or script carries all four steps, in its own words and in order."""
    out, body, at, seen = [], " " + flat(text) + " ", 0, set()
    for step in ("problem", "pain", "disrupt", "solution"):
        said = flat(p.get(step))
        if not said:
            out.append(("BLOCK", pid, "caption or script step missing", step))
            continue
        if said in seen:
            out.append(("BLOCK", pid, "two steps use the same words", step))
            continue
        seen.add(said)
        found = body.find(" " + said + " ", at)
        if found < 0:
            out.append(("BLOCK", pid, "step not in the text in order", step))
        else:
            at = found + len(said) + 1
    if flat(p.get("disrupt")) and not HEDGE.search(str(p["disrupt"])):
        out.append(("WARN", pid, "disrupt has no hedge", "none"))
    return out


def lint_story(p, pid, text):
    """The four steps are all there, on screen and in order."""
    card = p.get("card")
    if card not in STORY_STEPS:
        return [("BLOCK", pid, "story needs a card type", str(card))]
    out = []
    if not flat(p.get("shows")):
        out.append(("BLOCK", pid, "story needs shows (what the viewer sees)", "missing"))
    screen, at, seen = " " + flat(text) + " ", 0, set()
    for step in STORY_STEPS[card]:
        said = flat(p.get(step))
        if not said:
            out.append(("BLOCK", pid, "story step missing", step))
            continue
        if said in seen:
            out.append(("BLOCK", pid, "two story steps use the same words", step))
            continue
        seen.add(said)
        if card == "talking" and step != "problem":
            continue  # his spoken words may carry it
        found = screen.find(" " + said + " ", at)
        if found < 0:
            out.append(("BLOCK", pid, "story step not on screen in order", step))
        else:
            at = found + len(said) + 1
    for step in STORY_STEPS[card]:
        n, cap = len(words(str(p.get(step) or ""))), 11 if step == "problem" else 14
        if n > cap and card != "talking":
            out.append(("BLOCK", pid, f"story line too long ({step}, {cap} words)", str(n)))
    if card in ("teaser", "myth") and flat(p.get("problem")):
        title = next((part for part in re.split(r"\s+/\s+|\n", text) if flat(p["problem"]) in flat(part)), "")
        if len(words(title)) > 8:
            out.append(("BLOCK", pid, "card title over 8 words: one clear thought", str(len(words(title)))))
    if len(words(text)) > 45:
        out.append(("BLOCK", pid, "story over 45 words in all", str(len(words(text)))))
    if "disrupt" in STORY_STEPS[card] and flat(p.get("disrupt")) and not HEDGE.search(str(p["disrupt"])):
        out.append(("BLOCK", pid, "story disrupt needs one hedge", "none"))
    if len(HEDGE.findall(text)) > 1:
        out.append(("WARN", pid, "more than one hedge in a story", str(len(HEDGE.findall(text)))))
    return out


def lint(pieces, names=()):
    out = []
    name_res = [re.compile(r"\b" + re.escape(n.strip()) + r"\b", I) for n in names if n.strip()]
    for p in pieces:
        pid, kind, text = str(p.get("id", "?")), p.get("kind", "caption"), p.get("text", "") or ""
        offer = p.get("offer") is True
        for rx, rule, sev, kinds in CHECKS:
            if kinds is not None and kind not in kinds:
                continue
            if offer and rule in OFFER_OK:
                continue
            m = rx.search(text)
            if m:
                out.append((sev, pid, rule, m.group(0)))
        if offer:
            for rx, rule in ((OFFER_BAD, "not allowed in an offer spot"), (KEYWORD, "guide keyword in an offer spot")):
                if kind != "email" and rx.search(text):
                    out.append(("BLOCK", pid, rule, rx.search(text).group(0)))
            for amount in PRICE.findall(text):
                if amount != "400":
                    out.append(("BLOCK", pid, "only $400 is allowed in an offer spot", "$" + amount))
        for rx in name_res:
            if rx.search(text):
                out.append(("BLOCK", pid, "client name in copy", "(name hidden)"))
        if EMOJI.search(text):
            out.append(("WARN", pid, "emoji", EMOJI.search(text).group(0)))
        bad = [t for t in HASHTAG.findall(text) if t.lower() != "ad"]
        if bad:
            out.append(("BLOCK", pid, "hashtag where none belong", "#" + bad[0]))
        if kind in STEP_KINDS and not offer:
            out.extend(lint_steps(p, pid, text))
        if kind == "story":
            out.extend(lint_story(p, pid, text))
        elif kind in ("overlay", "story_text") and not offer and p.get("exempt") not in STORY_EXEMPT and STORY_ID.search(pid):
            out.append(("BLOCK", pid, "story must use kind story with its four steps", kind))
        if kind == "overlay":
            for line in [l for l in re.split(r"\s*/\s*|\n", text) if l.strip()]:
                n = len(words(line))
                if n > 8:
                    out.append(("BLOCK", pid, "on screen line over 8 words", str(n)))
        if kind == "story_text" and not offer:
            for sentence in re.split(r"(?<=[.?!])\s+|\s+/\s+|\n|\b(?:THE LIE|THE TRUTH):", text):
                n = len(words(sentence))
                if n > 10:
                    out.append(("BLOCK", pid, "story card sentence over 10 words", str(n)))
        if kind in POST_KINDS - {"label"}:
            m = SHORTHAND.search(text)
            if m:
                out.append(("WARN", pid, "coaching term (say it plainly, or explain it in the same sentence)", m.group(0)))
        if kind in PARA_KINDS and not offer:
            for para in re.split(r"\n\s*\n", text):
                if len(words(para)) > PARA_WORDS:
                    out.append(("BLOCK", pid, "caption paragraph over 30 words (add a blank line)", str(len(words(para)))))
        if kind == "slide" and len(words(text)) > SLIDE_WORDS:
            out.append(("WARN", pid, "slide over 40 words (cut it, unless it lists red flags)", str(len(words(text)))))
        if kind == "subject" and len(text) > 45:
            out.append(("WARN", pid, "subject over about 45 characters", str(len(text))))
        if kind == "youtube_title" and len(text) > 60:
            out.append(("WARN", pid, "YouTube title over about 60 characters", str(len(text))))
        if kind in HEADLINE_KINDS or kind in ("script", "spoken_hook"):
            first = re.split(r"(?<=[.?!])\s|\n|\s/\s", text.strip(), maxsplit=1)[0]
            if kind in HEADLINE_KINDS:
                first = text
            if DISRUPT.search(first) and not HEDGE.search(first) and not first.rstrip().endswith("?"):
                out.append(("WARN", pid, "disrupt may need one hedge (probably, most likely, for most people)",
                            DISRUPT.search(first).group(0)))
    return out


HIP = {"problem": "Does one hip drop when you climb the stairs?", "pain": "Does it still drop after all those reps on the hip machine?",
       "disrupt": "You probably don't need that machine.", "solution": "Train it standing up.",
       "text": "Does one hip drop when you climb the stairs? Does it still drop after all those reps on the hip machine?\n\n"
               "You probably don't need that machine. The seat holds you still, and the stairs don't.\n\nTrain it standing up.\n\n"
               "Send this to the friend who lives on the hip abduction machine"}


def self_test():
    cases = [
        ({"id": "a", "kind": "overlay", "text": "LOW BACK DOING YOUR TWISTING? / YOUR HIPS SHOULD STAY STILL."}, set()),
        ({"id": "b", "kind": "overlay", "text": "Your core — not weak"}, {"dash character (no dashes)"}),
        ({"id": "c", "kind": "caption", "text": "Grab the free plan in my bio."}, {"say free guide, never plan or program"}),
        ({"id": "d", "kind": "email", "text": "The Low Back Rebuild plan opens Friday."}, set()),
        ({"id": "e", "kind": "caption", "text": "Your glutes are pulling overtime."}, {"work or job metaphor"}),
        ({"id": "f", "kind": "slide", "text": "Use a tripod foot and push knees out."}, {"tripod cue (say big-toe ball and inside heel)", "knees out cue"}),
        ({"id": "g", "kind": "overlay", "text": "THIS IS A VERY LONG LINE THAT HAS TOO MANY WORDS"}, {"on screen line over 8 words"}),
        ({"id": "h", "kind": "subject", "text": "Your core isn't weak"}, {"disrupt may need one hedge (probably, most likely, for most people)"}),
        ({"id": "i", "kind": "overlay", "text": "Your core (probably) isn't the problem"}, set()),
        ({"id": "j", "kind": "caption", "text": "Squat with a plank first. Comment BACK and I'll send you the free guide."}, set()),
        ({"id": "k", "kind": "story_text", "text": "Sit your hips back #squat"}, {"sit the hips back cue", "hashtag where none belong"}),
        ({"id": "l", "kind": "email", "text": "Reply BACK to get in."}, {"emails never ask readers to reply BACK, SHOULDER or KNEE"}),
        ({"id": "m", "kind": "caption", "text": "Sam asked me this."}, {"client name in copy"}),
        ({"id": "o", "kind": "caption", "offer": True, "text": "Before I write you anything, I watch you move. The Foundation Build is a movement assessment and a custom four-week program. It's $400, one time, and I take six a month. Apply at irongangfit.com/apply. You'll hear back within two business days."}, set()),
        ({"id": "p", "kind": "caption", "text": "Before I write you anything, I watch you move. The Foundation Build is a movement assessment and a custom four-week program. It's $400, one time, and I take six a month. Apply at irongangfit.com/apply. You'll hear back within two business days."},
         {"say free guide, never plan or program", "paid offer named in a post", "price or presale in a post", "caption paragraph over 30 words (add a blank line)"}),
        ({"id": "q", "kind": "story_text", "offer": True, "text": "The Foundation Build is $350."}, {"only $400 is allowed in an offer spot"}),
        ({"id": "r", "kind": "email", "text": "Coaching is $50 a month."}, {"monthly price in public copy"}),
        ({"id": "s", "kind": "caption_tiktok", "text": "try this first #squat"}, {"hashtag where none belong"}),
        ({"id": "t", "kind": "caption_tiktok", "text": "try this first"}, set()),
        ({"id": "u", "kind": "story_text", "text": "Affiliate link. #ad"}, set()),
        ({"id": "v", "kind": "slide", "text": "Press under the big toe metatarsal."}, {"foot wording (say big-toe ball and inside heel)"}),
        ({"id": "w", "kind": "caption", "offer": True, "text": "Comment BACK for the guide. Apply now."}, {"guide keyword in an offer spot"}),
        ({"id": "x", "kind": "story_text", "text": "THE LIE: The hip machine is useless. / THE TRUTH: It builds those muscles fine. It probably just doesn't teach you to stay level on one leg."}, {"story card sentence over 10 words"}),
        ({"id": "y", "kind": "story_text", "text": "You probably don't need the hip machine. / Get strong on one leg instead."}, set()),
        ({"id": "z", "kind": "caption", "text": "My clients don't need the hip machine."}, {"about Josh (say it to the viewer as you)"}),
        ({"id": "aa", "kind": "caption", "text": "Tell me in the comments and I'll send you the free guide."}, set()),
        ({"id": "n", "kind": "caption", "text": "Low-back pain? Push the floor away."}, set()),
        ({"id": "1/2 PM story", "kind": "story", "card": "clip", "shows": "A side plank with the top leg on a box.",
          "problem": "Do your hips always feel tight?", "pain": "You stretch them and it comes right back.",
          "disrupt": "Your inner thighs probably aren't being used.", "solution": "Train your inner thighs to steady your hips.",
          "text": "DO YOUR HIPS ALWAYS FEEL TIGHT? / YOU STRETCH THEM AND IT COMES RIGHT BACK. / YOUR INNER THIGHS PROBABLY AREN'T BEING USED. / TRAIN YOUR INNER THIGHS TO STEADY YOUR HIPS."}, set()),
        ({"id": "s2", "kind": "story", "card": "clip", "shows": "A side plank.", "problem": "Hips feel wobbly on one leg?",
          "disrupt": "Your inner thigh probably holds you up.", "solution": "Press your top leg into the box.",
          "text": "HIPS FEEL WOBBLY ON ONE LEG? / YOUR INNER THIGH PROBABLY HOLDS YOU UP. / PRESS YOUR TOP LEG INTO THE BOX."}, {"story step missing"}),
        ({"id": "s3", "kind": "story", "card": "myth", "problem": "your hamstrings are still tight", "pain": "Stretching and",
          "disrupt": "They're not short.", "solution": "Fix your hip position first.",
          "text": "Stretching and your hamstrings are still tight? / They're not short. / Fix your hip position first."},
         {"story needs shows (what the viewer sees)", "story step not on screen in order", "story disrupt needs one hedge"}),
        ({"id": "12/27 PM beats", "kind": "overlay", "text": "HIPS FEEL WOBBLY ON ONE LEG?"}, {"story must use kind story with its four steps"}),
        ({"id": "12/28 PM email story", "kind": "story_text", "exempt": "email", "text": "One email a week."}, set()),
        ({"id": "s6", "kind": "story", "card": "teaser", "shows": "A calf raise.", "problem": "Calf raises", "pain": "doing nothing for you?",
          "disrupt": "It's probably how your foot moves.", "text": "Calf raises doing nothing for you? / It's probably how your foot moves."}, set()),
        ({"id": "s12", "kind": "story", "card": "teaser", "shows": "A step.", "problem": "Does your hip drop on stairs", "pain": "after all those machine reps?",
          "disrupt": "The seat probably holds you still.", "text": "Does your hip drop on stairs after all those machine reps? / The seat probably holds you still."}, {"card title over 8 words: one clear thought"}),
        ({"id": "s14", "kind": "story", "card": "myth", "shows": "A damp shirt.", "problem": "Do you feel cheated when a workout leaves you barely sweating?", "pain": "Do you add cardio just to sweat more?",
          "disrupt": "Sweat probably tells you how hot you got.", "solution": "Judge your workout by your lifts.",
          "text": "Do you feel cheated when a workout leaves you barely sweating? / Do you add cardio just to sweat more? / Sweat probably tells you how hot you got. / Judge your workout by your lifts."}, {"card title over 8 words: one clear thought"}),
        ({"id": "s15", "kind": "story", "card": "myth", "shows": "A damp shirt.", "problem": "Does a workout only count if you sweat?", "pain": "Do you add cardio just to sweat more?",
          "disrupt": "Sweat probably tells you how hot you got.", "solution": "Judge your workout by your lifts.",
          "text": "Does a workout only count if you sweat? / Do you add cardio just to sweat more? / Sweat probably tells you how hot you got. / Judge your workout by your lifts."}, set()),
        ({"id": "s13", "kind": "story", "card": "teaser", "shows": "A step.", "problem": "Does your hip drop on the stairs?", "pain": "Has the hip machine never fixed it?",
          "disrupt": "The seat probably holds you still, and the stairs don't.",
          "text": "Does your hip drop on the stairs? / Has the hip machine never fixed it? The seat probably holds you still, and the stairs don't."}, set()),
        ({"id": "s8", "kind": "story", "card": "talking", "shows": "Josh talks to camera.", "problem": "Do your hips feel tight", "pain": "even after stretching?",
          "disrupt": "It's probably not the muscle.", "solution": "Train your inner thighs.", "text": "DO YOUR HIPS FEEL TIGHT EVEN AFTER STRETCHING?"}, set()),
        ({"id": "s9", "kind": "story", "card": "clip", "shows": "A fast split squat.", "problem": "Are your kids beating you in races?",
          "pain": "Are you strong in the gym, but slow where it counts?", "disrupt": "You probably don't train your athleticism enough.",
          "solution": "You don't have to change your whole program to rebuild it.",
          "text": "Are your kids beating you in races? / Are you strong in the gym, but slow where it counts? / You probably don't train your athleticism enough. / You don't have to change your whole program to rebuild it."}, set()),
        ({"id": "s10", "kind": "story", "card": "photo", "shows": "A squat.", "problem": "Do you ever get to the top of the stairs and feel completely worn out?",
          "pain": "It happens daily.", "disrupt": "It's probably not your age.", "solution": "You can build it back.",
          "text": "Do you ever get to the top of the stairs and feel completely worn out? / It happens daily. / It's probably not your age. / You can build it back."}, {"story line too long (problem, 11 words)"}),
        ({"id": "s11", "kind": "caption", "text": "Join my program."}, {"say free guide, never plan or program"}),
        ({"id": "c1", "kind": "caption", **HIP}, set()),
        ({"id": "c2", "kind": "caption_tiktok", **HIP, "text": HIP["text"].lower()}, set()),
        ({"id": "c3", "kind": "script", **HIP, "pain": ""}, {"caption or script step missing"}),
        ({"id": "c4", "kind": "caption", "text": HIP["text"]}, {"caption or script step missing"}),
        ({"id": "c5", "kind": "caption", **HIP, "pain": HIP["problem"]}, {"two steps use the same words"}),
        ({"id": "c6", "kind": "caption", **HIP, "disrupt": HIP["solution"], "solution": HIP["disrupt"]},
         {"step not in the text in order", "disrupt has no hedge"}),
        ({"id": "c7", "kind": "script", **HIP, "pain": "It costs you your balance."}, {"step not in the text in order"}),
        ({"id": "c8", "kind": "script", **HIP, "text": "# W06-Wed hip drop\n" + HIP["text"].replace("'", "\u2019")}, set()),
        ({"id": "c9", "kind": "description", "text": "Hip drops on the stairs? Train it standing up."}, set()),
        ({"id": "c10", "kind": "spoken_hook", "text": "Does your hip drop on the stairs?"}, set()),
        ({"id": "p1", "kind": "caption", **HIP, "text": HIP["text"].replace("\n\n", " ")}, {"caption paragraph over 30 words (add a blank line)"}),
        ({"id": "p2", "kind": "slide", "text": "Your ribs flare when you press."}, {"coaching term (say it plainly, or explain it in the same sentence)"}),
        ({"id": "p3", "kind": "slide", "text": "word " * 41}, {"slide over 40 words (cut it, unless it lists red flags)"}),
        ({"id": "p4", "kind": "label", "text": "Isometric Split Squat"}, set()),
        ({"id": "p5", "kind": "slide", "text": "Slow the way down to three seconds."}, set()),
        ({"id": "s7", "kind": "story", "text": "HELLO"}, {"story needs a card type"}),
    ]
    bad = 0
    for piece, want in cases:
        got = {r for s, i, r, x in lint([piece], names=["Sam"])}
        if "problem" not in piece and "caption or script step missing" not in want:
            got.discard("caption or script step missing")  # these cases only test the word rules
        if got != want:
            bad += 1
            print(f"FAIL {piece['id']}: want {sorted(want)} got {sorted(got)}")
    print("self test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if not argv:
        print(__doc__)
        return 2
    names = []
    if "--names" in argv:
        names = argv[argv.index("--names") + 1].split(",")
    with open(argv[0], encoding="utf-8") as f:
        pieces = json.load(f)
    found = lint(pieces, names)
    for sev, pid, rule, hit in found:
        print(f"{sev} {pid}: {rule}: {hit}")
    blocks = sum(1 for f in found if f[0] == "BLOCK")
    print(f"{len(pieces)} pieces, {blocks} BLOCK, {len(found) - blocks} WARN")
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
