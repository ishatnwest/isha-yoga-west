# -*- coding: utf-8 -*-
"""Special events (English only): /special-events/ and one page per event.

Admins create events in the volunteer app (Apps Script). The app keeps them in the sheet's "Events" tab and serves the public
part as JSON at  <form_endpoint>?api=events . Registrations never leave the sheet.

  python3 _source/events.py      – fetch(): saves _source/events.json and copies event images to images/events/ (run by GitHub Actions)
  gen.py                          – build(): writes the pages, the home-page banner and the town-page banner
"""
import en_pages as _en
import base64, datetime, html, io, json, os, re, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
JSON_PATH = os.path.join(HERE, "events.json")
IMG_DIR = os.path.join(ROOT, "images", "events")
PATH = "special-events/"
E = html.escape


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "isha-yoga-west-build"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch():
    sys.path.insert(0, HERE)
    from data import SITE
    ep = SITE.get("form_endpoint", "")
    if not ep:
        print("No form_endpoint – special events unchanged."); return
    try:
        data = _get(ep + "?api=events")
    except Exception as ex:                         # the site still builds from the last events.json
        print("WARNING – could not read special events:", ex); return
    evs = data.get("events")
    if not isinstance(evs, list):
        print("WARNING – unexpected special events reply:", str(data)[:200]); return
    os.makedirs(IMG_DIR, exist_ok=True)
    for ev in evs:
        img = ev.get("image") or ""
        if img.startswith("drive:"):
            dest = os.path.join(IMG_DIR, f"{ev['slug']}-{img[6:14]}.jpg")
            if not os.path.exists(dest):
                try:
                    r = _get(ep + "?api=img&id=" + urllib.parse.quote(img[6:]))
                    raw = base64.b64decode(r["data"])
                    from PIL import Image
                    im = Image.open(io.BytesIO(raw)).convert("RGB")
                    im.thumbnail((1600, 1600))
                    im.save(dest, "JPEG", quality=85, optimize=True)
                except Exception as ex:
                    print("WARNING – event image not loaded:", ev.get("slug"), ex); dest = None
            ev["image"] = "/images/events/" + os.path.basename(dest) if dest else ""
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(evs, f, ensure_ascii=False, indent=1)
    print(f"Special events: {len(evs)}")


def load():
    try:
        evs = json.load(open(JSON_PATH, encoding="utf-8"))
    except (OSError, ValueError):
        return []
    today = datetime.date.today().isoformat()
    out = []
    for ev in evs:
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", ev.get("date", "")) or not re.match(r"^[a-z0-9-]+$", ev.get("slug", "")):
            continue
        st = ev.get("state", "open")
        if st == "hidden":
            continue
        if ev["date"] < today:
            st = "past"
        elif st == "open" and ev.get("closes") and ev["closes"] < today:
            st = "closed"
        ev["state"] = st
        out.append(ev)
    out.sort(key=lambda e: e["date"])
    return out


EVENTS = load()
UPCOMING = [e for e in EVENTS if e["state"] != "past"]
OPEN = [e for e in UPCOMING if e["state"] == "open"]
PAST = sorted([e for e in EVENTS if e["state"] == "past"], key=lambda e: e["date"], reverse=True)


def url(ev): return f"{PATH}{ev['slug']}/"


def ampm(t):
    m = re.match(r"^(\d{1,2}):(\d{2})$", t or "")
    if not m:
        return t or ""
    h = int(m.group(1)); ap = "PM" if h >= 12 else "AM"; h = h % 12 or 12
    return f"{h}:{m.group(2)} {ap}"


def when(ev, long=True):
    d = datetime.date.fromisoformat(ev["date"])
    day = d.strftime("%A, %-d %B %Y") if long else d.strftime("%a, %-d %b %Y")
    t = ampm(ev.get("start"))
    if ev.get("end"):
        t += " – " + ampm(ev["end"])
    return f"{day} · {t}" if t else day


STATE_TXT = {"open": "Registration open", "closed": "Registration closed", "full": "Registration full", "past": "Event concluded"}


def centre_slug(town, centres):
    for c in centres:
        if town and town in (f"{c['ta']} ({c['en']})", c["slug"], c["en"]):
            return c["slug"]
    return None


def img_size(path):
    try:
        from PIL import Image
        return Image.open(os.path.join(ROOT, path.lstrip("/"))).size
    except Exception:
        return (1200, 1200)


