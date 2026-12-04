# -*- coding: utf-8 -*-
"""Checks every keyword in keywords.py against the built page and writes keyword-tracker.csv/.xlsx
Usage (from the site folder, after gen.py):  python3 _source/tracker.py ."""
import csv, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from keywords import TOWN, COMPETITOR, GENERIC, NOT_TARGETED, STOP
from data import CENTRES

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
PAGES = {"home": "index.html", "program": "isha-yoga-7-day-program/index.html", "centres": "isha-yoga-centres/index.html", "free": "free-yoga-classes/index.html",
         "kriya": "isha-kriya-meditation-tamil/index.html", "surya": "surya-kriya/index.html"}
PAGES.update({c["slug"]: f"isha-yoga-{c['slug']}/index.html" for c in CENTRES})
EN_PAGES = {k: "en/" + v for k, v in PAGES.items() if k not in ("kriya", "surya")}   # English keywords are checked on the English page
NAMES = {"home": "Home", "program": "7-day program page", "centres": "All centres page", "free": "Free yoga classes page", "article": "(article – not built)",
         "kriya": "Isha Kriya article", "surya": "Surya Kriya article"}
NAMES.update({c["slug"]: f"{c['en']} centre page" for c in CENTRES})
_cache = {}


def page_text(slug):
    if slug not in _cache:
        f = EN_PAGES[slug[3:]] if slug.startswith("en:") else PAGES[slug]
        raw = open(os.path.join(ROOT, f), encoding="utf-8").read()
        head = " ".join(re.findall(r"<title>(.*?)</title>", raw, re.S) + re.findall(r"<h1[^>]*>(.*?)</h1>", raw, re.S))
        meta = " ".join(re.findall(r'<meta name="description" content="(.*?)"', raw))
        body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
        body = html.unescape(re.sub(r"<[^>]+>", " ", body))
        _cache[slug] = (norm(html.unescape(re.sub(r"<[^>]+>", " ", head))), norm(body), norm(html.unescape(meta)))
    return _cache[slug]


def norm(s):
    return " " + re.sub(r"[^\w஀-௿]+", " ", s.lower()).strip() + " "


def tokens(kw):
    return [t for t in norm(kw).split() if t not in STOP]


def has(text, t):
    if re.match(r"[஀-௿]", t):          # Tamil: match on the stem (suffixes vary)
        return t[:max(3, len(t) - 3)] in text
    stem = t[:-1] if t.endswith("s") and len(t) > 4 else t
    variants = {stem, t, {"centre": "center", "center": "centre"}.get(t, t), "thiruchengode" if t == "tiruchengode" else t}
    return any(f" {v}" in text for v in variants)


def check(kw, slug):
    en = not re.search(r"[஀-௿]", kw) and slug in EN_PAGES and os.path.exists(os.path.join(ROOT, EN_PAGES[slug]))
    st, where = _check(kw, "en:" + slug if en else slug)
    return st, ("English page – " if en else "Tamil page – ") + where


def _check(kw, slug):
    head, body, meta = page_text(slug)
    toks = tokens(kw)
    if all(has(head, t) for t in toks):
        return "Used", "Title / H1"
    if all(has(head + body, t) for t in toks):
        return "Used", "Page text"
    missing = [t for t in toks if not has(head + body, t)]
    return "Gap", "Missing: " + ", ".join(missing)


def intent(kw):
    k = kw.lower()
    for words, name in [(("near me", "அருகில்"), "Near me"), (("ladies", "women", "female", "பெண்"), "Ladies / women"),
                        (("fees", "cost", "price", "கட்டண"), "Fees"), (("meditation", "தியான"), "Meditation"),
                        (("contact", "time", "timing"), "Contact / timings"), (("isha", "ஈஷா", "inner engineering", "shambhavi", "ஷாம்பவி"), "Isha / program brand"),
                        (("best",), "Best / comparison")]:
        if any(w in k for w in words):
            return name
    return "Yoga classes (general)"


