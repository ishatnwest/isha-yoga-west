# -*- coding: utf-8 -*-
"""Real local facts for each town page, so the 26 pages differ by substance and not only by the town name:
- the programs actually held in each town (kept in program_history.json, which grows with every build),
- public venues already used (Sathsang venues; private homes are left out),
- the nearest permanent centres and approximate road distances,
- for a permanent centre, the class towns that look to it.
Distances are estimates from town-centre coordinates (straight line × 1.1 for road, rounded to 5 km) and are shown as "about".
"""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
HIST_PATH = os.path.join(HERE, "program_history.json")

# Town-centre coordinates (permanent centres with a known address use their exact location from data.py instead).
COORDS = {
    "erode": (11.341, 77.717), "perundurai": (11.276, 77.588), "bhavani": (11.446, 77.682), "sathyamangalam": (11.504, 77.239),
    "gobichettipalayam": (11.454, 77.436), "anthiyur": (11.575, 77.590), "kodumudi": (11.077, 77.888), "vellakoil": (10.930, 77.716),
    "kangeyam": (11.006, 77.562), "karur": (10.960, 78.077), "velayuthampalayam": (11.082, 78.007), "namakkal": (11.219, 78.168),
    "rasipuram": (11.460, 78.185), "tiruchengode": (11.380, 77.894), "pallipalayam": (11.367, 77.743), "salem": (11.664, 78.146),
    "salem-swarnapuri": (11.672, 78.135), "salem-steel-plant": (11.715, 78.080), "salem-gugai": (11.648, 78.170),
    "salem-shevapet": (11.654, 78.158), "sankagiri": (11.476, 77.869), "kunjandiyur": (11.810, 77.857), "mettur": (11.786, 77.800),
    "mecheri": (11.852, 77.953), "jalakandapuram": (11.699, 77.876), "attur-vazhapadi": (11.594, 78.600),
}
PRIVATE = re.compile(r"illam|இல்லம்|\banna\b|\bakka\b|அக்கா|அண்ணா", re.I)


def coords(c):
    return (c["lat"], c["lng"]) if c.get("lat") else COORDS.get(c["slug"])


def km(a, b):
    """Approximate road distance in km between two centres (rounded to 5, at least 5)."""
    pa, pb = coords(a), coords(b)
    if not pa or not pb:
        return None
    la1, lo1, la2, lo2 = map(math.radians, (*pa, *pb))
    d = 2 * 6371 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
    return max(5, int(round(d * 1.1 / 5.0)) * 5)


def nearest_permanent(c, centres, k=3):
    out = [(km(c, x), x) for x in centres if x["kind"] == "permanent" and x["slug"] != c["slug"]]
    out = [t for t in out if t[0] is not None]
    out.sort(key=lambda t: t[0])
    return out[:k]


def nearest_class_towns(c, centres, k=3):
    """Closest other towns where classes are held (not permanent centres)."""
    out = [(km(c, x), x) for x in centres if x["kind"] != "permanent" and x["slug"] != c["slug"]]
    return sorted([t for t in out if t[0] is not None], key=lambda t: t[0])[:k]


def served_towns(c, centres):
    """Class towns whose nearest permanent centre is this one."""
    out = [(km(c, x), x) for x in centres if x.get("nearest") == c["slug"]]
    return sorted([t for t in out if t[0] is not None], key=lambda t: t[0])


# ---------------- program history ----------------
def _key(p):
    return "|".join([p["centre"], p["type"], p["start"], (p.get("venue_en") or p.get("venue_ta") or "")[:40]])


def load_history():
    try:
        return json.load(open(HIST_PATH, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def update_history(programs):
    """Add every program the site has listed; the file only grows. Returns the history dict."""
    h = load_history()
    changed = False
    for p in programs:
        k = _key(p)
        if k not in h:
            h[k] = {"centre": p["centre"], "type": p["type"], "start": p["start"], "end": p["end"],
                    "venue_ta": p.get("venue_ta", ""), "venue_en": p.get("venue_en", ""),
                    "batches_ta": list(p.get("batches_ta") or []), "fee": p.get("fee", "")}
            changed = True
    if changed:
        json.dump(h, open(HIST_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    return h


def history_for(slug, hist):
    return sorted([v for v in hist.values() if v["centre"] == slug], key=lambda v: v["start"], reverse=True)


def venues_for(c, hist, sathsang):
    """Public venues used in this town: [(venue_ta, venue_en, kind)] newest first, no private homes, no duplicates."""
    out, seen = [], set()
    for v in history_for(c["slug"], hist):
        ta, en = v.get("venue_ta", ""), v.get("venue_en", "")
        txt = en or ta
        if not txt or PRIVATE.search(txt + ta):
            continue
        k = re.sub(r"\W", "", txt.lower())[:12]
        if k in seen:
            continue
        seen.add(k)
        out.append((tidy(ta or en), tidy(en or ta), v["type"]))
    label = f"{c['ta']} ({c['en']})"
    for s in sathsang.get(label, []):
        txt = s.get("v", "").strip().rstrip(",. ")
        if not txt or PRIVATE.search(txt):
            continue
        k = re.sub(r"\W", "", txt.lower())[:12]
        if k in seen:
            continue
        seen.add(k)
        out.append((tidy(txt), tidy(txt), "sathsang"))
    return out


def tidy(v):
    v = re.sub(r"\s*,\s*", ", ", v.strip().strip(",. ")).replace(" ,", ",").replace("., ", ". ")
    if v.isascii() and sum(ch.islower() for ch in v.split(",")[0]) > 0 and v.split(",")[0] == v.split(",")[0].lower() or (v.isascii() and v[:1].islower()):
        v = " ".join(w if w.isupper() else w[:1].upper() + w[1:] for w in v.split(" "))
    return v


def load_sathsang():
    try:
        return json.load(open(os.path.join(HERE, "sathsang_venues.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return {}
