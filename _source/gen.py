# -*- coding: utf-8 -*-
"""Builds the Isha Yoga West site.   Usage:  python3 _source/gen.py <output-folder>
Content lives in data.py; this file holds the page templates."""
import sys, json, os, shutil, datetime, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import SITE, CENTRES, PROGRAMS, PROGRAM_TYPES, DISTRICT_ORDER, DISTRICT_TA, NEAR_EN

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, ".."))
DOM = SITE["domain"].rstrip("/")
BASE = os.environ.get("BASE", "/")          # e.g. /isha-yoga-west-preview/ for a preview in a sub-folder
PREVIEW = os.environ.get("PREVIEW") == "1"  # preview build: noindex everywhere, no CNAME/sitemap
TODAY = datetime.date.today()
TODAY_S = TODAY.isoformat()
import hashlib
_D = os.path.dirname(os.path.abspath(__file__))
ASSET_V = hashlib.md5(open(os.path.join(_D, "style.css"), "rb").read() + open(os.path.join(_D, "app.js"), "rb").read()).hexdigest()[:8]  # changes when CSS/JS change, so phones never keep an old copy
BY = {c["slug"]: c for c in CENTRES}
MONTHS = ["ஜனவரி", "பிப்ரவரி", "மார்ச்", "ஏப்ரல்", "மே", "ஜூன்", "ஜூலை", "ஆகஸ்ட்", "செப்டம்பர்", "அக்டோபர்", "நவம்பர்", "டிசம்பர்"]
E = html.escape


def url(c): return f"isha-yoga-{c['slug']}/"
def phone(c): return c.get("phone") or SITE["phone"]
def wa(c): return "91" + c["phone"] if c.get("phone") else SITE["whatsapp"]
def fmt_phone(p): return f"{p[:5]} {p[5:]}"


def dates_ta(p):
    s, e = datetime.date.fromisoformat(p["start"]), datetime.date.fromisoformat(p["end"])
    if s.month == e.month:
        return f"{MONTHS[s.month-1]} {s.day} – {e.day}, {e.year}"
    return f"{MONTHS[s.month-1]} {s.day} – {MONTHS[e.month-1]} {e.day}, {e.year}"


import sheet_programs, quotes as quotes_mod, events as events_mod
QUOTES = [q for q in quotes_mod.load() if q['d'] <= TODAY_S]   # newest first
QPATH = 'sadhguru-quotes-tamil/'
ALL_PROGRAMS = list(PROGRAMS) + sheet_programs.load(CENTRES, PROGRAM_TYPES)   # data.py + Google Sheet
def _prio(p):
    """Order on every list: 7-day Isha Yoga first, then free classes, then Sathsang, then the rest; by date within each."""
    t = p["type"]
    return 0 if t == "ie" else 1 if PROGRAM_TYPES[t].get("free") else 2 if t == "sathsang" else 3


LIVE = sorted([p for p in ALL_PROGRAMS if p["end"] >= TODAY_S], key=lambda p: (_prio(p), p["start"]))
def progs_for(slug): return [p for p in LIVE if p["centre"] == slug]
def ptitle(p, short=True):
    t = PROGRAM_TYPES[p["type"]]
    return p.get("name") or (t["short_ta"] if short else t["ta"])
def one_day(p): return p["start"] == p["end"]


# ---- English versions of program details (English pages, search) ----
NAME_EN = {"மாதாந்திர சத்சங்கம் – ஷாம்பவி பயிற்சி செய்பவர்களுக்கு": "Monthly Sathsang – for Shambhavi practitioners"}
BATCH_EN = [("காலை", "Morning"), ("மதியம்", "Late morning"), ("மாலை", "Evening"), ("இரவு", "Night")]
def has_ta(s): return any("\u0b80" <= ch <= "\u0bff" for ch in (s or ""))
def ptitle_en(p):
    n = p.get("name") or ""
    if n and not has_ta(n):
        return n
    return NAME_EN.get(n) or PROGRAM_TYPES[p["type"]]["en"]
def dates_en(p):
    s, e = datetime.date.fromisoformat(p["start"]), datetime.date.fromisoformat(p["end"])
    if s == e:
        return s.strftime("%a, %-d %b %Y")
    if s.month == e.month:
        return f"{s.day}–{e.day} {e.strftime('%b %Y')}"
    return f"{s.strftime('%-d %b')} – {e.strftime('%-d %b %Y')}"
def batches_en(p):
    out = []
    for b in p.get("batches_ta", []):
        for ta, en in BATCH_EN:
            b = b.replace(ta, en)
        out.append(b)
    return out