rows = []
for slug, kws in TOWN.items():
    for kw in kws:
        src = "Pattern (no Google data)" if kw.endswith("|pattern") else "Old Pallipalayam site" if kw.endswith("|old") else "Nearby town (Google suggestion)" if kw.endswith("|near") else "Google suggestion"
        kw = kw.split("|")[0]
        reason = next((v for k, v in NOT_TARGETED.items() if k in kw), None)
        if reason:
            status = "Google listing" if "Google Maps" in reason else ("Waiting" if "free" in kw else "Not targeted")
            rows.append([kw, "TA" if re.search(r"[஀-௿]", kw) else "EN", src, intent(kw), NAMES[slug], status, "", reason])
            continue
        st, where = check(kw, slug)
        note = "'near me' is answered by the Google Maps listing + this page" if "near me" in kw else ""
        rows.append([kw, "TA" if re.search(r"[஀-௿]", kw) else "EN", src, intent(kw), NAMES[slug], st, where, note])
for slug, kws in COMPETITOR.items():
    for kw in kws:
        rows.append([kw, "EN", "Google suggestion", "Competitor brand", NAMES[slug], "Not targeted", "", "Another organisation's name – don't use"])
for kw, slug in GENERIC:
    lang = "TA" if re.search(r"[஀-௿]", kw) else "EN"
    if slug == "article":
        rows.append([kw, lang, "Google suggestion", "Information / how-to", NAMES[slug], "Article later", "", "Needs its own article page – suggested next step"])
        continue
    reason = None if slug in ("kriya", "surya") else next((v for k, v in NOT_TARGETED.items() if k in kw), None)
    if reason:
        rows.append([kw, lang, "Google suggestion", intent(kw), NAMES[slug], "Waiting" if "free" in kw else "Not targeted", "", reason]); continue
    st, where = check(kw, slug)
    note = "'near me' is answered by the Google Maps listings + town pages" if ("near me" in kw or "அருகில்" in kw) else ""
    rows.append([kw, lang, "Google suggestion", intent(kw), NAMES[slug], st, where, note])

HEAD = ["Keyword", "Lang", "Source", "Intent", "Target page", "Status", "Where used / what's missing", "Note"]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyword-tracker.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(HEAD); w.writerows(rows)

from collections import Counter
print(Counter(r[5] for r in rows), len(rows))
for r in rows:
    if r[5] == "Gap":
        print("GAP:", r[4], "|", r[0], "|", r[6])

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.worksheet.table import Table, TableStyleInfo
    wb = Workbook(); ws = wb.active; ws.title = "Keyword tracker"
    ws.append(HEAD)
    for r in rows: ws.append(r)
    fills = {"Used": "D9EAD3", "Gap": "F4CCCC", "Not targeted": "EEEEEE", "Google listing": "CFE2F3", "Article later": "FFF2CC", "Waiting": "FFF2CC"}
    for row in ws.iter_rows(min_row=2):
        row[5].fill = PatternFill("solid", fgColor=fills.get(row[5].value, "FFFFFF"))
    for col, wd in zip("ABCDEFGH", [46, 6, 22, 20, 30, 14, 34, 52]):
        ws.column_dimensions[col].width = wd
    ws.freeze_panes = "A2"
    t = Table(displayName="Keywords", ref=f"A1:H{len(rows)+1}")
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(t)
    s = wb.create_sheet("Summary")
    s.append(["Page", "Keywords", "Used", "Gap", "Not targeted / other"])
    pages = {}
    for r in rows:
        d = pages.setdefault(r[4], [0, 0, 0, 0]); d[0] += 1
        d[1 if r[5] == "Used" else 2 if r[5] == "Gap" else 3] += 1
    for p, d in pages.items(): s.append([p] + d)
    s.column_dimensions["A"].width = 34
    for c in s[1]: c.font = Font(bold=True)
    wb.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyword-tracker.xlsx"))
except ImportError:
    pass
