# -*- coding: utf-8 -*-
"""Daily Sadhguru quote in Tamil, read from Isha's own page https://isha.sadhguru.org/ta/wisdom

fetch(): downloads that page, takes the quote cards from its page data, and merges them into _source/quotes.json
         (newest first, keeps the last 120 days). If the page cannot be read, nothing changes and the site
         keeps showing the quotes it already has – the build never fails because of this.
load():  the saved quotes, for gen.py
Run by the GitHub Action every hour before the build:  python3 _source/quotes.py
"""
import json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "quotes.json")
SOURCE = "https://isha.sadhguru.org/ta/wisdom"
KEEP = 120


def load():
    try:
        return json.load(open(PATH, encoding="utf-8"))
    except (OSError, ValueError):
        return []


def _cards(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get("posts"), dict) and isinstance(obj["posts"].get("cards"), list):
            return obj["posts"]["cards"]
        for v in obj.values():
            r = _cards(v)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = _cards(v)
            if r:
                return r
    return None


def fetch():
    try:
        req = urllib.request.Request(SOURCE, headers={"User-Agent": "Mozilla/5.0 (IshaYogaWest site build; +https://ishatnwest.org)", "Accept-Language": "ta,en"})
        page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', page, re.S)
        cards = _cards(json.loads(m.group(1))) if m else None
        if not cards:
            print("Quotes: page read, but no quote list found – keeping the saved quotes.")
            return False
        new = [{"d": c["createdAt"][:10], "t": " ".join(c.get("summary", "").split()),
                "u": "https://isha.sadhguru.org" + c["url"]} for c in cards
               if c.get("contentType") == "quotes" and c.get("summary") and c.get("createdAt") and c.get("url")]
    except Exception as ex:                       # network, Cloudflare, layout change …
        print("Quotes: could not read", SOURCE, "–", ex, "– keeping the saved quotes.")
        return False
    have = {q["d"]: q for q in load()}
    added = [q for q in new if q["d"] not in have]
    for q in new:
        have[q["d"]] = q
    out = sorted(have.values(), key=lambda q: q["d"], reverse=True)[:KEEP]
    json.dump(out, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Quotes: {len(new)} read, {len(added)} new; newest {out[0]['d'] if out else '-'}")
    return True


if __name__ == "__main__":
    fetch()
    sys.exit(0)