def fetch_images():
    """Program photos uploaded by volunteers (Google Drive links) are copied into the site, resized, at build time."""
    import hashlib, urllib.request, io
    os.makedirs(os.path.join(OUT, "images", "programs"), exist_ok=True)
    for p in LIVE:
        src = p.get("image") or ""
        if not src:
            continue
        m = __import__("re").search(r"(?:id=|/d/)([A-Za-z0-9_-]{20,})", src)
        dl = f"https://drive.google.com/uc?export=download&id={m.group(1)}" if m and "google" in src else src
        name = "images/programs/" + hashlib.md5(src.encode()).hexdigest()[:12] + ".jpg"
        dest = os.path.join(OUT, name)
        try:
            if not os.path.exists(dest):
                raw = urllib.request.urlopen(urllib.request.Request(dl, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
                try:
                    from PIL import Image
                    im = Image.open(io.BytesIO(raw)).convert("RGB")
                    im.thumbnail((1000, 1000))
                    im.save(dest, "JPEG", quality=80, optimize=True)
                except ImportError:
                    open(dest, "wb").write(raw)
            p["img"] = "/" + name
        except Exception as ex:                               # a broken photo link never stops the build
            print("WARNING – program photo not loaded:", src, ex)

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'

NAV = [("", "முகப்பு"), ("isha-yoga-centres/", "மையங்கள்"), ("isha-yoga-7-day-program/", "7 நாள் வகுப்பு"), ("sadhguru-quotes-tamil/", "சத்குரு<span class=\"nl\"> வாசகம்</span>")]   # .nl = hidden on phones
if events_mod.OPEN:                                     # menu link only while a special event takes registrations
    NAV.append((events_mod.PATH, '<span lang="en">Special Events</span>'))


def ev_banners(slug=None):
    """Highlighted special-event strip: on the home page (slug=None) every open event, on a town page the events for that town."""
    evs = [e for e in events_mod.OPEN if slug is None or events_mod.centre_slug(e.get("town"), CENTRES) == slug]
    return "".join(events_mod.banner(e) for e in evs)


def centre_options(sel=None):
    out = ['<option value="">ஊரைத் தேர்ந்தெடுக்கவும்</option>']
    for d in DISTRICT_ORDER:
        out.append(f'<optgroup label="{DISTRICT_TA[d]}">')
        for c in CENTRES:
            if c["district"] == d:
                out.append(f'<option value="{c["slug"]}"{" selected" if c["slug"] == sel else ""}>{c["ta"]}</option>')
        out.append('</optgroup>')
    out.append('<option value="other">வேறு ஊர்</option>')
    return "".join(out)


def inquiry(sel=None, title="சந்தேகமா? கேளுங்கள்", box_id="inq"):
    c = BY.get(sel)
    return f"""<aside class="inq" id="{box_id}">
<form class="iq" novalidate>
<h3>{title}</h3>
<p class="sub">பெயரும் எண்ணும் கொடுங்கள். {E(c["ta"]) + " பகுதி" if c else "உங்கள் பகுதி"} தன்னார்வலர் உங்களை அழைப்பார்.</p>
<label>பெயர்<input name="name" type="text" autocomplete="name" required></label>
<label>கைபேசி எண்<input name="phone" type="tel" inputmode="numeric" autocomplete="tel" required></label>
<label>ஊர்<select name="centre" required>{centre_options(sel)}</select></label>
<label>விருப்பம்<select name="interest"><option>7 நாள் ஈஷா யோகா வகுப்பு</option><option>இலவச யோகா வகுப்பு</option><option>மற்ற வகுப்புகள் / பொதுவான கேள்வி</option></select></label>
<label>எங்களை எப்படி அறிந்தீர்கள்? <span class="opt">(How did you find us?)</span><select name="source"><option value="">தேர்வு செய்க</option><option value="Google">Google</option><option value="Facebook">Facebook</option><option value="Instagram">Instagram</option><option value="Others">மற்றவை (Others)</option></select></label>
<button type="submit">அனுப்புக</button>
<small class="note">உங்கள் விவரம் வகுப்புத் தகவலுக்கு மட்டுமே பயன்படுத்தப்படும். <a href="/privacy/">தனியுரிமை</a></small>
</form>
<div class="ok" role="status"><h3>நன்றி! 🙏</h3><p>உங்கள் விவரம் கிடைத்தது. தன்னார்வலர் விரைவில் அழைப்பார். இப்போதே பேச விரும்பினால்:</p>
<a class="wa" href="https://wa.me/{wa(c) if c else SITE["whatsapp"]}">WhatsApp-ல் தொடர</a></div>
</aside>"""


EN_PATHS = {"", "isha-yoga-centres/", "isha-yoga-7-day-program/", "free-yoga-classes/"} | {url(c) for c in CENTRES}   # pages that also exist in English under /en/


def alt_path(path, lang):
    """The same page in the other language, or None."""
    if lang == "ta":
        return "en/" + path if path in EN_PATHS else None
    if path.startswith("en/") and path[3:] in EN_PATHS:
        return path[3:]
    return None


def head(title, desc, path, schemas=(), noindex=False, og_img="images/isha-yoga-west-og.jpg", preload=None, lang="ta"):
    canon = f"{DOM}/{path}"
    alt = alt_path(path, lang)
    other = "en" if lang == "ta" else "ta"
    if noindex:
        hl = ""
    elif alt is not None:
        ta_u, en_u = (canon, f"{DOM}/{alt}") if lang == "ta" else (f"{DOM}/{alt}", canon)
        hl = f'<link rel="alternate" hreflang="ta" href="{ta_u}"><link rel="alternate" hreflang="en" href="{en_u}"><link rel="alternate" hreflang="x-default" href="{ta_u}">'
    else:
        hl = f'<link rel="alternate" hreflang="{lang}" href="{canon}"><link rel="alternate" hreflang="x-default" href="{canon}">'
    # a visitor who chose the other language with the switch is taken to the same page in that language
    pref = (f'<script>try{{if(localStorage.getItem("iyw_lang")==="{other}")location.replace("/{alt}"+location.search+location.hash)}}catch(e){{}}</script>'
            if alt is not None else "")
    if not noindex:
        schemas = list(schemas) + [{"@context": "https://schema.org", "@type": "WebPage", "@id": canon + "#webpage", "url": canon, "name": title,
                                    "description": desc, "inLanguage": lang, "dateModified": TODAY_S,
                                    "isPartOf": {"@type": "WebSite", "@id": DOM + "/#website", "name": "Isha Yoga West", "url": DOM + "/"},
                                    "publisher": {"@id": DOM + "/#org"}}]
        if path == "":
            schemas.append(SITE_ORG)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    gt = ""
    if SITE.get("gtag"):
        gt = f'<script async src="https://www.googletagmanager.com/gtag/js?id={SITE["gtag"]}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{SITE["gtag"]}");</script>'
    pre = f'<link rel="preload" as="image" href="/{preload}" fetchpriority="high">' if preload else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex,follow">' if noindex else f'<link rel="canonical" href="{canon}">'}
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOM}/{og_img}"><meta property="og:image:alt" content="{"Isha Yoga West" if lang == "en" else "ஆதியோகி – Isha Yoga West"}"><meta property="og:locale" content="{"en_IN" if lang == "en" else "ta_IN"}"><meta property="og:site_name" content="Isha Yoga West">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{DOM}/{og_img}">
{hl}{pref}
<meta name="theme-color" content="#26402F">
<meta name="iyw-alt" content="{"/" + alt if alt is not None else ("/en/" if lang == "ta" else "/")}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ccircle cx='50' cy='50' r='46' fill='%2326402F'/%3E%3Ctext x='50' y='67' font-size='52' text-anchor='middle' fill='%23F6EFE2' font-family='serif'%3E%E0%AE%88%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Tamil:wght@500;600&family=Hind+Madurai:wght@400;500;600&display=swap" rel="stylesheet">
{pre}
<link rel="stylesheet" href="/style.css?v={ASSET_V}">
{gt}
{ld}
</head>"""


def header(active, c=None):
    p = phone(c) if c else SITE["phone"]
    nav = "".join(f'<a href="/{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f"""<body>
<header class="top"><div class="wrap">
<a class="brand" href="/"><b>ISHA YOGA</b><small>— WEST —</small></a>
<nav class="nav" aria-label="முதன்மை">{nav}</nav>
<form class="hsearch" role="search" action="/search/"><label class="sr" for="hq">வகுப்பு அல்லது ஊர் தேட</label><input id="hq" name="q" type="search" placeholder="வகுப்பு அல்லது ஊர் (எ.கா. சேலம்)"><button type="submit">தேடு</button></form>
<a class="langsw" href="__ALT__" data-lang="en" lang="en" hreflang="en">English</a>
<a class="callbtn" href="tel:+91{p}">{ICON_PHONE}அழைக்க</a>
</div></header>
<main>"""


def footer(c=None):
    p, w = (phone(c), wa(c)) if c else (SITE["phone"], SITE["whatsapp"])
    links = "".join(f'<li><a href="/{url(x)}">{x["ta"]}</a></li>' for x in CENTRES)
    return f"""</main>
<footer><div class="wrap cols">
<div><p class="fh">Isha Yoga West · ஈஷா யோகா மேற்கு மண்டலம்</p>
<p>ஈரோடு, திருப்பூர், கரூர், நாமக்கல், சேலம் மாவட்டங்களில் ஈஷா தன்னார்வலர்களால் நடத்தப்படும் ஈஷா யோகா வகுப்புகள். சத்குரு வடிவமைத்த ஈஷா அறக்கட்டளை வகுப்புகள்.</p>
<p>அழைக்க: <a href="tel:+91{p}">{fmt_phone(p)}</a> · <a href="https://wa.me/{w}">WhatsApp</a></p>
<p><a href="/{FREE_PATH}">இலவச யோகா வகுப்புகள் (சூர்ய சக்தி)</a> · <a href="/surya-kriya/">சூர்ய க்ரியா</a> · <a href="/isha-kriya-meditation-tamil/">ஈஷா க்ரியா தியானம்</a> · <a href="/sadhguru-quotes-tamil/">இன்றைய சத்குரு வாசகம்</a> · <a href="/privacy/">தனியுரிமை</a> · <a href="/special-events/" lang="en">Special Events</a></p>
<p>ஈஷா அறக்கட்டளை: <a href="https://isha.sadhguru.org/in/ta">isha.sadhguru.org</a></p></div>
<div style="grid-column:span 2"><p class="fh">மையங்கள்</p><ul>{links}</ul></div>
</div></footer>
{popup(c)}
<nav class="mbar" aria-label="தொடர்பு"><a class="c" href="tel:+91{p}">அழைக்க</a><a class="w" href="https://wa.me/{w}">WhatsApp</a><a class="i" href="#inq">விவரம் கேட்க</a></nav>
<script src="/app.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


POP_FAQ = [
    ("யோகா அனுபவம் தேவையா?", "தேவையில்லை. முதல்முறை வருபவர்களுக்கான வகுப்பு இது; ஆண்கள், பெண்கள், மாணவர்கள், முதியவர்கள் அனைவரும் கலந்துகொள்ளலாம்."),
    ("தினமும் எவ்வளவு நேரம்?", "காலை அல்லது மாலை சுமார் இரண்டரை மணி நேரம். உங்கள் வேலை நேரத்திற்கு ஏற்ற பேட்சைத் தேர்ந்தெடுக்கலாம்."),
    ("கட்டணம், இடம், தேதி?", "ஒவ்வொரு ஊர் வகுப்புக்கும் தனியாக அறிவிக்கப்படும். உங்கள் எண்ணைக் கொடுத்தால் உங்கள் பகுதி தன்னார்வலர் அழைத்து முழு விவரம் சொல்வார்."),
]


def popup(c=None):
    """Contact popup shown once, 30 seconds after a visitor arrives (see app.js)."""
    p, w = (phone(c), wa(c)) if c else (SITE["phone"], SITE["whatsapp"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in POP_FAQ)
    return f"""<dialog class="pop" id="pop" aria-labelledby="pop-h">
<button class="pop-x" type="button" aria-label="மூடு" data-close>×</button>
<div class="pop-grid"><div class="pop-info">
<p class="pop-k">ஈஷா யோகா வகுப்பு</p>
<h2 id="pop-h">விவரம் அறிய விரும்புகிறீர்களா?</h2>
<p>உங்கள் பெயரும் எண்ணும் கொடுங்கள் – {E(c["ta"]) + " பகுதி" if c else "உங்கள் ஊர்"} தன்னார்வலர் அழைத்து அடுத்த வகுப்பு தேதி, நேரம், கட்டணம் சொல்வார்.</p>
<div class="pop-faq">{faq}</div>
<p class="pop-direct">இப்போதே பேச: <a href="tel:+91{p}">{fmt_phone(p)}</a> · <a href="https://wa.me/{w}">WhatsApp</a></p>
</div>
{inquiry(c["slug"] if c else None, "பெயர் பதிவு – இலவசம்", box_id="pop-inq")}
</div></dialog>"""


def write(path, content):
    if path.endswith(".html") and "__ALT__" in content:
        m = __import__("re").search(r'<meta name="iyw-alt" content="([^"]*)">', content)
        content = content.replace("__ALT__", m.group(1) if m else "/")
    if path.endswith(".html") and BASE != "/":
        content = content.replace('="/', '="' + BASE)
    if path.endswith(".html") and PREVIEW:
        content = content.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def faq_schema(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}


def faq_html(qas):
    return '<div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in qas) + "</div>"


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOM}/{u}"} for i, (n, u) in enumerate(items)]}


ORG = {"@type": "Organization", "name": "Isha Foundation", "url": "https://isha.sadhguru.org"}
SITE_ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": DOM + "/#org", "name": "Isha Yoga West",
            "alternateName": "ஈஷா யோகா மேற்கு மண்டலம்", "url": DOM + "/", "logo": DOM + "/images/isha-yoga-west-og.jpg",
            "description": "Isha volunteers in Erode, Salem, Namakkal, Karur and Tiruppur districts of Tamil Nadu who conduct Isha Yoga programs designed by Sadhguru.",
            "areaServed": ["Erode", "Salem", "Namakkal", "Karur", "Tiruppur"], "parentOrganization": ORG,
            "telephone": "+91" + SITE["phone"]}


def event_schema(p):
    c, t = BY[p["centre"]], PROGRAM_TYPES[p["type"]]
    loc_addr = {"@type": "PostalAddress", "addressLocality": c["en"].split(" – ")[-1], "addressRegion": "Tamil Nadu", "addressCountry": "IN"}
    if p.get("venue_en"):
        loc_addr["streetAddress"] = p["venue_en"]
    return {"@context": "https://schema.org", "@type": "Event",
            "name": f"{p.get('name') or t['en']} – {c['en']}", "description": t["desc_ta"],
            "startDate": p["start"] + "T06:00:00+05:30", "endDate": p["end"] + "T20:30:00+05:30",
            "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "inLanguage": "ta",
            "image": [DOM + p["img"] if p.get("img") else f"{DOM}/images/isha-yoga-west-og.jpg"],
            "location": {"@type": "Place", "name": (p.get("venue_en") or p.get("venue_ta") or c["en"]).split(",")[0], "address": loc_addr},
            "organizer": {"@type": "Organization", "name": f"Isha Yoga {c['en']}", "url": f"{DOM}/{url(c)}"},
            "performer": {"@type": "Organization", "name": "Isha Foundation", "url": "https://isha.sadhguru.org"},
            "offers": {"@type": "Offer", "url": p.get("register") or f"{DOM}/{url(c)}", **({"price": _price(p), "priceCurrency": "INR"} if _price(p) else {}),
                       "availability": "https://schema.org/InStock", "validFrom": TODAY_S + "T00:00:00+05:30"}}


def _price(p):
    if PROGRAM_TYPES[p["type"]].get("free"):
        return "0"
    d = "".join(ch for ch in str(p.get("fee") or "") if ch.isdigit())
    return d or None  # unknown fee: leave price out rather than show a wrong one


def program_rows(items, list_id, empty_html, show_centre=True):
    rows = []
    for p in items:
        c = BY[p["centre"]]
        reg = p.get("register") or f"/{url(c)}#inq"
        name = f'{E(ptitle(p))} · {c["ta"]}' if show_centre else E(ptitle(p, short=False))
        when = (dates_ta(p) if not one_day(p) else dates_ta(p).split(" – ")[0] + ", " + p["start"][:4])
        fee = p.get("fee") or ("இலவசம்" if PROGRAM_TYPES[p["type"]].get("free") else "")
        bits = [when] + ([" / ".join(p["batches_ta"])] if p.get("batches_ta") else []) + ([f"கட்டணம் ₹{E(fee)}" if fee.replace(",", "").isdigit() else E(fee)] if fee else [])
        venue = p.get("venue_ta") or p.get("venue_en")
        bits_v = ""
        if venue:
            v = E(venue)
            if p.get("map"):
                v = f'<a href="{E(p["map"])}">{v}</a>'
            bits_v = f"<br>இடம்: {v}"
        img = f'<img class="pimg" src="{p["img"]}" alt="{E(ptitle(p))} – {c["ta"]}" loading="lazy" width="96" height="96">' if p.get("img") else ""
        btn = "பதிவு செய்ய" if p.get("register") else "விவரம் கேட்க"
        rows.append(f'<div class="row{" hasimg" if img else ""}" data-end="{p["end"]}">{img}<span><b>{name}</b><small>{" · ".join(bits)}{bits_v}</small></span><a class="pill o" href="{reg}">{btn}</a></div>')
    return f'<div class="rows" data-list="{list_id}">{"".join(rows)}</div><div class="empty" id="{list_id}"{" hidden" if rows else ""}>{empty_html}</div>'