def _img(ev, cls="", eager=False):
    if not ev.get("image"):
        return ""
    w, h = img_size(ev["image"])
    return f'<img class="{cls}" src="{E(ev["image"])}" alt="{E(ev["title"])} – poster" width="{w}" height="{h}"{"" if eager else " loading=lazy"}>'


def banner(ev):
    """Highlighted strip at the top of the home page / town page while registration is open."""
    return f"""<section class="evbar" aria-label="Special event"><div class="wrap"><a href="/{url(ev)}">
{_img(ev, "evthumb", eager=True)}<span class="evbar-t"><small>சிறப்பு நிகழ்ச்சி · Special event · {E(when(ev, long=False))}</small><b lang="en">{E(ev["title"])}</b></span>
<span class="pill o">Register →</span></a></div></section>"""


def card(ev):
    btn = "Register" if ev["state"] == "open" else "Details"
    return f"""<a class="evcard" href="/{url(ev)}" lang="en">{_img(ev)}<div>
<span class="evtag {ev['state']}">{STATE_TXT[ev['state']]}</span>
<h3>{E(ev["title"])}</h3>
<p class="evwhen">{E(when(ev))}<br>{E(ev.get("venue", ""))}</p>
<p>{E(ev.get("summary", ""))}</p>
<span class="pill {'o' if ev['state'] == 'open' else 'ghost'}">{btn}</span></div></a>"""


def _field(q):
    name = "f_" + q["k"]
    req = " required" if q.get("req") else ""
    star = ' <span class="req">*</span>' if q.get("req") else ' <span class="opt">(optional)</span>'
    lab = f'{E(q["label"])}{star}'
    t = q["type"]
    if t == "select":
        opts = "".join(f"<option>{E(o)}</option>" for o in q.get("opts", []))
        ctl = f'<select name="{name}"{req}><option value="">Choose…</option>{opts}</select>'
    elif t == "yesno":
        ctl = f'<select name="{name}"{req}><option value="">Choose…</option><option>Yes</option><option>No</option></select>'
    elif t == "textarea":
        ctl = f'<textarea name="{name}" rows="3"{req}></textarea>'
    else:
        typ = {"tel": "tel", "email": "email", "url": "url", "number": "number"}.get(t, "text")
        extra = {"tel": ' inputmode="numeric" autocomplete="tel"', "email": ' autocomplete="email"', "number": ' min="0" max="20" inputmode="numeric"',
                 "url": ' inputmode="url" placeholder="https://"'}.get(t, "")
        if q["k"] == "first_name": extra = ' autocomplete="given-name"'
        if q["k"] == "last_name": extra = ' autocomplete="family-name"'
        ctl = f'<input name="{name}" type="{typ}"{extra}{req}>'
    return f'<label data-k="{E(q["k"])}"><span class="lt">{lab}</span>{ctl}</label>'


def reg_form(ev, g):
    fields = ev.get("form", [])
    keys = [q["k"] for q in fields]
    parts, i = [], 0
    while i < len(fields):                                  # first + last name side by side
        q = fields[i]
        if q["k"] == "first_name" and i + 1 < len(fields) and fields[i + 1]["k"] == "last_name":
            parts.append(f'<div class="two">{_field(q)}{_field(fields[i + 1])}</div>'); i += 2; continue
        parts.append(_field(q)); i += 1
    wa_msg = urllib.parse.quote(f"Namaskaram. I have registered for {ev['title']}.")
    closed_txt = {"closed": "Registration for this event is closed.", "full": "Registration is full for this event."}
    shut = ev["state"] != "open"
    return f"""<aside class="inq evbox" id="register" lang="en">
<form class="evf" data-event="{E(ev['id'])}" data-title="{E(ev['title'])}" novalidate{' hidden' if shut else ''}>
<h3>Register</h3>
<p class="sub">Free registration. Fields marked * are required.</p>
<label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
{"".join(parts)}
<button type="submit">Register</button>
<p class="everr" role="alert" hidden></p>
<small class="note">Your details are used only to organise this event. <a href="/privacy/">Privacy</a></small>
</form>
<div class="ok" role="status"><h3>Thank you! 🙏</h3><p class="okt">Your registration is received. {"A confirmation email is on its way." if "email" in [q["type"] for q in fields] else ""}</p>
<a class="wa" href="https://wa.me/{g.SITE['whatsapp']}?text={wa_msg}">Questions? WhatsApp us</a></div>
<div class="evshut"{'' if shut else ' hidden'}><h3>Registration closed</h3><p class="evshut-t">{closed_txt.get(ev['state'], 'Registration for this event is closed.')}</p>
<p>For details, call <a href="tel:+91{g.SITE['phone']}">{g.fmt_phone(g.SITE['phone'])}</a> or <a href="https://wa.me/{g.SITE['whatsapp']}">WhatsApp</a>.</p></div>
</aside>"""


