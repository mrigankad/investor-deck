#!/usr/bin/env python3
"""Lint a startup investor deck outline written as markdown or JSON.

Usage:
    python check_deck.py deck.md
    python check_deck.py deck.json

Markdown layout: a "# Company" line, then one "## <slide type>" heading per
slide, a "Headline:" line, and "- " bullets for points. Headings may carry a
number ("## 3. traction"). JSON layout:
{"company": "...", "slides": [{"type": "...", "headline": "...", "points": ["..."]}]}

Checks: slide count (10 to 14), required slides, headline under 12 words,
one message per slide, a source or founder-data tag on every number, bottom-up
market inputs (customers, price, adoption), traction numbers, ask amount,
use-of-funds total of 100 percent, team roles, competition and business model.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import json
import re

REQUIRED = [
    "problem", "solution", "why_now", "market", "product", "traction",
    "business_model", "competition", "go_to_market", "team", "ask",
]
KNOWN = set(REQUIRED + ["cover", "use_of_funds"])
ALIASES = {
    "title": "cover", "intro": "cover", "cover slide": "cover",
    "why now": "why_now", "whynow": "why_now",
    "business model": "business_model", "model": "business_model",
    "gtm": "go to market", "go to market": "go_to_market",
    "use of funds": "use_of_funds", "funds": "use_of_funds",
    "the ask": "ask", "raise": "ask",
    "competitors": "competition", "competitive landscape": "competition",
    "roles": "team", "the team": "team",
    "market size": "market", "tam": "market",
}

TAG_SRC = re.compile(r"\[source:\s*([^\]]*)\]", re.I)
TAG_FOUNDER = re.compile(r"\[founder data\]", re.I)
NUM = re.compile(r"\d")
PCT = re.compile(r"(\d+(?:\.\d+)?)\s*(?:%|percent\b)", re.I)
CUSTOMER = re.compile(
    r"\b(customers?|accounts?|sites?|plants?|hospitals?|clinics?|depots?|users?|"
    r"buyers?|units?|firms?|companies|stores?|facilities|households?|fleets?|"
    r"vehicles?|seats?|schools?|farms?|outlets?|operators?|licen[cs]es?)\b", re.I)
PRICE = re.compile(
    r"(\$|£|€|₹|\b(price|prices|acv|arpu|dollars?|usd|eur|gbp|inr|rupees?)\b"
    r"|\bper (year|month|seat|unit|site|account|customer|depot|licen[cs]e)\b"
    r"|/\s?(yr|year|mo|month)\b)", re.I)
SHARE = re.compile(
    r"(%|\b(percent|adoption|penetration|share|conversion|win rate)\b)", re.I)
AMOUNT = re.compile(
    r"(\$|£|€|₹|\b(dollars?|usd|eur|gbp|inr|rupees?|million|crore|lakh|billion)\b"
    r"|\d\s?(m|k|bn|cr)\b)", re.I)
ROLE = re.compile(
    r"\b(CEO|CTO|COO|CFO|CPO|CMO|CRO|VP|head|lead|founder|co-founder|engineer|"
    r"director|advisor|chief|designer|operations|sales)\b", re.I)
ALT = re.compile(
    r"(?i)\b(alternatives?|status quo|spreadsheets?|in-house|incumbents?|"
    r"competitors?|instead|today|paper)\b")


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)


def strip_tags(text):
    return TAG_FOUNDER.sub("", TAG_SRC.sub("", text))


def has_tag(text):
    for m in TAG_SRC.finditer(text):
        if m.group(1).strip().lower() not in ("", "tbd", "?", "todo", "xx", "tba"):
            return True
    return bool(TAG_FOUNDER.search(text))


def has_number(text):
    return bool(NUM.search(strip_tags(text)))


def word_count(text):
    return len(strip_tags(text).split())


def norm_type(raw):
    t = re.sub(r"^(slide\s*)?\d+\s*[.:)\-]\s*", "", raw.strip(), flags=re.I)
    t = re.sub(r"[-_]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = ALIASES.get(t, t)
    return t.replace(" ", "_")


def parse_md(text):
    company = ""
    slides = []
    cur = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("# "):
            company = line[2:].strip()
            continue
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            cur = {"type": norm_type(m.group(1)), "headline": "", "points": []}
            slides.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r"(?i)^headline\s*:\s*(.+)$", line.strip())
        if m:
            cur["headline"] = m.group(1).strip()
            continue
        m = re.match(r"^\s*[-*]\s+(.+)$", line)
        if m:
            cur["points"].append(m.group(1).strip())
    return company, slides


def load(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if path.lower().endswith(".json"):
        data = json.loads(text)
        slides = [{
            "type": norm_type(s.get("type", "")),
            "headline": s.get("headline", ""),
            "points": list(s.get("points", [])),
        } for s in data.get("slides", [])]
        return data.get("company", ""), slides
    return parse_md(text)


def check_slides(rep, slides):
    types = [s["type"] for s in slides]
    for t in REQUIRED:
        if t not in types:
            rep.add("FAIL", f"missing required slide: {t}")
    for t in sorted(set(types) - KNOWN):
        rep.add("WARN", f"unknown slide type '{t}' is not scored as a required slide")

    for i, s in enumerate(slides, 1):
        label = f"slide {i} ({s['type']})"
        hl, pts = s["headline"], s["points"]
        if not hl:
            rep.add("FAIL", f"{label}: no headline")
        else:
            w = word_count(hl)
            if w >= 12:
                rep.add("FAIL", f"{label}: headline has {w} words, limit is 11")
            elif w <= 2:
                rep.add("WARN", f"{label}: headline is a label, not a message")
            else:
                rep.add("OK", f"{label}: headline {w} words")
        if len(pts) > 5:
            rep.add("WARN", f"{label}: {len(pts)} points, one message per slide")
        untagged = [p for p in [hl] + pts if has_number(p) and not has_tag(p)]
        if untagged:
            rep.add("FAIL", f"{label}: number without source or founder data tag: "
                            f"'{strip_tags(untagged[0])[:70]}'")
        else:
            rep.add("OK", f"{label}: every number is tagged or absent")

    heads = [s["headline"].lower() for s in slides if s["headline"]]
    if len(heads) != len(set(heads)):
        rep.add("WARN", "two slides share a headline")


def check_content(rep, slides):
    by_type = {}
    for s in slides:
        by_type.setdefault(s["type"], s)

    market = by_type.get("market")
    if market:
        mp = [market["headline"]] + market["points"]
        for name, pat in (("customer count", CUSTOMER), ("price per customer", PRICE),
                          ("adoption or share", SHARE)):
            if any(pat.search(strip_tags(p)) and has_number(p) for p in mp):
                rep.add("OK", f"market: bottom-up input present: {name}")
            else:
                rep.add("FAIL", f"market: bottom-up input missing: {name}")
        text = " ".join(mp).lower()
        if "top-down" in text and "bottom" not in text:
            rep.add("WARN", "market: top-down only, show customers x price x adoption")

    traction = by_type.get("traction")
    if traction:
        nums = [p for p in traction["points"] if has_number(p)]
        if not traction["points"]:
            rep.add("FAIL", "traction slide is empty")
        elif not nums:
            rep.add("WARN", "traction has no numbers, say the stage plainly if pre-revenue")
        else:
            rep.add("OK", f"traction: {len(nums)} numeric point(s)")

    ask = by_type.get("ask")
    if ask:
        if any(AMOUNT.search(strip_tags(p)) and has_number(p) for p in ask["points"] + [ask["headline"]]):
            rep.add("OK", "ask: amount stated")
        else:
            rep.add("FAIL", "ask: no amount stated")

    funds = [s for s in slides if s["type"] in ("ask", "use_of_funds")]
    if funds:
        pcts = []
        for s in funds:
            for p in s["points"]:
                pcts += [float(x) for x in PCT.findall(strip_tags(p))]
        if not pcts:
            rep.add("WARN", "use of funds has no percentage split")
        else:
            total = sum(pcts)
            if abs(total - 100) > 0.5:
                rep.add("FAIL", f"use of funds adds to {total:g} percent, must be 100")
            else:
                rep.add("OK", "use of funds adds to 100 percent")

    team = by_type.get("team")
    if team:
        roles = [p for p in team["points"] if ROLE.search(strip_tags(p))]
        if not roles:
            rep.add("FAIL", "team slide names no roles")
        elif len(roles) < 3:
            rep.add("WARN", f"team names {len(roles)} role(s), most decks show three or more")
        else:
            rep.add("OK", f"team: {len(roles)} roles named")

    comp = by_type.get("competition")
    if comp:
        if len(comp["points"]) < 3:
            rep.add("WARN", "competition names fewer than three alternatives")
        else:
            rep.add("OK", "competition names three or more alternatives")
        if any(ALT.search(p) for p in comp["points"] + [comp["headline"]]):
            rep.add("OK", "competition names what customers use today")
        else:
            rep.add("WARN", "competition does not name what customers use today")

    bm = by_type.get("business_model")
    if bm:
        if any(has_number(p) for p in bm["points"]):
            rep.add("OK", "business model has a price or margin number")
        else:
            rep.add("WARN", "business model has no price or margin number")


def main():
    ap = argparse.ArgumentParser(description="Lint an investor deck outline (markdown or JSON).")
    ap.add_argument("deck", help="path to deck.md or deck.json")
    try:
        args = ap.parse_args()
    except SystemExit:
        return 0

    rep = Report()
    try:
        company, slides = load(args.deck)
    except (OSError, ValueError) as exc:
        rep.add("FAIL", f"cannot read deck: {exc}")
        company, slides = "", []

    if slides:
        if not company:
            rep.add("WARN", "no company name line")
        n = len(slides)
        if 10 <= n <= 14:
            rep.add("OK", f"slide count {n} (10 to 14)")
        else:
            rep.add("FAIL", f"slide count {n}, must be 10 to 14")
        check_slides(rep, slides)
        check_content(rep, slides)
    elif not rep.rows:
        rep.add("FAIL", "no slides found")

    for status, msg in rep.rows:
        print(f"{status:<4} {msg}")
    counts = {k: sum(1 for s, _ in rep.rows if s == k) for k in ("OK", "WARN", "FAIL")}
    print(f"\nScore: {rep.score()}/100 (OK {counts['OK']}, WARN {counts['WARN']}, FAIL {counts['FAIL']})")
    return 0


if __name__ == "__main__":
    main()