def town_grid(cs):
    out = []
    for d in DISTRICT_ORDER:
        items = [c for c in cs if c["district"] == d]
        if not items:
            continue
        lis = "".join(f'<li><a href="/{url(c)}"><span>{c["ta"]}</span><em class="{"p" if c["kind"] == "permanent" else ""}">{"நிரந்தர மையம்" if c["kind"] == "permanent" else "வகுப்புகள்"}</em></a></li>' for c in items)
        out.append(f'<h3>{DISTRICT_TA[d]}</h3><ul class="towns">{lis}</ul>')
    return "".join(out)


IE_CARDS = """<div class="cards">
<div class="card"><div class="n">7</div><h3>நாட்கள்</h3><p>தினமும் காலை அல்லது மாலை வகுப்பு. உங்கள் வேலை நேரத்திற்கு ஏற்ற பேட்ச்சைத் தேர்ந்தெடுக்கலாம்.</p></div>
<div class="card"><div class="n">21′</div><h3>ஷாம்பவி மஹாமுத்ரா</h3><p>வகுப்பின் நிறைவில் ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சை. தினமும் 21 நிமிடம் வீட்டிலேயே செய்யக்கூடிய பயிற்சி.</p></div>
<div class="card"><div class="n">த</div><h3>தமிழில்</h3><p>ஈஷா ஆசிரியர்களால் தமிழில் நடத்தப்படும் வகுப்பு. யோகா அனுபவம் தேவையில்லை – முதல்முறை வருபவர்களுக்கானது.</p></div>
</div>"""


def centre_faq(c):
    n = c["ta"]
    ps = progs_for(c["slug"])
    when = (f"அடுத்த 7 நாள் ஈஷா யோகா வகுப்பு {dates_ta(ps[0])} நடைபெறுகிறது. விவரங்களுக்கு அழையுங்கள்: {fmt_phone(phone(c))}."
            if ps else f"{n} பகுதியில் 7 நாள் ஈஷா யோகா வகுப்பு அவ்வப்போது நடைபெறுகிறது. இந்தப் பக்கத்தில் உங்கள் பெயரையும் எண்ணையும் பதிவு செய்தால், அடுத்த வகுப்பு தேதி அறிவிக்கப்பட்டதும் தன்னார்வலர் அழைப்பார்.")
    if c["kind"] == "permanent" and c.get("address_ta"):
        where = f"{n} ஈஷா யோகா மையம்: {c['address_ta']}. சில வகுப்புகள் அருகிலுள்ள மண்டபங்களிலும் நடைபெறலாம்; ஒவ்வொரு வகுப்பின் இடமும் இந்தப் பக்கத்தில் அறிவிக்கப்படும்."
    elif c["kind"] == "permanent":
        where = f"{n} ஈஷா யோகா மையத்தின் முகவரி விரைவில் இங்கே சேர்க்கப்படும். இப்போதைக்கு வழி அறிய அழையுங்கள்: {fmt_phone(phone(c))}."
    else:
        where = f"{n} பகுதியில் வகுப்புகள் ஒரு திருமண மண்டபம் அல்லது அரங்கில் நடைபெறும். ஒவ்வொரு வகுப்புக்கும் இடம் இந்தப் பக்கத்தில் அறிவிக்கப்படும்."
    return [
        (f"{n} பகுதியில் ஈஷா யோகா வகுப்பு எப்போது?", when),
        (f"{n} ஈஷா யோகா வகுப்பு எங்கே நடைபெறும்?", where),
        ("7 நாள் வகுப்பில் என்ன கற்றுக்கொள்வேன்?", "சத்குரு வடிவமைத்த ஈஷா யோகா (இன்னர் இன்ஜினியரிங்) வகுப்பில், வாழ்க்கையை அமைதியாகவும் தெளிவாகவும் நடத்துவதற்கான கருவிகள் கற்றுத்தரப்படும். நிறைவில் ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சை வழங்கப்படும் – தினமும் 21 நிமிடம் வீட்டில் செய்யக்கூடிய பயிற்சி."),
        ("யோகா அனுபவம் தேவையா? யார் கலந்துகொள்ளலாம்?", "யோகா அனுபவம் தேவையில்லை. மாணவர்கள், வேலைக்குச் செல்பவர்கள், இல்லத்தரசிகள், முதியவர்கள் என ஆண்கள், பெண்கள் அனைவரும் கலந்துகொள்ளலாம்."),
        ("வகுப்பு நேரம் என்ன?", "பொதுவாக காலை அல்லது மாலை பேட்ச் உண்டு; தினமும் சுமார் இரண்டரை மணி நேரம். ஒவ்வொரு வகுப்பின் சரியான நேரமும் இந்தப் பக்கத்தில் அறிவிக்கப்படும்."),
        ("கட்டணம் எவ்வளவு? எப்படிப் பதிவு செய்வது?", f"கட்டண விவரம் ஒவ்வொரு வகுப்புக்கும் அறிவிக்கப்படும். இந்தப் பக்கத்தில் உள்ள படிவத்தில் விவரம் அனுப்பலாம், அல்லது {fmt_phone(phone(c))} எண்ணில் அழைக்கலாம் / WhatsApp செய்யலாம்."),
        (f"{n.split(' – ')[-1]} பகுதியில் இலவச யோகா வகுப்பு உண்டா?", f"ஆம். ஈஷா தன்னார்வலர்கள் {n} பகுதியில் இலவச சூர்ய சக்தி யோகா வகுப்புகள் நடத்துகிறார்கள். அடுத்த வகுப்பு தேதி அறிய இந்தப் பக்கத்தில் பெயர் பதிவு செய்யுங்கள் அல்லது {fmt_phone(phone(c))} எண்ணில் அழையுங்கள்."),
        (f"{n.split(' – ')[-1]} பகுதியில் தியான வகுப்பு (meditation class) உண்டா?", "ஆம். 7 நாள் ஈஷா யோகா வகுப்பில் ஷாம்பவி மஹாமுத்ரா க்ரியா என்ற தியானப் பயிற்சி கற்றுத்தரப்படுகிறது. இலவசமாகத் தொடங்க சத்குருவின் ஈஷா க்ரியா தியானம் உள்ளது; தன்னார்வலர்கள் வழிகாட்டுவார்கள்."),
    ]


FREE_PATH = "free-yoga-classes/"

# Extra town-specific content, carried over from the earlier Isha Yoga Pallipalayam site so its search terms stay covered.
EXTRA = {
    "pallipalayam": """<h2 style="margin-top:44px">பள்ளிபாளையத்துக்கு தூரம் – அருகிலுள்ள ஊர்கள்</h2>
<table class="dist"><tr><th>ஊர்</th><th>தூரம் (தோராயமாக)</th></tr>
<tr><td>ஈரோடு பேருந்து நிலையம்</td><td>சுமார் 5 கி.மீ (காவிரி ஆற்றின் மறுகரை)</td></tr>
<tr><td>குமாரபாளையம் (கொமாரபாளையம்)</td><td>சுமார் 10 கி.மீ</td></tr>
<tr><td>வெப்படை</td><td>பள்ளிபாளையம் – சங்ககிரி சாலையில்</td></tr>
<tr><td>பவானி</td><td>சுமார் 12 கி.மீ</td></tr>
<tr><td>திருச்செங்கோடு</td><td>சுமார் 15 கி.மீ</td></tr>
<tr><td>சங்ககிரி</td><td>சுமார் 19 கி.மீ</td></tr></table>
<p>பள்ளிபாளையம், அக்ரஹாரம், ஆலம்பாளையம், புதுப்பாளையம், பாப்பம்பாளையம், மூலப்பாளையம் பகுதி மக்களும் வரலாம். பயணத்துக்கு முன் வகுப்பு நடக்கும் இடத்தை உறுதிசெய்யுங்கள்.</p>
<h2 style="margin-top:44px">சூர்ய சக்தி, சத்சங்கம், தேவி பூஜை</h2>
<p>7 நாள் வகுப்புடன், பள்ளிபாளையத்தில் இலவச சூர்ய சக்தி யோகா வகுப்புகள், சத்சங்கம், தேவி பூஜை, மஹாசிவராத்திரி, குரு பௌர்ணமி, சர்வதேச யோகா தினம் போன்ற சிறப்பு நாட்களும் நடைபெறுகின்றன. அறிவிப்புகள் இந்தப் பக்கத்திலும் மையத்தின் Google Maps பதிவிலும் வெளியிடப்படும்.</p>
<div class="en" lang="en" style="margin-top:28px"><h2>Isha Yoga Pallipalayam – location and distance</h2>
<p>Location: Isha Yoga Pallipalayam, Thilai Nagar 1st Street, behind RV Hospital, Agraharam, Pallipalayam, Namakkal district – about 5 km from Erode bus stand, across the Cauvery. Distance to Pallipalayam: Kumarapalayam (Komarapalayam) about 10 km, Bhavani about 12 km, Tiruchengode about 15 km, Sankagiri about 19 km; Veppadai is on the Pallipalayam – Sankari road.</p>
<p>Besides the 7-day Isha Yoga program, the centre holds free Surya Shakti yoga classes, satsang, Devi Pooja and special days such as Mahashivratri, Guru Purnima and International Yoga Day. Contact Isha Yoga Pallipalayam by call or WhatsApp for dates and timings.</p></div>""",
    "erode": """<div class="en" lang="en" style="margin-top:28px"><h2>Meditation classes in Erode for stress, sleep and focus</h2>
<p>People from Erode join Isha yoga and meditation classes for many reasons: to sleep better, to feel calmer at work, to improve focus during studies, or simply to have a daily practice. These programs are not a medical treatment; if you have a health condition, please speak to your doctor and mention it when you register.</p></div>""",
}