def interest_form():
    return """<aside class="inq evbox" id="future" lang="en">
<form class="fif" novalidate>
<h3>Hear about future special events</h3>
<p class="sub">Leave your details and we will let you know when the next special event is announced.</p>
<label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
<label><span class="lt">Name <span class="req">*</span></span><input name="name" autocomplete="name" required></label>
<label><span class="lt">Mobile number <span class="req">*</span></span><input name="phone" type="tel" inputmode="numeric" autocomplete="tel" required></label>
<label><span class="lt">Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email"></label>
<label><span class="lt">City / District <span class="opt">(optional)</span></span><input name="city"></label>
<button type="submit">Keep me informed</button>
<p class="everr" role="alert" hidden></p>
<small class="note">Used only to tell you about Isha events in this region. <a href="/privacy/">Privacy</a></small>
</form>
<div class="ok" role="status"><h3>Thank you! 🙏</h3><p>We will let you know about the next special event.</p></div>
</aside>"""


def _paras(text):
    ps = [p.strip() for p in re.split(r"\n\s*\n", text or "") if p.strip()]
    return "".join("<p>" + E(p).replace("\n", "<br>") + "</p>" for p in ps)


def event_schema(ev, g):
    d = {"@context": "https://schema.org", "@type": "Event", "name": ev["title"], "description": ev.get("summary") or ev["title"],
         "startDate": f"{ev['date']}T{ev.get('start') or '00:00'}:00+05:30",
         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
         "location": {"@type": "Place", "name": (ev.get("venue") or "").split(",")[0] or "Isha Yoga West",
                      "address": {"@type": "PostalAddress", "streetAddress": ev.get("venue", ""), "addressRegion": "Tamil Nadu", "addressCountry": "IN"}},
         "organizer": {"@type": "Organization", "name": "Isha Yoga West (Isha Foundation volunteers)", "url": g.DOM + "/"},
         "url": f"{g.DOM}/{url(ev)}", "inLanguage": "en"}
    if ev.get("end"):
        d["endDate"] = f"{ev['date']}T{ev['end']}:00+05:30"
    if ev.get("image"):
        d["image"] = [g.DOM + ev["image"]]
    return d


def build_event(ev, g):
    path = url(ev)
    title = f"{ev['title']} – {datetime.date.fromisoformat(ev['date']).strftime('%-d %b %Y')} | Isha Yoga West"
    desc = (ev.get("summary") or ev["title"])[:155]
    crumbs = g.crumbs_schema([("Home", "en/"), ("Special Events", PATH), (ev["title"], path)])
    og = ev["image"].lstrip("/") if ev.get("image") else "images/isha-yoga-west-og.jpg"
    past = ev["state"] == "past"
    mp = f' · <a href="{E(ev["map"])}" target="_blank" rel="noopener">Map</a>' if ev.get("map") else ""
    share = urllib.parse.quote(f"{ev['title']} – {when(ev)}. Register: {g.DOM}/{path}")
    notes = f'<div class="evnote"><b>Please note:</b> {E(ev["notes"])}</div>' if ev.get("notes") else ""
    top = ('<div class="evpast">This event has concluded. Thank you to everyone who took part. '
           f'See <a href="/{PATH}">upcoming special events</a>.</div>') if past else ""
    side = interest_form() if past else reg_form(ev, g)
    body = f"""
<section class="evhero" lang="en"><div class="wrap evhero-g">
<div>
<div class="crumbs"><a href="/en/">Home</a> › <a href="/{PATH}">Special Events</a> › {E(ev['title'])}</div>
<span class="badge">Special event</span> <span class="evtag {ev['state']}">{STATE_TXT[ev['state']]}</span>
<h1>{E(ev['title'])}</h1>
<p class="lead">{E(ev.get('summary', ''))}</p>
<ul class="evfacts">
<li><b>When</b>{E(when(ev))}</li>
<li><b>Where</b>{E(ev.get('venue', ''))}{mp}</li>
</ul>
{'' if past or ev['state'] != 'open' else '<div class="btns"><a class="pill o" href="#register">Register now</a></div>'}
</div>
<div>{_img(ev, "evposter", eager=True)}</div>
</div></section>
<section class="s"><div class="wrap grid12" lang="en">
<div class="evbody">
{top}
<h2>About the event</h2>
{_paras(ev.get('description'))}
{notes}
<h2>Date, time and venue</h2>
<p>{E(when(ev))}<br>{E(ev.get('venue', ''))}{mp}</p>
<p class="evshare">Share this event: <a href="https://wa.me/?text={share}">WhatsApp</a></p>
<p>Questions: call <a href="tel:+91{g.SITE['phone']}">{g.fmt_phone(g.SITE['phone'])}</a> or <a href="https://wa.me/{g.SITE['whatsapp']}">WhatsApp</a>. Organised by Isha Foundation volunteers of the Tamil Nadu West region.</p>
<p><a href="/{PATH}">← All special events</a></p>
</div>
{side}
</div></section>
"""
    g.write(path + "index.html", g.head(title, desc, path, [event_schema(ev, g), crumbs], og_img=og, lang="en") + _en.header(g, "SE", None, "/") + body + _en.footer(g))


