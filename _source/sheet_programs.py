# -*- coding: utf-8 -*-
"""Reads program dates from the Google Sheet ("Programs" tab, published as CSV).

fetch():  downloads the CSV from the PROGRAMS_CSV_URL environment variable into _source/programs.csv
load():   turns _source/programs.csv into program entries for gen.py (bad rows are reported and skipped)

Sheet columns (row 1 = headers, exactly as set up by the Apps Script):
  Town | Program | Start date | End date | Batch timings | Venue (Tamil) | Venue (English) | Registration link | Show on website
"""
import csv, datetime, io, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "programs.csv")
HEADERS = ["Town", "Program", "Start date", "End date", "Batch timings", "Venue (Tamil)", "Venue (English)", "Registration link", "Show on website"]


def fetch():
    url = os.environ.get("PROGRAMS_CSV_URL", "").strip()
    if not url:
        print("PROGRAMS_CSV_URL not set – using the programs.csv already in the repository (if any).")
        return False
    with urllib.request.urlopen(url, timeout=30) as r:
        raw = r.read().decode("utf-8-sig")
    first = next(csv.reader(io.StringIO(raw)), [])
    if [h.strip() for h in first[:4]] != HEADERS[:4]:
        sys.exit(f"The published sheet does not look like the Programs tab (headers: {first[:4]}). Nothing changed.")
    with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(raw)
    print(f"Downloaded {raw.count(chr(10))} lines from the Programs sheet.")
    return True


def _date(s):
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%d %b %Y", "%d %B %Y", "%m/%d/%Y"):
        try:
            return datetime.datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    return None


def _norm(s):
    return re.sub(r"[\s\-–.&()]", "", (s or "").lower())


def _find_centre(cell, centres):
    n = _norm(cell)
    if not n:
        return None
    best = None
    for c in centres:
        names = [c["slug"], c["en"], c["ta"]] + c.get("aliases", [])
        for name in names:
            k = _norm(name)
            if k and (k == n or k in n):
                if best is None or len(k) > best[0]:       # longest match wins ("Salem – Gugai" beats "Salem")
                    best = (len(k), c["slug"])
    return best[1] if best else None


def _find_type(cell, types):
    n = _norm(cell)
    for key, t in types.items():
        if not n or n == key or _norm(t["en"]) in n or n in _norm(t["en"]) or _norm(t["short_ta"]) in n or n in _norm(t["ta"]) or "inner" in n or "7" in n:
            return key
    return None


def load(centres, types):
    if not os.path.exists(CSV_PATH):
        return []
    out, problems = [], []
    with open(CSV_PATH, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    for i, r in enumerate(rows[1:], start=2):
        r = (r + [""] * 9)[:9]
        if not any(x.strip() for x in r):
            continue
        town, prog, start, end, batches, v_ta, v_en, reg, show = [x.strip() for x in r]
        if show.lower() in ("no", "n", "false", "இல்லை", "hide"):
            continue
        slug, typ, s, e = _find_centre(town, centres), _find_type(prog, types), _date(start), _date(end)
        if not (slug and typ and s and e):
            problems.append(f"Sheet row {i}: " + ", ".join(m for m, ok in [("town not recognised", slug), ("program not recognised", typ),
                                                                         ("start date unreadable", s), ("end date unreadable", e)] if not ok))
            continue
        if e < s:
            problems.append(f"Sheet row {i}: end date is before start date")
            continue
        out.append(dict(centre=slug, type=typ, start=s, end=e,
                        batches_ta=[b.strip() for b in re.split(r"[;\n|]", batches) if b.strip()],
                        venue_ta=v_ta, venue_en=v_en, register=reg if reg.startswith("http") else ""))
    for p in problems:
        print("WARNING –", p)
    return out


if __name__ == "__main__":
    fetch()