def free_block(c):
    """Free yoga (Surya Shakti) + meditation section on every town page."""
    n, en = c["ta"], c["en"]
    short = n.split(" – ")[-1]
    return f"""<h2 id="free" style="margin-top:44px">{short} – இலவச யோகா வகுப்பு & தியான வகுப்புகள்</h2>
<p>{n} பகுதியில் ஈஷா தன்னார்வலர்கள் <b>இலவச யோகா வகுப்புகள்</b> நடத்துகிறார்கள் – <b>சூர்ய சக்தி</b>, உடலை சூரியனுடன் ஒத்திசைவாக்கி வலிமையாக்கும் ஈஷா ஹட யோகப் பயிற்சி. 7 வயதுக்கு மேற்பட்ட ஆண்கள், பெண்கள், முதல்முறை வருபவர்கள் அனைவரும் கலந்துகொள்ளலாம்; கட்டணம் இல்லை.</p>
<ul>
<li><b>இலவச யோகா பயிற்சி – {short}:</b> அடுத்த இலவச சூர்ய சக்தி வகுப்பு தேதி, நேரம், இடம் இந்தப் பக்கத்தில் அறிவிக்கப்படும்; பெயர் பதிவு செய்தால் தன்னார்வலர் அழைப்பார்.</li>
<li><b>பெண்களுக்கான இலவச யோகா வகுப்பு:</b> பெண்கள் தயக்கமின்றி கலந்துகொள்ளலாம்; காலை அல்லது மாலை நேரம்.</li>
<li><b>தியான வகுப்பு / தியான பயிற்சி – {short}:</b> இலவசமாகத் தொடங்க சத்குருவின் “ஈஷா க்ரியா” என்ற எளிய வழிகாட்டப்பட்ட தியானம்; ஆழமான தியானப் பயிற்சிக்கு 7 நாள் ஈஷா யோகா வகுப்பில் ஷாம்பவி மஹாமுத்ரா க்ரியா.</li>
</ul>
<p><a href="/{FREE_PATH}">எல்லா ஊர்களிலும் இலவச யோகா வகுப்புகள் →</a></p>"""


def en_html(c, nearest):
    en, perm, p_ = c["en"], c["kind"] == "permanent", phone(c)
    alts = [a for a in c.get("aliases", []) if a.isascii() and a.lower() != en.lower()]
    name = en + (f" ({', '.join(a.title() for a in alts)})" if alts else "")
    near = NEAR_EN.get(c["slug"], [])
    near_s = ", ".join(near)
    if perm:
        h = f"Isha Yoga Center {en} – yoga and meditation classes"
        p1 = (f"Looking for yoga classes in {name}? Isha Yoga Center {en} is the permanent Isha yoga centre (Isha Foundation) for {en} and nearby areas"
              f"{' such as the villages listed below' if near else ''}. It conducts the 7-day Isha Yoga program, Inner Engineering, in Tamil, with initiation into Shambhavi Mahamudra Kriya, "
              "a guided yoga and meditation practice you continue at home.")
        p3 = (f"Google Maps listing: {c['listing']}. " if c.get("listing") else "") + (f"Address: {c['address_en']}. " if c.get("address_en") else "") + f"Contact number: {fmt_phone(p_)} (call or WhatsApp)."
    else:
        h = f"Yoga classes in {en} – Isha Yoga"
        p1 = (f"Looking for yoga classes in {name}? There is no permanent Isha yoga centre here; the 7-day Isha Yoga program of Isha Foundation (Inner Engineering, in Tamil) "
              f"is held from time to time in a local hall, for people from the town and nearby villages. It includes initiation into Shambhavi Mahamudra Kriya, "
              "a guided yoga and meditation practice you continue at home.")
        p3 = (f"Nearest permanent centre: Isha Yoga Center {nearest['en']}. " if nearest else "") + f"Contact number: {fmt_phone(p_)} (call or WhatsApp)."
    p2 = ("Who can join: men and women – ladies, homemakers, students, working professionals and seniors. No yoga experience is needed; beginners are welcome. "
          "It is a 7-day course; early morning and evening batches are usually offered. Class time, venue and fees are announced on this page for each program.")
    pf = (f"Free yoga classes in {name}: Isha volunteers conduct free Surya Shakti yoga classes, open to everyone above 7 years – ladies, beginners and students, at no cost. "
          f"Meditation classes in {en}: start free with Isha Kriya, a simple guided meditation by Sadhguru, and learn Shambhavi Mahamudra Kriya in the 7-day program. "
          f"Register your name on this page to hear about the next free class.")
    pn = (f"<h3>Yoga classes near {near_s}</h3><p>People from these places join the Isha Yoga programs, free yoga classes and meditation classes held here – "
          f"it is their nearest Isha Yoga {'centre' if perm else 'program venue'}. Call {fmt_phone(p_)} for the venue and directions.</p>") if near else ""
    return f'<div class="en" lang="en" style="margin-top:44px"><h2>{h}</h2><p>{p1}</p>{pn}<p>{pf}</p><p>{p2}</p><p>{p3} Use the form on this page to be told about the next program.</p></div>'