def build_hub(g):
    title = "Special Events – Isha Yoga West, Tamil Nadu"
    desc = "Special events by Isha Foundation volunteers, open to people from all over Tamil Nadu – dates, venues and free registration."
    crumbs = g.crumbs_schema([("Home", "en/"), ("Special Events", PATH)])
    if UPCOMING:
        up = '<div class="evcards">' + "".join(card(e) for e in UPCOMING) + "</div>"
    else:
        up = ('<div class="empty"><b>There are no special events open right now.</b><br>'
              'Leave your details below and we will tell you when the next one is announced. Regular Isha Yoga classes are listed on the '
              '<a href="/en/">home page</a>.</div>')
    past = ""
    if PAST:
        past = '<h2 style="margin-top:48px">Past events</h2><ul class="evpastlist">' + "".join(
            f'<li><a href="/{url(e)}">{E(e["title"])}</a><small>{E(when(e, long=False))} · {E(e.get("venue", "").split(",")[0])}</small></li>' for e in PAST) + "</ul>"
    schemas = [crumbs] + [event_schema(e, g) for e in UPCOMING]
    body = f"""
<section class="s" lang="en"><div class="wrap grid12">
<div>
<div class="crumbs"><a href="/en/">Home</a> › Special Events</div>
<h1>Special Events</h1>
<p class="lead">Meet-ups, gatherings and one-day events organised by Isha Foundation volunteers, open to people from all over Tamil Nadu.</p>
<h2>{'Upcoming' if UPCOMING else 'Upcoming events'}</h2>
{up}
{past}
</div>
{interest_form()}
</div></section>
"""
    g.write(PATH + "index.html", g.head(title, desc, PATH, schemas, lang="en") + _en.header(g, "SE", None, "/") + body + _en.footer(g))


# old event addresses that were shared before an event was re-created: old slug -> current slug
REDIRECTS = {
    "content-creators-connect-salem-linga-bhairavi": "content-creator-connect-salem-linga-bhairavi",   # 24 Dec version, replaced by the 23 Dec event
}


def build_redirect(old, new, g):
    to = f"/{PATH}{new}/"
    g.write(f"{PATH}{old}/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Moved – Isha Yoga West</title>
<meta name="robots" content="noindex,follow"><link rel="canonical" href="{g.DOM}{to}">
<meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to}" + location.search + location.hash)</script></head>
<body><p>This event page has moved: <a href="{to}">{g.DOM}{to}</a></p></body></html>
""")


def build(g):
    build_hub(g)
    for ev in EVENTS:
        build_event(ev, g)
    live = {e["slug"] for e in EVENTS}
    for old, new in REDIRECTS.items():
        if old not in live:
            build_redirect(old, new, g)


def paths():
    return [PATH] + [url(e) for e in EVENTS]


if __name__ == "__main__":
    fetch()