def build_centre(c):
    n, en = c["ta"], c["en"]
    perm = c["kind"] == "permanent"
    near = c.get("near_ta", [])
    nearest = BY.get(c.get("nearest"))
    ps = progs_for(c["slug"])
    path = url(c)
    p_, w_ = phone(c), wa(c)
    near_txt = ", ".join(near)
    en_t = en.replace(" – ", " ").replace(" & ", " & ")
    short_ta = n.split(" – ")[-1]

    if perm:
        title = f"Isha Yoga Center {en_t} – Free Yoga & Meditation Classes | ஈஷா யோகா {short_ta}"
        desc = f"Isha Yoga Center {en_t}: free yoga classes (Surya Shakti) & meditation classes. இலவச யோகா வகுப்பு, 7 நாள் ஈஷா யோகா வகுப்பு தமிழில். அழைக்க {fmt_phone(p_)}."
        h1 = f"ஈஷா யோகா மையம் – {n}"
        lead = f"{n} மற்றும் {near_txt} பகுதி மக்களுக்கான நிரந்தர ஈஷா யோகா மையம். சத்குரு வடிவமைத்த 7 நாள் ஈஷா யோகா வகுப்பு இங்கே அவ்வப்போது தமிழில் நடைபெறுகிறது."
        badge = '<span class="badge">நிரந்தர ஈஷா யோகா மையம்</span>'
    else:
        title = f"Free Yoga & Meditation Classes in {en_t} – Isha Yoga | {short_ta}"
        desc = f"Yoga classes in {en_t}: இலவச யோகா வகுப்பு (சூர்ய சக்தி), தியான வகுப்பு, 7 நாள் ஈஷா யோகா வகுப்பு தமிழில். அடுத்த வகுப்பு தேதி அறிய பதிவு செய்யுங்கள்."
        h1 = f"ஈஷா யோகா வகுப்புகள் – {n}"
        lead = f"{n}, {near_txt} பகுதி மக்களுக்காக 7 நாள் ஈஷா யோகா வகுப்பு அவ்வப்போது உள்ளூர் மண்டபத்தில் நடைபெறுகிறது. அடுத்த வகுப்பு தேதி அறிவிக்கப்பட்டதும் உங்களுக்குத் தெரிவிக்கிறோம்."
        badge = '<span class="badge hall">அவ்வப்போது 7 நாள் வகுப்பு</span>'

    # place block
    if perm and c.get("lat"):
        place = f"""<h2>மையத்தின் முகவரி</h2>
<dl class="facts"><dt>முகவரி</dt><dd>{E(c['address_ta'])}</dd><dt>தொலைபேசி</dt><dd><a href="tel:+91{p_}">{fmt_phone(p_)}</a></dd><dt>நேரம்</dt><dd>வருவதற்கு முன் அழைத்து நேரத்தை உறுதிசெய்யுங்கள்</dd></dl>
<div class="btns"><a class="pill" href="{c['maps']}">Google Maps-ல் வழி</a>{f'<a class="pill ghost" href="{c["own_site"]}">{n} மையத்தின் இணையதளம்</a>' if c.get('own_site') else ''}</div>
<iframe class="map" style="margin-top:18px" loading="lazy" title="{n} ஈஷா யோகா மையம் – வரைபடம்" src="https://www.google.com/maps?q={c['lat']},{c['lng']}&amp;z=15&amp;output=embed"></iframe>"""
    elif perm:
        place = f"""<h2>மையத்தின் முகவரி</h2><div class="empty">{n} ஈஷா யோகா மையத்தின் முகவரி விரைவில் சேர்க்கப்படும். வழி அறிய அழையுங்கள்: <a href="tel:+91{p_}">{fmt_phone(p_)}</a></div>"""
    else:
        place = f"""<h2>வகுப்பு எங்கே நடைபெறும்?</h2>
<p>{n} பகுதியில் நிரந்தர மையம் இல்லை; வகுப்புகள் உள்ளூர் திருமண மண்டபம் அல்லது அரங்கில் நடைபெறும். ஒவ்வொரு வகுப்பின் இடமும் நேரமும் இந்தப் பக்கத்தில் அறிவிக்கப்படும்.</p>
{f'<p>அருகிலுள்ள நிரந்தர மையம்: <a href="/{url(nearest)}">{nearest["ta"]} ஈஷா யோகா மையம்</a>.</p>' if nearest else ''}"""

    related = [x for x in CENTRES if x["district"] == c["district"] and x["slug"] != c["slug"]]
    rel_html = "".join(f'<li><a href="/{url(x)}"><span>{x["ta"]}</span><em class="{"p" if x["kind"] == "permanent" else ""}">{"நிரந்தர மையம்" if x["kind"] == "permanent" else "வகுப்புகள்"}</em></a></li>' for x in related)

    faqs = centre_faq(c)
    crumbs = [("Isha Yoga West", ""), ("மையங்கள்", "isha-yoga-centres/"), (n, path)]
    schemas = [crumbs_schema(crumbs), faq_schema(faqs)] + [event_schema(p) for p in ps]
    if perm:
        lb = {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": f"{DOM}/{path}#centre",
              "name": f"Isha Yoga Center, {en}", "alternateName": f"ஈஷா யோகா மையம், {n}",
              "description": f"Isha Yoga programs designed by Sadhguru, including the 7-day Isha Yoga program (Inner Engineering) in Tamil, for {en} and nearby areas.",
              "url": f"{DOM}/{path}", "telephone": "+91" + p_, "image": f"{DOM}/images/isha-yoga-west-og.jpg",
              "address": {"@type": "PostalAddress", "addressLocality": en, "addressRegion": "Tamil Nadu", "addressCountry": "IN"},
              "areaServed": [{"@type": "Place", "name": x} for x in [en] + NEAR_EN.get(c["slug"], [])], "parentOrganization": ORG}
        if c.get("address_en"):
            lb["address"]["streetAddress"] = c["address_en"]
        if c.get("lat"):
            lb["geo"] = {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lng"]}
            lb["hasMap"] = c["maps"]
        schemas.insert(0, lb)

    en_block = (f"Isha Yoga Center {en}: the permanent Isha Yoga centre for {en} and nearby areas"
                if perm else f"Isha Yoga classes in {en}: the 7-day Isha Yoga program (Inner Engineering) is held from time to time in a local hall")
    body = ev_banners(c["slug"]) + f"""
<div class="phead"><img src="/images/adiyogi-hero-960.webp" alt="ஆதியோகி – ஈஷா யோகா {short_ta}" width="960" height="540" fetchpriority="high"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/">முகப்பு</a> › <a href="/isha-yoga-centres/">மையங்கள்</a> › {n}</div>
{badge}
<h1>{h1}</h1>
<p class="suben" lang="en">{"Isha Yoga Center " + en_t if perm else "Yoga classes in " + en_t} · yoga & meditation classes in Tamil</p>
<p class="lead">{lead}</p>
<div class="btns"><a class="pill o" href="#inq">அடுத்த வகுப்பு – பெயர் பதிவு</a><a class="pill" href="tel:+91{p_}">அழைக்க {fmt_phone(p_)}</a><a class="pill ghost" href="https://wa.me/{w_}">WhatsApp</a></div>
</div></div></div>

<section class="s"><div class="wrap grid12">
<div>
<h2>{n} – வரவிருக்கும் வகுப்புகள்</h2>
{program_rows(ps, "np-" + c["slug"], f"<b>அடுத்த வகுப்பு தேதி விரைவில் அறிவிக்கப்படும்.</b><br>பக்கத்தில் உள்ள படிவத்தில் உங்கள் பெயரைப் பதிவு செய்யுங்கள் – {n} பகுதியில் வகுப்பு அறிவிக்கப்பட்டதும் தன்னார்வலர் அழைப்பார்.", show_centre=False)}

{free_block(c)}

<h2 style="margin-top:44px">7 நாள் ஈஷா யோகா வகுப்பு (இன்னர் இன்ஜினியரிங்)</h2>
<p>சத்குரு வடிவமைத்த இந்த வகுப்பு ஆங்கிலத்தில் “Inner Engineering” என்று அழைக்கப்படுகிறது. 7 நாட்களில் உடல், மனம், உணர்ச்சிகளை சமநிலையில் வைத்திருக்கும் வழிகள் கற்றுத்தரப்பட்டு, நிறைவில் <b>ஷாம்பவி மஹாமுத்ரா க்ரியா</b> தீட்சை வழங்கப்படும். <a href="/isha-yoga-7-day-program/">வகுப்பைப் பற்றி மேலும்</a></p>
{IE_CARDS}

<div style="margin-top:44px">{place}</div>

<h2 style="margin-top:44px">யாருக்கான வகுப்பு?</h2>
<ul>
<li><b>பெண்களுக்கு</b> – இல்லத்தரசிகள், வேலைக்குச் செல்லும் பெண்கள் அனைவரும் கலந்துகொள்ளலாம்.</li>
<li><b>வேலைக்குச் செல்பவர்களுக்கு</b> – காலை அல்லது மாலை பேட்ச்; உங்கள் நேரத்திற்கு ஏற்றதைத் தேர்ந்தெடுக்கலாம்.</li>
<li><b>முதல்முறை வருபவர்களுக்கு</b> – யோகா அனுபவம் தேவையில்லை.</li>
<li><b>தியானம் கற்க விரும்புபவர்களுக்கு</b> – ஷாம்பவி மஹாமுத்ரா, தினமும் வீட்டில் செய்யக்கூடிய தியானப் பயிற்சி.</li>
</ul>

<h2 style="margin-top:44px">அருகிலுள்ள பகுதிகள்</h2>
<p>இந்தப் பகுதி மக்களும் {n} வகுப்பில் கலந்துகொள்ளலாம்:</p>
<ul class="chips">{"".join(f"<li>{x}</li>" for x in near)}</ul>

<h2 style="margin-top:44px">அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{faq_html(faqs)}
<p class="upd">தகவல் புதுப்பிக்கப்பட்டது: <time datetime="{TODAY_S}">{TODAY.day} {MONTHS[TODAY.month-1]} {TODAY.year}</time></p>

{EXTRA.get(c["slug"], "")}
{en_html(c, nearest)}</div>
{inquiry(c["slug"], f"{n} – அடுத்த வகுப்பு பற்றி அறிய")}
</div></section>

{f'<section class="s alt"><div class="wrap"><h2>{DISTRICT_TA[c["district"]]} – மற்ற மையங்கள்</h2><ul class="towns">{rel_html}</ul><p><a href="/isha-yoga-centres/">எல்லா மையங்களும் →</a></p></div></section>' if related else ''}
"""
    write(path + "index.html", head(title, desc, path, schemas) + header("isha-yoga-centres/", c) + body + footer(c))


def build_home():
    title = "Isha Yoga Classes – Erode, Salem, Namakkal, Karur | Isha Yoga West"
    desc = "Isha Yoga classes near you: ஈரோடு, சேலம், நாமக்கல், கரூர், திருப்பூர் – 26 இடங்களில் 7 நாள் ஈஷா யோகா வகுப்பு (Inner Engineering). உங்கள் ஊரைத் தேடுங்கள்."
    faqs = [
        ("ஈஷா யோகா 7 நாள் வகுப்பு என்றால் என்ன?", "சத்குரு வடிவமைத்த ஈஷா யோகா வகுப்பு (இன்னர் இன்ஜினியரிங்). 7 நாட்கள் நடைபெறும் இந்த வகுப்பின் நிறைவில் ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சை வழங்கப்படும்."),
        ("என் ஊருக்கு அருகில் வகுப்பு எங்கே?", "மேலே உள்ள தேடலில் உங்கள் ஊரின் பெயரை உள்ளிடுங்கள், அல்லது மையங்கள் பட்டியலைப் பாருங்கள். ஈரோடு முதல் சேலம் வரை 26 இடங்களில் வகுப்புகள் நடைபெறுகின்றன."),
        ("வகுப்பு எந்த மொழியில்?", "இந்த இணையதளத்தில் உள்ள வகுப்புகள் தமிழில் நடைபெறுகின்றன."),
        ("யோகா அனுபவம் தேவையா?", "தேவையில்லை. முதல்முறை வருபவர்களுக்கான வகுப்பு இது."),
        ("பதிவு செய்வது எப்படி?", f"உங்கள் ஊரின் பக்கத்தில் உள்ள படிவத்தில் பெயரும் எண்ணும் கொடுங்கள், அல்லது {fmt_phone(SITE['phone'])} எண்ணில் அழையுங்கள்."),
    ]
    site_schema = {"@context": "https://schema.org", "@type": "WebSite", "name": "Isha Yoga West", "alternateName": "ஈஷா யோகா மேற்கு மண்டலம்",
                   "url": DOM + "/", "inLanguage": "ta",
                   "potentialAction": {"@type": "SearchAction", "target": DOM + "/search/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    perm_n = sum(1 for c in CENTRES if c["kind"] == "permanent")
    body = ev_banners() + f"""
<div class="hero">
<picture><source media="(max-width:700px)" srcset="/images/adiyogi-hero-960.webp"><img src="/images/adiyogi-hero-1920.webp" alt="ஆதியோகி, காலை வானின் கீழ்" width="1920" height="1080" fetchpriority="high"></picture>
<div class="wrap"><div class="hero-text">
<h1>சமநிலை காணுங்கள்.<br><span>விழிப்புடன் வாழுங்கள்.</span></h1>
<p class="lead">ஈரோடு முதல் சேலம் வரை {len(CENTRES)} இடங்களில் ஈஷா யோகா வகுப்புகள். உங்கள் ஊருக்கு அருகில், தமிழில், ஈஷா தன்னார்வலர்களால்.</p>
<form class="bigsearch" role="search" action="/search/"><label class="sr" for="mq">வகுப்பு அல்லது ஊர்</label><input id="mq" name="q" type="search" placeholder="உங்கள் ஊரைத் தேடுங்கள் (எ.கா. சேலம்)"><button type="submit">தேடு</button></form>
</div></div>
<div class="strip">
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><p style="margin:0"><b>{len(CENTRES)} இடங்கள்</b><span>{perm_n} நிரந்தர மையங்கள்</span></p></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4" aria-hidden="true"><path d="M4 5h16v11H8l-4 4z"/></svg><p style="margin:0"><b>தமிழில் வகுப்பு</b><span>எளிமையான விளக்கம்</span></p></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 7v5l3 2"/></svg><p style="margin:0"><b>காலை · மாலை</b><span>வேலை நேரத்திற்கு ஏற்ப</span></p></div>
<div><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4" aria-hidden="true"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M14 20c0-2.5 1.5-4.5 4-4.5s3 1.5 3 4.5"/></svg><p style="margin:0"><b>தன்னார்வலர்கள்</b><span>உடன் இருந்து வழிகாட்ட</span></p></div>
</div>
</div>

<section class="s"><div class="wrap grid12">
<div>
<h2>அடுத்து வரும் வகுப்புகள்</h2>
{program_rows(LIVE, "np-all", "<b>புதிய வகுப்பு தேதிகள் விரைவில் அறிவிக்கப்படும்.</b><br>உங்கள் ஊரைத் தேர்ந்தெடுத்து பெயரைப் பதிவு செய்யுங்கள் – உங்கள் பகுதியில் வகுப்பு அறிவிக்கப்பட்டதும் அழைப்போம்.")}
{quote_card()}
<h2 style="margin-top:48px">ஈஷா யோகா பயிற்சி வகுப்புகள் – யாருக்கு?</h2>
<p><b>இலவச யோகா வகுப்பு:</b> எல்லா {len(CENTRES)} ஊர்களிலும் இலவச சூர்ய சக்தி யோகா வகுப்புகள் நடைபெறுகின்றன – <a href="/{FREE_PATH}">இலவச யோகா வகுப்புகள் →</a></p>
<p>பெண்களுக்கான, மாணவர்களுக்கான, வேலைக்குச் செல்பவர்களுக்கான, முதியவர்களுக்கான – அனைவருக்குமான யோகா மற்றும் தியான வகுப்பு. அதிகாலை அல்லது மாலை பேட்ச். வகுப்பு கட்டணத்துடன் நடைபெறும்; கட்டண விவரம் ஒவ்வொரு வகுப்புக்கும் அறிவிக்கப்படும்.</p>
<h2 style="margin-top:48px">7 நாள் ஈஷா யோகா வகுப்பு</h2>
<p>சத்குரு வடிவமைத்த ஈஷா யோகா வகுப்பு (இன்னர் இன்ஜினியரிங்) – வாழ்க்கையை அமைதியாகவும் தெளிவாகவும் நடத்துவதற்கான கருவிகள், நிறைவில் ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சை. <a href="/isha-yoga-7-day-program/">மேலும் அறிய</a></p>
{IE_CARDS}
</div>
{inquiry(None)}
</div></section>

<section class="s alt"><div class="wrap">
<h2>உங்கள் ஊருக்கு அருகிலுள்ள ஈஷா யோகா மையம்</h2>
<p>“நிரந்தர மையம்” – ஈஷா யோகா மையக் கட்டடம் உள்ள இடங்கள். மற்ற ஊர்களில் 7 நாள் வகுப்பு அவ்வப்போது உள்ளூர் மண்டபத்தில் நடைபெறுகிறது.</p>
{town_grid(CENTRES)}
</div></section>

<section class="s"><div class="wrap" style="max-width:820px">
<h2>அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{faq_html(faqs)}
<div class="en" lang="en" style="margin-top:40px"><h2>Isha Yoga classes in Erode, Salem, Namakkal, Karur and Tiruppur districts</h2>
<p>Isha Yoga West lists the Isha Yoga centres in Tamil Nadu's western region and the yoga classes they hold – the 7-day Isha Yoga program (Inner Engineering, in Tamil) with Shambhavi Mahamudra Kriya, a yoga and meditation practice. Towns include Erode, Gobichettipalayam, Sathyamangalam, Salem, Namakkal, Velayuthampalayam, Karur, Pallipalayam, Tiruchengode, Mettur, Attur and more. Search for your town above to find the nearest centre and the next program.</p>
<p>The classes are open to men and women – ladies, homemakers, students, working professionals and seniors – and to complete beginners. Early morning and evening batches are usually offered; timings and fees are announced with each program. Isha Yoga is a program of Isha Foundation, founded by Sadhguru.</p></div>
</div></section>
"""
    write("index.html", head(title, desc, "", [site_schema, faq_schema(faqs)], preload="images/adiyogi-hero-1920.webp") + header("") + body + footer())


def build_centres_hub():
    title = "Isha Yoga Centres – Erode, Salem, Namakkal | ஈஷா யோகா மையங்கள்"
    desc = f"All {len(CENTRES)} Isha Yoga centres and class towns in Erode, Salem, Namakkal, Karur, Tiruppur districts. உங்கள் ஊருக்கு அருகிலுள்ள ஈஷா யோகா மையம்."
    path = "isha-yoga-centres/"
    items = {"@context": "https://schema.org", "@type": "ItemList",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"Isha Yoga {c['en']}", "url": f"{DOM}/{url(c)}"} for i, c in enumerate(CENTRES)]}
    body = f"""
<div class="phead"><img src="/images/adiyogi-hero-960.webp" alt="ஆதியோகி – ஈஷா யோகா மையங்கள்" width="960" height="540"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/">முகப்பு</a> › மையங்கள்</div>
<h1>ஈஷா யோகா மையங்கள் – மேற்கு மண்டலம்</h1>
<p class="lead">ஈரோடு, திருப்பூர், கரூர், நாமக்கல், சேலம் மாவட்டங்களில் {len(CENTRES)} இடங்கள் – நிரந்தர ஈஷா யோகா மையங்களும், அவ்வப்போது வகுப்பு நடைபெறும் ஊர்களும். உங்கள் ஊருக்கு அருகிலுள்ள யோகா பயிற்சி மையத்தைத் தேர்ந்தெடுத்து அடுத்த வகுப்பு விவரத்தைப் பாருங்கள்.</p>
</div></div></div>
<section class="s"><div class="wrap grid12"><div><h2>மாவட்ட வாரியாக ஈஷா யோகா மையங்கள்</h2>{town_grid(CENTRES)}
<div class="en" lang="en" style="margin-top:30px"><h2>Isha Yoga centres in western Tamil Nadu</h2><p>Find the Isha Yoga center (Isha Foundation centre) nearest to you: permanent centres in Erode, Salem, Namakkal, Gobichettipalayam, Sathyamangalam, Velayuthampalayam, Kunjandiyur and Pallipalayam, and Isha Yoga programs held in local halls in the other towns listed above.</p></div>
</div>{inquiry(None)}</div></section>"""
    write(path + "index.html", head(title, desc, path, [items, crumbs_schema([("Isha Yoga West", ""), ("மையங்கள்", path)])]) + header(path) + body + footer())


def build_program():
    path = "isha-yoga-7-day-program/"
    title = "Isha Yoga 7 Days Program (Inner Engineering) | ஈஷா யோகா 7 நாள் வகுப்பு"
    desc = "Isha Yoga 7 days program (Inner Engineering) in Tamil, with Shambhavi Mahamudra Kriya. ஈரோடு, சேலம், நாமக்கல், கரூர் – அடுத்த வகுப்பு தேதிகள்."
    faqs = [
        ("ஈஷா யோகா வகுப்பும் இன்னர் இன்ஜினியரிங்கும் ஒன்றா?", "ஆம். சத்குரு வடிவமைத்த இந்த வகுப்பு தமிழில் “ஈஷா யோகா வகுப்பு” என்றும் ஆங்கிலத்தில் “Inner Engineering” என்றும் அழைக்கப்படுகிறது."),
        ("ஷாம்பவி மஹாமுத்ரா என்றால் என்ன?", "வகுப்பின் நிறைவில் தீட்சையாக வழங்கப்படும் 21 நிமிடப் பயிற்சி. தீட்சை பெற்றபின் தினமும் வீட்டிலேயே செய்யலாம்."),
        ("தினமும் எவ்வளவு நேரம் வகுப்பு?", "பொதுவாக காலை அல்லது மாலை சுமார் இரண்டரை மணி நேரம். ஒவ்வொரு வகுப்பின் சரியான நேரமும் அந்த ஊரின் பக்கத்தில் அறிவிக்கப்படும்."),
        ("7 நாட்களும் வர வேண்டுமா?", "ஆம். தீட்சை பெற 7 நாட்களும் முழுமையாகக் கலந்துகொள்ள வேண்டும்."),
        ("கட்டணம் எவ்வளவு?", "கட்டண விவரம் ஒவ்வொரு வகுப்புக்கும் அறிவிக்கப்படும். உங்கள் ஊரின் பக்கத்தில் விவரம் கேட்கலாம்."),
    ]
    course = {"@context": "https://schema.org", "@type": "Course", "name": "Isha Yoga 7-day program (Inner Engineering) – Tamil",
              "description": "7-day Isha Yoga program designed by Sadhguru, with initiation into Shambhavi Mahamudra Kriya, conducted in Tamil.",
              "inLanguage": "ta", "provider": ORG}
    body = f"""
<div class="phead"><img src="/images/dhyanalinga-960.webp" alt="தியானலிங்கம் – ஈஷா யோகா 7 நாள் வகுப்பு" width="960" height="540"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/">முகப்பு</a> › 7 நாள் வகுப்பு</div>
<h1>ஈஷா யோகா 7 நாள் வகுப்பு</h1>
<p class="lead">சத்குரு வடிவமைத்த ஈஷா யோகா வகுப்பு (இன்னர் இன்ஜினியரிங்), ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சையுடன் – தமிழில், உங்கள் ஊருக்கு அருகில்.</p>
<div class="btns"><a class="pill o" href="#dates">அடுத்த வகுப்பு தேதிகள்</a><a class="pill ghost" href="#inq">விவரம் கேட்க</a></div>
</div></div></div>
<section class="s"><div class="wrap grid12"><div>
<h2>இந்த வகுப்பு யாருக்கு?</h2>
<p>மன அழுத்தம், கோபம், தூக்கமின்மை, கவனச்சிதறல் – இவற்றிலிருந்து விடுபட்டு அமைதியாகவும் உற்சாகமாகவும் வாழ விரும்பும் அனைவருக்கும். யோகா அனுபவம் தேவையில்லை.</p>
{IE_CARDS}
<h2 style="margin-top:44px">7 நாட்களில் என்ன நடக்கும்?</h2>
<ul>
<li>வாழ்க்கையின் அடிப்படைக் கேள்விகளைப் புதிய கோணத்தில் பார்க்கும் விளக்கங்கள்</li>
<li>உடலையும் மனதையும் சமநிலையில் வைக்கும் எளிய பயிற்சிகள்</li>
<li>நிறைவில் ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சை – வீட்டில் தொடர்ந்து செய்ய</li>
</ul>
<h2 id="dates" style="margin-top:44px">அடுத்த வகுப்பு தேதிகள்</h2>
{program_rows([p for p in LIVE if p["type"] == "ie"], "np-prog", "<b>புதிய தேதிகள் விரைவில்.</b> கீழே உங்கள் ஊரைத் தேர்ந்தெடுங்கள் அல்லது படிவத்தில் பெயரைப் பதிவு செய்யுங்கள்.")}
<h2 style="margin-top:44px">உங்கள் ஊரில் வகுப்பு</h2>
{town_grid(CENTRES)}
<h2 style="margin-top:44px">அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{faq_html(faqs)}
<div class="en" lang="en" style="margin-top:40px"><h2>Isha Yoga 7 days program (Inner Engineering) in Tamil</h2>
<p>The 7-day Isha Yoga program, known in English as Inner Engineering, is designed by Sadhguru. Shambhavi Mahamudra Kriya is part of Inner Engineering: initiation is given at the end of the program, and it is a 21-minute practice you continue daily at home. This in-person (offline) program is held in Tamil across Erode, Salem, Namakkal, Karur and Tiruppur districts, for beginners as well as those who already practise yoga.</p>
<p>Program and course fees, and the cost, are announced with each program's dates. For Isha's own description of the program and the benefits of Shambhavi Mahamudra, see <a href="https://isha.sadhguru.org">isha.sadhguru.org</a>.</p></div>
</div>{inquiry(None)}</div></section>"""
    write(path + "index.html", head(title, desc, path, [course, faq_schema(faqs), crumbs_schema([("Isha Yoga West", ""), ("7 நாள் வகுப்பு", path)])], og_img="images/isha-yoga-west-og.jpg") + header(path) + body + footer())


def tdate(d):
    d = datetime.date.fromisoformat(d)
    return f"{d.day} {MONTHS[d.month-1]} {d.year}"


def quote_card():
    if not QUOTES:
        return ""
    q = QUOTES[0]
    return f"""<figure class="qcard"><p class="pop-k">இன்றைய சத்குரு வாசகம் · {tdate(q['d'])}</p>
<blockquote>{E(q['t'])}</blockquote><figcaption>— சத்குரு</figcaption>
<a href="/{QPATH}">மேலும் சத்குரு வாசகங்கள் →</a></figure>"""


def build_quotes():
    if not QUOTES:
        return
    path = QPATH
    q, rest = QUOTES[0], QUOTES[1:31]
    title = "Sadhguru Quotes in Tamil – இன்றைய சத்குரு வாசகம் | Isha Yoga West"
    desc = "சத்குரு தமிழ் பொன்மொழிகள் – இன்றைய சத்குரு வாசகம் (" + tdate(q["d"]) + "): " + q["t"][:90] + "…"
    person = {"@type": "Person", "name": "Sadhguru", "url": "https://isha.sadhguru.org/in/en/sadhguru"}
    items = [{"@type": "Quotation", "text": x["t"], "inLanguage": "ta", "creator": person, "datePublished": x["d"], "isBasedOn": x["u"]} for x in QUOTES[:31]]
    page = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "சத்குரு தமிழ் வாசகங்கள்", "url": f"{DOM}/{path}",
            "inLanguage": "ta", "dateModified": q["d"], "hasPart": items}
    lst = "".join(f'<li><blockquote>{E(x["t"])}</blockquote><small><time datetime="{x["d"]}">{tdate(x["d"])}</time> · <a href="{E(x["u"])}" rel="noopener">மூலம்</a></small></li>' for x in rest)
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/">முகப்பு</a> › சத்குரு வாசகம்</div>
<h1 style="font-size:clamp(28px,4vw,42px)">இன்றைய சத்குரு வாசகம்</h1>
<p class="suben" lang="en" style="color:var(--muted)">Sadhguru quotes in Tamil · சத்குரு தமிழ் பொன்மொழிகள்</p>
<figure class="qcard big"><p class="pop-k"><time datetime="{q['d']}">{tdate(q['d'])}</time></p>
<blockquote>{E(q['t'])}</blockquote><figcaption>— சத்குரு</figcaption></figure>
<p class="upd">தினமும் காலை புதிய வாசகம். மூலம்: <a href="{E(q['u'])}" rel="noopener">isha.sadhguru.org</a> – ஈஷா அறக்கட்டளையின் அதிகாரப்பூர்வ இணையதளம்.</p>
<div class="btns" style="margin:22px 0 10px"><a class="pill o" href="/isha-yoga-7-day-program/">சத்குருவின் 7 நாள் ஈஷா யோகா வகுப்பு</a><a class="pill ghost" href="#inq">அருகிலுள்ள வகுப்பு பற்றி அறிய</a></div>
<h2 style="margin-top:44px">முந்தைய நாட்களின் சத்குரு வாசகங்கள்</h2>
<ul class="qlist">{lst}</ul>
<div class="en" lang="en" style="margin-top:40px"><h2>Daily Sadhguru quotes in Tamil</h2>
<p>A new quote from Sadhguru in Tamil every day, taken from the official Isha Foundation website. To experience the practices Sadhguru offers, join the 7-day Isha Yoga program (Inner Engineering) held in Tamil across Erode, Salem, Namakkal, Karur and Tiruppur districts.</p></div>
</div>{inquiry(None, "சத்குருவின் யோகா வகுப்பு – விவரம் கேட்க")}</div></section>"""
    write(path + "index.html", head(title, desc, path, [page, crumbs_schema([("Isha Yoga West", ""), ("சத்குரு வாசகம்", path)])]) + header(path) + body + footer())


def build_free():
    path = FREE_PATH
    title = "Free Yoga Classes Near Me – Surya Shakti (Isha) | இலவச யோகா வகுப்பு – சூர்ய சக்தி"
    desc = "Free yoga classes (Surya Shakti) & meditation classes near you: ஈரோடு, சேலம், நாமக்கல், கரூர், திருப்பூர் – 26 ஊர்களில் இலவச சூர்ய சக்தி யோகா பயிற்சி, பெண்களுக்கும்."
    frees = [p for p in LIVE if PROGRAM_TYPES[p["type"]].get("free")]
    faqs = [
        ("ஈஷா இலவச யோகா வகுப்பு எது?", "சூர்ய சக்தி – உடலை சூரியனுடன் ஒத்திசைவாக்கி வலிமையாக்கும் ஈஷா ஹட யோகப் பயிற்சி. மேற்கு மண்டலத்தின் 26 ஊர்களிலும் ஈஷா தன்னார்வலர்கள் இதை இலவசமாக நடத்துகிறார்கள்."),
        ("சூர்ய சக்தியும் சூர்ய க்ரியாவும் ஒன்றா?", "இல்லை. இலவச வகுப்பில் கற்றுத்தரப்படுவது சூர்ய சக்தி – முக்கியமாக உடல் வலிமைக்கான பயிற்சி. சூர்ய க்ரியா 21 படிநிலை கொண்ட, ஆன்மீக நோக்கம் அதிகமுள்ள தனிப் பயிற்சி; அது ஈஷா ஹட யோகா நிகழ்ச்சிகளில் கற்றுத்தரப்படுகிறது."),
        ("யார் கலந்துகொள்ளலாம்? வயது வரம்பு உண்டா?", "7 வயதுக்கு மேற்பட்ட அனைவரும் கலந்துகொள்ளலாம். யோகா அனுபவம் தேவையில்லை."),
        ("யார் கலந்துகொள்ளக் கூடாது?", "ஈஷா அறக்கட்டளையின் வழிகாட்டுதலின்படி கருவுற்ற பெண்கள், குடலிறக்கம் (hernia) உள்ளவர்கள், கடந்த 6 மாதங்களுக்குள் பெரிய அறுவை சிகிச்சை செய்தவர்கள் கலந்துகொள்ள வேண்டாம். வேறு உடல்நிலை இருந்தால் வகுப்புக்கு முன் தன்னார்வலரிடம் சொல்லுங்கள்."),
        ("வகுப்புக்கு எப்படி வர வேண்டும்?", "வெறும் வயிற்றுடன் வாருங்கள் – சாப்பிட்டு 4 மணி நேரம் கழித்து. தளர்வான ஆடை அணியுங்கள்; யோகா மேட் அல்லது பெட் ஷீட் கொண்டு வரலாம். வகுப்பு தொடங்க 10 நிமிடம் முன்பே வந்து அமருங்கள்."),
        ("பெண்களுக்கு மட்டும் இலவச யோகா வகுப்பு உண்டா?", "பெண்கள் தயக்கமின்றி கலந்துகொள்ளலாம். பெண்களுக்கான தனி பேட்ச் இருந்தால் உங்கள் ஊரின் பக்கத்தில் அறிவிக்கப்படும்; தன்னார்வலரிடம் கேட்கலாம்."),
        ("இலவச தியான வகுப்பு உண்டா?", "சத்குருவின் ஈஷா க்ரியா என்ற எளிய வழிகாட்டப்பட்ட தியானம் இலவசம். ஆழமான தியானப் பயிற்சிக்கு 7 நாள் ஈஷா யோகா வகுப்பில் ஷாம்பவி மஹாமுத்ரா க்ரியா கற்றுத்தரப்படுகிறது."),
    ]
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/">முகப்பு</a> › இலவச யோகா வகுப்புகள்</div>
<h1 style="font-size:clamp(28px,4vw,42px)">இலவச யோகா வகுப்புகள் – சூர்ய சக்தி</h1>
<p class="suben" lang="en" style="color:var(--muted)">Free yoga classes near you · Surya Shakti by Isha · Erode, Salem, Namakkal, Karur, Tiruppur</p>
<p class="lead">ஈரோடு முதல் சேலம் வரை {len(CENTRES)} ஊர்களில் ஈஷா தன்னார்வலர்கள் இலவச யோகா பயிற்சி நடத்துகிறார்கள் – <b>சூர்ய சக்தி</b> (சூரிய சக்தி), உடலை சூரியனுடன் ஒத்திசைவாக்கி வலிமையாக்கும் ஈஷா ஹட யோகப் பயிற்சி. கட்டணம் இல்லை; 7 வயதுக்கு மேற்பட்ட அனைவருக்கும்.</p>
<h2 style="margin-top:36px">வரவிருக்கும் இலவச வகுப்புகள்</h2>
{program_rows(frees, "np-free", "<b>அடுத்த இலவச வகுப்பு தேதிகள் விரைவில்.</b> கீழே உங்கள் ஊரைத் தேர்ந்தெடுங்கள் அல்லது படிவத்தில் பெயரைப் பதிவு செய்யுங்கள் – தேதி அறிவிக்கப்பட்டதும் அழைப்போம்.")}
<h2 style="margin-top:44px">சூர்ய சக்தி என்றால் என்ன?</h2>
<p>இது உடலமைப்பை சூரியனுடன் ஒத்திசைவாக்கி வலிமையாக்கும் யோகப் பயிற்சி என்று ஈஷா அறக்கட்டளை விளக்குகிறது. சத்குருவின் விளக்கப்படி, சூரியனுடன் தொடர்புடைய மூன்று பயிற்சிகளில் சூர்ய சக்தி முக்கியமாக உடல் வலிமைக்கானது; சூர்ய நமஸ்காரம், சூர்ய க்ரியா ஆகியவை மற்ற இரண்டு.</p>
<h2 style="margin-top:44px">பலன்கள்</h2>
<p>ஈஷா அறக்கட்டளை குறிப்பிடும் பலன்கள்:</p>
<ul><li>இதய வலிமை</li><li>ஆற்றல் அதிகரிப்பு</li><li>செரிமான மண்டலம் சீராகும்</li><li>ஹார்மோன் சமநிலை</li><li>மூட்டுகளின் உராய்வு குறையும்</li><li>மனத் தெளிவும் கவனக்குவிப்பும்</li></ul>
<p class="note">இது ஒரு யோகப் பயிற்சி; மருத்துவ சிகிச்சைக்கு மாற்று அல்ல.</p>
<h2 style="margin-top:44px">யார் கலந்துகொள்ளலாம்? வகுப்புக்கு எப்படி வர வேண்டும்?</h2>
<ul>
<li><b>வயது:</b> 7 வயதுக்கு மேற்பட்ட அனைவரும் – பெண்கள், மாணவர்கள், வேலைக்குச் செல்பவர்கள், முதல்முறை வருபவர்கள்.</li>
<li><b>கலந்துகொள்ள வேண்டாதவர்கள்:</b> கருவுற்ற பெண்கள், குடலிறக்கம் (hernia) உள்ளவர்கள், கடந்த 6 மாதங்களுக்குள் பெரிய அறுவை சிகிச்சை செய்தவர்கள்.</li>
<li><b>வெறும் வயிற்றுடன்:</b> சாப்பிட்டு 4 மணி நேரம் கழித்து வாருங்கள்.</li>
<li><b>உடை, மேட்:</b> தளர்வான ஆடை; யோகா மேட் அல்லது பெட் ஷீட் கொண்டு வரலாம்.</li>
<li><b>நேரம்:</b> வகுப்பு தொடங்க 10 நிமிடம் முன்பே வந்து அமருங்கள்.</li>
</ul>
<p><a href="/surya-kriya/">சூர்ய க்ரியா, சூர்ய நமஸ்காரத்திலிருந்து இது எப்படி வேறுபடுகிறது? →</a></p>
<h2 style="margin-top:44px">இலவச தியான வகுப்பு</h2>
<p>தியானம் கற்க விரும்பினால், சத்குருவின் <a href="/isha-kriya-meditation-tamil/"><b>ஈஷா க்ரியா</b></a> என்ற எளிய வழிகாட்டப்பட்ட தியானத்துடன் இலவசமாகத் தொடங்கலாம். ஆழமான தியானப் பயிற்சிக்கு <a href="/isha-yoga-7-day-program/">7 நாள் ஈஷா யோகா வகுப்பு</a> – ஷாம்பவி மஹாமுத்ரா க்ரியா.</p>
<h2 style="margin-top:44px">உங்கள் ஊரில் இலவச யோகா வகுப்பு</h2>
{town_grid(CENTRES)}
<h2 style="margin-top:44px">அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{faq_html(faqs)}
<div class="en" lang="en" style="margin-top:40px"><h2>Free yoga classes near me – Surya Shakti by Isha volunteers</h2>
<p>Looking for free yoga classes near you in Tamil Nadu? Isha volunteers conduct free Surya Shakti yoga classes in all {len(CENTRES)} towns of the West Zone: Erode, Salem, Namakkal, Karur, Tiruppur district and nearby towns. It is an Isha hatha yoga practice that aligns the body with the sun and strengthens it; benefits listed by Isha Foundation include a stronger heart, more energy, better digestion, hormonal balance, less friction in the joints, and clarity and focus. Classes are in Tamil and free of cost.</p>
<p>Who can join: anyone above 7 years – women and ladies, beginners, students and seniors; no experience is needed, and seniors should mention any health condition to the volunteer. Where a batch only for ladies is arranged, it is announced on that town's page. These are Isha Foundation's free yoga sessions, run locally by volunteers. Pregnant women, people with a hernia and anyone who had major surgery in the last six months should not attend. Come on an empty stomach (4 hours after a meal), in loose clothes, with a yoga mat or bedsheet. Surya Shakti is not the same as Surya Kriya, a separate 21-step practice taught in Isha Hatha Yoga programs.</p>
<p>Free meditation classes near me: begin with Isha Kriya, a free guided meditation by Sadhguru, and learn Shambhavi Mahamudra Kriya in the 7-day Isha Yoga program (Inner Engineering). Choose your town above, or register your name to hear about the next free class near you.</p></div>
<h2 style="margin-top:44px">ஆதாரங்கள் (Sources)</h2><ul class="src"><li><a href="https://isha.sadhguru.org/yoga-meditation/in/ta/surya-shakti" rel="noopener">சூரிய சக்தி – ஈஷா அறக்கட்டளை (தமிழ்)</a></li><li><a href="https://isha.sadhguru.org/in/en/wisdom/article/classical-yoga-surya-kriya-and-surya-shakti" rel="noopener">Classical Yoga: Surya Kriya and Surya Shakti – Isha Foundation</a></li></ul>
</div>{inquiry(None, "இலவச யோகா வகுப்பு – பெயர் பதிவு")}</div></section>"""
    write(path + "index.html", head(title, desc, path, [faq_schema(faqs), crumbs_schema([("Isha Yoga West", ""), ("இலவச யோகா வகுப்புகள்", path)])]) + header(path) + body + footer())


def build_search():
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/">முகப்பு</a> › தேடல்</div>
<h1 style="font-size:clamp(28px,4vw,42px)">வகுப்பு / மையம் தேடல்</h1>
<form class="bigsearch" role="search" action="/search/" style="margin:10px 0 26px;border:1px solid var(--line)"><label class="sr" for="sq">வகுப்பு அல்லது ஊர்</label><input id="sq" name="q" type="search" placeholder="ஊர் அல்லது வகுப்பின் பெயர்"><button type="submit">தேடு</button></form>
<div id="results" class="results"><noscript>தேடலுக்கு JavaScript தேவை. <a href="/isha-yoga-centres/">எல்லா மையங்களும்</a></noscript></div>
</div>{inquiry(None)}</div></section>"""
    write("search/index.html", head("தேடல் | Isha Yoga West", "ஈஷா யோகா வகுப்பு அல்லது மையத்தைத் தேடுங்கள்.", "search/", noindex=True) + header("") + body + footer())


def build_404():
    body = f"""<section class="s"><div class="wrap"><h1>பக்கம் கிடைக்கவில்லை</h1><p>நீங்கள் தேடிய பக்கம் இல்லை. உங்கள் ஊரைத் தேடுங்கள்:</p>
<form class="bigsearch" role="search" action="/search/" style="border:1px solid var(--line)"><input name="q" type="search" placeholder="எ.கா. ஈரோடு" aria-label="ஊர்"><button type="submit">தேடு</button></form>
<p style="margin-top:20px"><a href="/isha-yoga-centres/">எல்லா மையங்களும் →</a></p></div></section>"""
    write("404.html", head("பக்கம் கிடைக்கவில்லை | Isha Yoga West", "", "404.html", noindex=True) + header("") + body + footer())


def llms_txt():
    L = ["# Isha Yoga West (ஈஷா யோகா மேற்கு மண்டலம்)", "",
         "> Isha Yoga centres and Isha Yoga programs (designed by Sadhguru, Isha Foundation) in Erode, Salem, Namakkal, Karur and Tiruppur districts of Tamil Nadu, India. Run by Isha volunteers. Site language: Tamil, with short English summaries.", "",
         "Key facts:",
         "- Main program: the 7-day Isha Yoga program, called Inner Engineering in English, conducted in Tamil. It ends with initiation into Shambhavi Mahamudra Kriya, a 21-minute daily practice.",
         f"- Free yoga classes: Isha volunteers conduct free Surya Shakti yoga classes in all {len(CENTRES)} towns; free guided meditation (Isha Kriya) is also offered.",
         "- No yoga experience is needed. Men and women of all ages can join. Morning and evening batches are usually offered; dates, timings, venue and fees are announced on each town's page.",
         f"- {sum(1 for c in CENTRES if c['kind'] == 'permanent')} towns have a permanent Isha Yoga centre; in the other towns the 7-day program is held from time to time in a local hall.",
         f"- General contact: +91 {fmt_phone(SITE['phone'])}. Official Isha Foundation website: https://isha.sadhguru.org", "",
         "## Pages", f"- [Home]({DOM}/): search by town, upcoming programs", f"- [All centres]({DOM}/isha-yoga-centres/)",
         f"- [7-day Isha Yoga program / Inner Engineering]({DOM}/isha-yoga-7-day-program/)", f"- [Free yoga classes (Surya Shakti) in all {len(CENTRES)} towns]({DOM}/{FREE_PATH})", f"- [Daily Sadhguru quote in Tamil]({DOM}/{QPATH})", f"- [Isha Kriya – free guided meditation, in Tamil]({DOM}/isha-kriya-meditation-tamil/)", f"- [Surya Kriya – what it is, benefits, how it differs from the free Surya Shakti class]({DOM}/surya-kriya/)", f"- [Special events (English)]({DOM}/{events_mod.PATH})", f"- [English version of this site]({DOM}/en/): home, centres, 7-day program, free classes and every town page are also available in English under /en/", "", "## Permanent centres"]
    for c in CENTRES:
        if c["kind"] == "permanent":
            L.append(f"- [Isha Yoga Center {c['en']} ({c['ta']})]({DOM}/{url(c)}): " + (c.get("address_en") or "address to be added") + f"; phone +91 {fmt_phone(phone(c))}")
    L += ["", "## Towns with programs in a local hall"]
    for c in CENTRES:
        if c["kind"] != "permanent":
            nr = BY.get(c.get("nearest"))
            L.append(f"- [Yoga classes in {c['en'].replace(' – ', ' ')} ({c['ta']})]({DOM}/{url(c)})" + (f"; nearest permanent centre: {nr['en']}" if nr else ""))
    if LIVE:
        L += ["", "## Upcoming programs"]
        for p in LIVE:
            c = BY[p["centre"]]
            L.append(f"- {p.get('name') or PROGRAM_TYPES[p['type']]['en']}, {c['en']}: {p['start']}" + ("" if one_day(p) else f" to {p['end']}") + (f", {p['venue_en']}" if p.get("venue_en") else "") + (f", registration: {p['register']}" if p.get("register") else ""))
    if events_mod.UPCOMING:
        L += ["", "## Upcoming special events"] + [f"- [{e['title']}]({DOM}/{events_mod.url(e)}): {events_mod.when(e)}, {e.get('venue', '')}" for e in events_mod.UPCOMING]
    return "\n".join(L) + "\n"


def build_assets():
    shutil.copy(os.path.join(SRC, "style.css"), os.path.join(OUT, "style.css"))
    data = {"base": BASE, "phone": SITE["phone"], "wa": SITE["whatsapp"], "endpoint": SITE["form_endpoint"],
            "centres": [{"s": c["slug"], "u": url(c), "ta": c["ta"], "en": c["en"], "d": c["district"], "dta": DISTRICT_TA[c["district"]],
                         "k": c["kind"], "wa": wa(c), "al": c.get("aliases", []), "nr": c.get("near_ta", [])} for c in CENTRES],
            "programs": [{"c": p["centre"], "end": p["end"], "t": ptitle(p), "dates": dates_ta(p) if not one_day(p) else dates_ta(p).split(" – ")[0],
                          "b": " / ".join(p.get("batches_ta", [])), "te": ptitle_en(p), "de": dates_en(p), "be": " / ".join(batches_en(p))} for p in LIVE]}
    with open(os.path.join(SRC, "app.js"), encoding="utf-8") as f:
        js = f.read().replace("__DATA__", json.dumps(data, ensure_ascii=False))
    write("app.js", js)
    imgs = os.path.join(SRC, "..", "images")
    if os.path.abspath(imgs) != os.path.join(OUT, "images") and os.path.isdir(imgs):
        shutil.copytree(imgs, os.path.join(OUT, "images"), dirs_exist_ok=True)
    if PREVIEW:
        return
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended"]
    rb = "".join(f"User-agent: {b}\nAllow: /\nDisallow: /search/\n\n" for b in bots)
    write("robots.txt", rb + f"User-agent: *\nAllow: /\nDisallow: /search/\n\nSitemap: {DOM}/sitemap.xml\n")
    write("llms.txt", llms_txt())
    paths = ["", "isha-yoga-centres/", "isha-yoga-7-day-program/", FREE_PATH, "isha-kriya-meditation-tamil/", "surya-kriya/", "privacy/"] + ([QPATH] if QUOTES else []) + [url(c) for c in CENTRES] + events_mod.paths() + ["en/" + p for p in sorted(EN_PATHS)]
    sm = "".join(f"<url><loc>{DOM}/{p}</loc><lastmod>{TODAY_S}</lastmod></url>" for p in paths)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("CNAME", DOM.split("//")[1] + "\n")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_assets()
    fetch_images()
    build_home()
    build_centres_hub()
    build_program()
    build_quotes()
    build_free()
    import extra_pages; extra_pages.build_extra(sys.modules[__name__])
    events_mod.build(sys.modules[__name__])
    import en_pages; en_pages.build(sys.modules[__name__])
    build_search()
    build_404()
    for c in CENTRES:
        build_centre(c)
    print(f"Built {len(CENTRES)} centre pages + 8 other pages into {OUT}; live programs: {len(LIVE)}")
