# -*- coding: utf-8 -*-
"""English version of the site under /en/ (home, centres, 7-day program, free classes, 26 town pages, search).
The Tamil pages stay the main site (x-default); both versions point to each other with hreflang links,
and the header switch (English | தமிழ்) remembers the visitor's choice.
Titles, headings and text use the English keywords in keywords.py (checked by tracker.py on these pages).
Articles (Isha Kriya, Surya Kriya) and the Sadhguru quotes page stay Tamil only."""
import html

E = html.escape
P = "en/"


# ---------------------------------------------------------------- chrome
NAV = [("", "Home"), ("isha-yoga-centres/", "Centres"), ("isha-yoga-7-day-program/", "7-day program"), ("free-yoga-classes/", "Free classes")]


def header(g, active, c=None, alt="/"):
    p = g.phone(c) if c else g.SITE["phone"]
    nav = list(NAV)
    if g.events_mod.OPEN:
        nav.append(("SE", "Special Events"))
    links = "".join(f'<a href="/{g.events_mod.PATH if h == "SE" else P + h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in nav)
    return f"""<body>
<header class="top"><div class="wrap">
<a class="brand" href="/{P}"><b>ISHA YOGA</b><small>— WEST —</small></a>
<nav class="nav" aria-label="Main">{links}</nav>
<form class="hsearch" role="search" action="/{P}search/"><label class="sr" for="hq">Search a town or class</label><input id="hq" name="q" type="search" placeholder="Search your town (e.g. Salem)"><button type="submit">Search</button></form>
<a class="langsw" href="{alt}" data-lang="ta" lang="ta" hreflang="ta">தமிழ்</a>
<a class="callbtn" href="tel:+91{p}">{g.ICON_PHONE}Call</a>
</div></header>
<main>"""


def footer(g, c=None):
    p, w = (g.phone(c), g.wa(c)) if c else (g.SITE["phone"], g.SITE["whatsapp"])
    links = "".join(f'<li><a href="/{P}{g.url(x)}">{x["en"]}</a></li>' for x in g.CENTRES)
    return f"""</main>
<footer><div class="wrap cols">
<div><p class="fh">Isha Yoga West · ஈஷா யோகா மேற்கு மண்டலம்</p>
<p>Isha Yoga classes by Isha Foundation volunteers in Erode, Tiruppur, Karur, Namakkal and Salem districts of Tamil Nadu. Programs designed by Sadhguru; classes are conducted in Tamil.</p>
<p>Call: <a href="tel:+91{p}">{g.fmt_phone(p)}</a> · <a href="https://wa.me/{w}">WhatsApp</a></p>
<p><a href="/{P}free-yoga-classes/">Free yoga classes (Surya Shakti)</a> · <a href="/{g.events_mod.PATH}">Special Events</a> · <a href="/surya-kriya/" lang="ta">Surya Kriya (Tamil)</a> · <a href="/isha-kriya-meditation-tamil/">Isha Kriya meditation (Tamil)</a> · <a href="/sadhguru-quotes-tamil/">Sadhguru quotes in Tamil</a> · <a href="/privacy/">Privacy</a></p>
<p>Isha Foundation: <a href="https://isha.sadhguru.org">isha.sadhguru.org</a></p></div>
<div style="grid-column:span 2"><p class="fh">Centres</p><ul>{links}</ul></div>
</div></footer>
{popup(g, c)}
<nav class="mbar" aria-label="Contact"><a class="c" href="tel:+91{p}">Call</a><a class="w" href="https://wa.me/{w}">WhatsApp</a><a class="i" href="#inq">Enquire</a></nav>
<script src="/app.js?v={g.ASSET_V}" defer></script>
</body>
</html>
"""


def centre_options(g, sel=None):
    out = ['<option value="">Choose your town</option>']
    for d in g.DISTRICT_ORDER:
        out.append(f'<optgroup label="{d} district">')
        for c in g.CENTRES:
            if c["district"] == d:
                out.append(f'<option value="{c["slug"]}"{" selected" if c["slug"] == sel else ""}>{c["en"]}</option>')
        out.append("</optgroup>")
    out.append('<option value="other">Another town</option>')
    return "".join(out)


def inquiry(g, sel=None, title="Have a question? Ask us", box_id="inq"):
    c = g.BY.get(sel)
    # option values stay in Tamil so the volunteers' sheet reads the same for both languages
    return f"""<aside class="inq" id="{box_id}">
<form class="iq" novalidate>
<h3>{title}</h3>
<p class="sub">Leave your name and number. A volunteer {"from " + E(c["en"]) if c else "from your area"} will call you.</p>
<label>Name<input name="name" type="text" autocomplete="name" required></label>
<label>Mobile number<input name="phone" type="tel" inputmode="numeric" autocomplete="tel" required></label>
<label>Town<select name="centre" required>{centre_options(g, sel)}</select></label>
<label>Interested in<select name="interest"><option value="7 நாள் ஈஷா யோகா வகுப்பு">7-day Isha Yoga program</option><option value="இலவச யோகா வகுப்பு">Free yoga class</option><option value="மற்ற வகுப்புகள் / பொதுவான கேள்வி">Other classes / general question</option></select></label>
<label>How did you find us? <span class="opt">(optional)</span><select name="source"><option value="">Choose</option><option value="Google">Google</option><option value="Facebook">Facebook</option><option value="Instagram">Instagram</option><option value="Others">Others</option></select></label>
<button type="submit">Send</button>
<small class="note">Your details are used only to tell you about classes. <a href="/privacy/">Privacy</a></small>
</form>
<div class="ok" role="status"><h3>Thank you! 🙏</h3><p>We have your details. A volunteer will call you soon. To talk now:</p>
<a class="wa" href="https://wa.me/{g.wa(c) if c else g.SITE["whatsapp"]}">Continue on WhatsApp</a></div>
</aside>"""


POP_FAQ = [
    ("Do I need any yoga experience?", "No. The program is for first-timers; men, women, students and seniors can all join."),
    ("How long is each day?", "About two and a half hours in the morning or the evening. Choose the batch that suits your work timings."),
    ("Fees, venue and dates?", "They are announced separately for each town's program. Leave your number and a volunteer from your area will call you with the details."),
]


def popup(g, c=None):
    p, w = (g.phone(c), g.wa(c)) if c else (g.SITE["phone"], g.SITE["whatsapp"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in POP_FAQ)
    return f"""<dialog class="pop" id="pop" aria-labelledby="pop-h">
<button class="pop-x" type="button" aria-label="Close" data-close>×</button>
<div class="pop-grid"><div class="pop-info">
<p class="pop-k">Isha Yoga classes</p>
<h2 id="pop-h">Would you like the details?</h2>
<p>Leave your name and number – a volunteer {"from " + E(c["en"]) if c else "from your town"} will call you with the next class date, timings and fee.</p>
<div class="pop-faq">{faq}</div>
<p class="pop-direct">To talk now: <a href="tel:+91{p}">{g.fmt_phone(p)}</a> · <a href="https://wa.me/{w}">WhatsApp</a></p>
</div>
{inquiry(g, c["slug"] if c else None, "Register your name – free", box_id="pop-inq")}
</div></dialog>"""


def page(g, path, title, desc, schemas, body, active, c=None, og="images/isha-yoga-west-og.jpg", preload=None, noindex=False):
    full = P + path
    alt = "/" + path
    g.write(full + "index.html", g.head(title, desc, full, schemas, noindex=noindex, og_img=og, preload=preload, lang="en") + header(g, active, c, alt) + body + footer(g, c))


# ---------------------------------------------------------------- shared blocks
def program_rows(g, items, list_id, empty_html, show_centre=True):
    rows = []
    for p in items:
        c = g.BY[p["centre"]]
        reg = p.get("register") or f"/{P}{g.url(c)}#inq"
        name = f'{E(g.ptitle_en(p))} · {E(c["en"])}' if show_centre else E(g.ptitle_en(p))
        free = g.PROGRAM_TYPES[p["type"]].get("free")
        fee = p.get("fee") or ""
        fee_s = "Free" if free else (f"Fee ₹{E(fee)}" if fee.replace(",", "").isdigit() else ("" if g.has_ta(fee) else E(fee)))
        bits = [g.dates_en(p)] + ([" / ".join(g.batches_en(p))] if p.get("batches_ta") else []) + ([fee_s] if fee_s else [])
        venue = p.get("venue_en") or p.get("venue_ta")
        bits_v = ""
        if venue:
            v = E(venue)
            if p.get("map"):
                v = f'<a href="{E(p["map"])}">{v}</a>'
            bits_v = f"<br>Venue: {v}"
        img = f'<img class="pimg" src="{p["img"]}" alt="{E(g.ptitle_en(p))} – {E(c["en"])}" loading="lazy" width="96" height="96">' if p.get("img") else ""
        btn = "Register" if p.get("register") else "Enquire"
        rows.append(f'<div class="row{" hasimg" if img else ""}" data-end="{p["end"]}">{img}<span><b>{name}</b><small>{" · ".join(bits)}{bits_v}</small></span><a class="pill o" href="{reg}">{btn}</a></div>')
    return f'<div class="rows" data-list="{list_id}">{"".join(rows)}</div><div class="empty" id="{list_id}"{" hidden" if rows else ""}>{empty_html}</div>'


def town_grid(g, cs):
    out = []
    for d in g.DISTRICT_ORDER:
        items = [c for c in cs if c["district"] == d]
        if not items:
            continue
        lis = "".join(f'<li><a href="/{P}{g.url(c)}"><span>{c["en"]}</span><em class="{"p" if c["kind"] == "permanent" else ""}">{"Permanent centre" if c["kind"] == "permanent" else "Classes"}</em></a></li>' for c in items)
        out.append(f'<h3>{d} district</h3><ul class="towns">{lis}</ul>')
    return "".join(out)


IE_CARDS = """<div class="cards">
<div class="card"><div class="n">7</div><h3>Days</h3><p>A class every morning or evening. Pick the batch that fits your work timings.</p></div>
<div class="card"><div class="n">21′</div><h3>Shambhavi Mahamudra</h3><p>Initiation into Shambhavi Mahamudra Kriya at the end – a 21-minute practice you can do daily at home.</p></div>
<div class="card"><div class="n">த</div><h3>In Tamil</h3><p>Conducted in Tamil by Isha teachers. No yoga experience needed – it is meant for first-timers.</p></div>
</div>"""


def crumbs(g, items):
    return g.crumbs_schema([(n, P + p if p is not None else P) for n, p in items])


# ---------------------------------------------------------------- town pages
def name_en(c):
    return c["en"].replace(" – ", " ")


PTYPE_EN = {"ie": "7-day Isha Yoga program", "sathsang": "Monthly Sathsang"}


def ptype_en(g, t): return PTYPE_EN.get(t) or g.PROGRAM_TYPES[t]["en"]


def hdates_en(g, h): return g.dates_en({"start": h["start"], "end": h["end"]})


def centre_faq(g, c):
    n = name_en(c)
    ps = g.progs_for(c["slug"])
    p_ = g.fmt_phone(g.phone(c))
    held = g.past_held(c)
    ven = g.TF.venues_for(c, g.HIST, g.SATHSANG)
    near = g.TF.nearest_permanent(c, g.CENTRES, 1)
    ie = [p for p in ps if p["type"] == "ie"]
    if ie:
        when = f"The next 7-day Isha Yoga program here is on {g.dates_en(ie[0])}. Call {p_} for details."
    elif held:
        when = f"The last one here was the {ptype_en(g, held[0]['type'])}, {hdates_en(g, held[0])}. Register your name on this page to be called when the next date is announced."
    else:
        when = f"The 7-day program is held in {n} from time to time. Register your name and a volunteer will call you when the next date is announced."
    if c["kind"] == "permanent" and c.get("address_en"):
        where = f"At the centre: {c['address_en']}." + (f" Programs have also been held at {ven[0][1]}." if ven and ven[0][1][:12] not in c["address_en"] else "")
    elif ven:
        where = f"Programs here have been held at {ven[0][1]}. The venue of each program is announced on this page."
    else:
        where = "In a local marriage hall or community hall; the venue of each program is announced on this page."
    if near and c["kind"] != "permanent":
        where += f" The nearest permanent centre is {near[0][1]['en']}, about {near[0][0]} km away."
    li = g.last_ie(c)
    if li:
        fee = f", fee ₹{li['fee']}" if str(li.get("fee", "")).replace(",", "").isdigit() else ""
        timing = f"The program of {hdates_en(g, li)} ran in {' and '.join(g.batches_en({'batches_ta': li['batches_ta']}))} batches{fee}. Timings and fees are announced with each program; you can also call {p_}."
    else:
        timing = f"Usually a morning or an evening batch, about two and a half hours a day. Timings and fees are announced with each program; call {p_} to ask."
    return [
        (f"When is the next Isha Yoga class in {n}?", when),
        (f"Where are Isha Yoga classes held in {n}?", where),
        ("What are the class timings and fees?", timing),
        ("Is there a free yoga class here?", f"Yes – the free Surya Shakti class. Register your name on this page or call {p_} to hear the next date."),
        ("Are the classes in English?", "They are conducted in Tamil. If you need help following in English, tell the volunteer when you register."),
    ]


def local_en(g, c):
    t, perm = name_en(c), c["kind"] == "permanent"
    ven = g.TF.venues_for(c, g.HIST, g.SATHSANG)
    held = g.past_held(c)
    near = g.TF.nearest_permanent(c, g.CENTRES, 3)
    out = []
    if perm:
        own = "Distance to Pallipalayam" in g.EXTRA.get(c["slug"], "")     # page already has its own checked distances
        served = [] if own else g.TF.served_towns(c, g.CENTRES)
        if served:
            rows = "".join(f'<tr><td><a href="/{P}{g.url(x)}">{x["en"]}</a></td><td>about {d} km</td></tr>' for d, x in served)
            out.append(f'<h3>Towns that look to this centre</h3><table class="dist"><tr><th>Town</th><th>Distance</th></tr>{rows}</table>')
        if near and not own:
            out.append("<p>Other permanent centres: " + ", ".join(f'<a href="/{P}{g.url(x)}">{x["en"]}</a> (about {d} km)' for d, x in near[:2]) + ".</p>")
    else:
        rows = "".join(f'<tr><td><a href="/{P}{g.url(x)}">Isha Yoga Center {x["en"]}</a></td><td>about {d} km</td></tr>' for d, x in near)
        out.append(f"<p>{t} is in {c['district']} district. There is no permanent centre building in the town; programs and Sathsangs are held in a local hall, school or auditorium.</p>")
        out.append(f'<table class="dist"><tr><th>Nearest permanent centres</th><th>Approx. distance</th></tr>{rows}</table>')
        ct = g.TF.nearest_class_towns(c, g.CENTRES)
        if ct:
            out.append("<p>Other towns nearby where classes are held: " + ", ".join(f'<a href="/{P}{g.url(x)}">{x["en"]}</a> (about {d} km)' for d, x in ct) + ".</p>")
    if ven:
        kind = {"ie": "7-day program", "sathsang": "Sathsang"}
        out.append("<h3>Venues used so far</h3><ul>" + "".join(f"<li>{E(v[1])} <small>({kind.get(v[2], 'program')})</small></li>" for v in ven[:4]) + "</ul>")
    if held:
        out.append("<h3>Programs held recently</h3><ul>" + "".join(f"<li>{hdates_en(g, h)} – {ptype_en(g, h['type'])}</li>" for h in held[:4]) + "</ul>")
    out.append('<p class="src">Distances are approximate road distances; please confirm the venue before you travel.</p>')
    return "\n".join(out)


def nearby_towns(g, c, k=6):
    """Up to k other towns of the same district, nearest first."""
    rel = [(g.TF.km(c, x) or 999, x) for x in g.CENTRES if x["district"] == c["district"] and x["slug"] != c["slug"]]
    return [x for d, x in sorted(rel, key=lambda t: t[0])[:k]]


def build_centre(g, c):
    en, perm = c["en"], c["kind"] == "permanent"
    t = name_en(c)
    near = g.NEAR_EN.get(c["slug"], [])
    nearest = g.BY.get(c.get("nearest"))
    ps = g.progs_for(c["slug"])
    path = g.url(c)
    p_, w_ = g.phone(c), g.wa(c)
    alts = [a for a in c.get("aliases", []) if a.isascii() and a.lower() != en.lower()]
    also = f" ({', '.join(a.title() for a in alts)})" if alts else ""

    if perm:
        title = f"Isha Yoga Center {t} – Yoga Classes, Free Yoga & Meditation"
        desc = f"Isha Yoga Center {t}: yoga classes, free yoga classes (Surya Shakti) and meditation classes, and the 7-day Isha Yoga program in Tamil. Call {g.fmt_phone(p_)}."
        h1 = f"Isha Yoga Center, {en}"
        sub = f"Yoga classes in {t} · free yoga & meditation classes"
        lead = (f"The permanent Isha Yoga centre for {t}{also}" + (f" and nearby {', '.join(near[:4])}" if near else "") +
                ". The 7-day Isha Yoga program designed by Sadhguru is held here from time to time, in Tamil, along with free yoga and meditation classes.")
        badge = '<span class="badge">Permanent Isha Yoga centre</span>'
    else:
        title = f"Yoga Classes in {t} – Isha Yoga, Free Yoga & Meditation Classes"
        desc = f"Yoga classes in {t}: free yoga classes (Surya Shakti), meditation classes and the 7-day Isha Yoga program in Tamil. Register to hear about the next class."
        h1 = f"Yoga Classes in {t}"
        sub = f"Isha Yoga {t} · free yoga & meditation classes"
        lead = (f"For people in {t}{also}" + (f", {', '.join(near[:4])}" if near else "") +
                ", the 7-day Isha Yoga program is held from time to time in a local hall. Register your name and we will tell you when the next class is announced.")
        badge = '<span class="badge hall">7-day program from time to time</span>'

    if perm and c.get("lat"):
        place = f"""<h2>Centre address and location</h2>
<dl class="facts"><dt>Address</dt><dd>{E(c.get('address_en') or c.get('address_ta', ''))}</dd><dt>Contact number</dt><dd><a href="tel:+91{p_}">{g.fmt_phone(p_)}</a></dd><dt>Timings</dt><dd>Please call before you visit to confirm the time</dd></dl>
<div class="btns"><a class="pill" href="{c['maps']}">Directions on Google Maps</a>{f'<a class="pill ghost" href="{c["own_site"]}">{en} centre website</a>' if c.get('own_site') else ''}</div>
<iframe class="map" style="margin-top:18px" loading="lazy" title="Isha Yoga Center {en} – map" src="https://www.google.com/maps?q={c['lat']},{c['lng']}&amp;z=15&amp;output=embed"></iframe>"""
    elif perm:
        place = f"""<h2>Centre address</h2><div class="empty">The address of Isha Yoga Center {en} will be added soon. For directions, call <a href="tel:+91{p_}">{g.fmt_phone(p_)}</a>.</div>"""
    else:
        place = f"""<h2>Where are the classes held in {t}?</h2>"""

    related = nearby_towns(g, c)
    rel = "".join(f'<li><a href="/{P}{g.url(x)}"><span>{x["en"]}</span><em class="{"p" if x["kind"] == "permanent" else ""}">{"Permanent centre" if x["kind"] == "permanent" else "Classes"}</em></a></li>' for x in related)
    faqs = centre_faq(g, c)
    schemas = [crumbs(g, [("Isha Yoga West", ""), ("Centres", "isha-yoga-centres/"), (en, path)]), g.faq_schema(faqs)]
    if perm:
        lb = {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": f"{g.DOM}/{path}#centre", "name": f"Isha Yoga Center, {en}",
              "url": f"{g.DOM}/{P}{path}", "telephone": "+91" + p_, "parentOrganization": g.ORG, "inLanguage": "en"}
        schemas.insert(0, lb)

    near_html = ""
    if near:
        near_html = f"""<p style="margin-top:28px">Yoga classes near {', '.join(near)}: people from these places come to the programs held here.</p>"""
    extra = g.EXTRA.get(c["slug"], "")
    extra = extra[extra.find('<div class="en"'):] if '<div class="en"' in extra else ""

    body = g.ev_banners(c["slug"]) + f"""
<div class="phead"><img src="/images/adiyogi-hero-960.webp" alt="Adiyogi – Isha Yoga {t}" width="960" height="540" fetchpriority="high"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/{P}">Home</a> › <a href="/{P}isha-yoga-centres/">Centres</a> › {en}</div>
{badge}
<h1>{h1}</h1>
<p class="suben">{sub}</p>
<p class="lead">{lead}</p>
<div class="btns"><a class="pill o" href="#inq">Next class – register your name</a><a class="pill" href="tel:+91{p_}">Call {g.fmt_phone(p_)}</a><a class="pill ghost" href="https://wa.me/{w_}">WhatsApp</a></div>
</div></div></div>

<section class="s"><div class="wrap grid12">
<div>
<h2>Upcoming classes in {t}</h2>
{program_rows(g, ps, "np-" + c["slug"], f"<b>The next class date will be announced soon.</b><br>Register your name with the form on this page – a volunteer will call you when a class is announced here.", show_centre=False)}

<div style="margin-top:44px">{place}</div>
{local_en(g, c)}

<h2 id="free" style="margin-top:44px">Free yoga classes and meditation classes in {t}</h2>
<p>The <b>free Surya Shakti class</b> that volunteers conduct is open to everyone above 7 – ladies, homemakers, working professionals and complete beginners; <b>free yoga classes for ladies</b> are announced here too. <b>Meditation classes</b>: start free with Isha Kriya, a guided meditation by Sadhguru. <a href="/{P}free-yoga-classes/">Free yoga classes in all towns →</a></p>

<h2 style="margin-top:44px">The 7-day Isha Yoga program (Inner Engineering)</h2>
<p>The best known of the Isha yoga courses, designed by Sadhguru, it ends with initiation into <b>Shambhavi Mahamudra Kriya</b>, a meditation practice you continue at home. No yoga experience needed; the fee is announced with each program. <a href="/{P}isha-yoga-7-day-program/">More about the program</a></p>
{near_html}

<h2 style="margin-top:44px">Frequently asked questions</h2>
{g.faq_html(faqs)}
<p class="upd">Updated: <time datetime="{g.TODAY_S}">{g.TODAY.strftime('%-d %B %Y')}</time> · Isha Foundation centre information – contact number {g.fmt_phone(p_)}</p>
{extra}
</div>
{inquiry(g, c["slug"], f"{t} – hear about the next class")}
</div></section>

{f'<section class="s alt"><div class="wrap"><h2>Nearby centres in {c["district"]} district</h2><ul class="towns">{rel}</ul><p><a href="/{P}isha-yoga-centres/">All centres →</a></p></div></section>' if related else ''}
"""
    page(g, path, title, desc, schemas, body, "isha-yoga-centres/", c)


# ---------------------------------------------------------------- main pages
def build_home(g):
    n = len(g.CENTRES)
    title = "Isha Yoga Classes in Erode, Salem, Namakkal, Karur | Isha Yoga West"
    desc = f"Isha Yoga classes near you in {n} towns of Erode, Salem, Namakkal, Karur and Tiruppur districts – the 7-day Isha Yoga program (Inner Engineering), free yoga and meditation classes."
    faqs = [
        ("What is the 7-day Isha Yoga program?", "The Isha Yoga program designed by Sadhguru (Inner Engineering). It runs for 7 days and ends with initiation into Shambhavi Mahamudra Kriya."),
        ("Where is the class nearest to me?", f"Type your town in the search above, or see the list of centres. Classes are held in {n} places from Erode to Salem."),
        ("What language are the classes in?", "The classes listed on this website are conducted in Tamil."),
        ("Do I need yoga experience?", "No. The program is meant for first-timers – beginners are welcome."),
        ("How do I register?", f"Send your name and number with the form on your town's page, or call {g.fmt_phone(g.SITE['phone'])}."),
    ]
    perm_n = sum(1 for c in g.CENTRES if c["kind"] == "permanent")
    site_schema = {"@context": "https://schema.org", "@type": "WebSite", "name": "Isha Yoga West", "url": g.DOM + "/" + P, "inLanguage": "en",
                   "potentialAction": {"@type": "SearchAction", "target": g.DOM + "/" + P + "search/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    body = g.ev_banners() + f"""
<div class="hero">
<picture><source media="(max-width:700px)" srcset="/images/adiyogi-hero-960.webp"><img src="/images/adiyogi-hero-1920.webp" alt="Adiyogi under the morning sky" width="1920" height="1080" fetchpriority="high"></picture>
<div class="wrap"><div class="hero-text">
<h1>Find balance.<br><span>Live with awareness.</span></h1>
<p class="lead">Isha Yoga classes in {n} places from Erode to Salem – near your town, conducted in Tamil by Isha volunteers.</p>
<form class="bigsearch" role="search" action="/{P}search/"><label class="sr" for="mq">Class or town</label><input id="mq" name="q" type="search" placeholder="Search your town (e.g. Salem)"><button type="submit">Search</button></form>
</div></div>
<div class="strip">
<div><p style="margin:0"><b>{n} places</b><span>{perm_n} permanent centres</span></p></div>
<div><p style="margin:0"><b>Classes in Tamil</b><span>Simple explanations</span></p></div>
<div><p style="margin:0"><b>Morning · evening</b><span>To suit your work</span></p></div>
<div><p style="margin:0"><b>Volunteers</b><span>To guide you</span></p></div>
</div>
</div>

<section class="s"><div class="wrap grid12">
<div>
<h2>Upcoming classes</h2>
{program_rows(g, g.LIVE, "np-all", "<b>New class dates will be announced soon.</b><br>Choose your town and register your name – we will call you when a class is announced in your area.")}
<h2 style="margin-top:48px">Isha Yoga classes – who are they for?</h2>
<p><b>Free yoga classes:</b> free Surya Shakti yoga classes are held in all {n} towns – <a href="/{P}free-yoga-classes/">free yoga classes →</a></p>
<p>Yoga and meditation classes for ladies, students, working professionals and seniors – for everyone, including beginners. Early morning and evening batches. The 7-day program is a paid course; the fee is announced with each program.</p>
<h2 style="margin-top:48px">The 7-day Isha Yoga program</h2>
<p>The Isha Yoga program designed by Sadhguru (Inner Engineering) – tools to live with more calm and clarity, ending with initiation into Shambhavi Mahamudra Kriya. <a href="/{P}isha-yoga-7-day-program/">Learn more</a></p>
{IE_CARDS}
</div>
{inquiry(g)}
</div></section>

<section class="s alt"><div class="wrap">
<h2>The Isha Yoga centre nearest to you</h2>
<p>"Permanent centre" means the town has its own Isha Yoga centre building. In the other towns the 7-day program is held from time to time in a local hall.</p>
{town_grid(g, g.CENTRES)}
</div></section>

<section class="s"><div class="wrap" style="max-width:820px">
<h2>Frequently asked questions</h2>
{g.faq_html(faqs)}
<h2 style="margin-top:40px">Isha Yoga classes in Erode, Salem, Namakkal, Karur and Tiruppur districts</h2>
<p>Isha Yoga West lists the Isha Yoga centres in western Tamil Nadu and the yoga classes they hold – the 7-day Isha Yoga program (Inner Engineering, in Tamil) with Shambhavi Mahamudra Kriya, free Surya Shakti yoga classes and meditation classes. Looking for yoga classes near me? Search for your town above to find the nearest Isha Yoga center and the next program. Isha Yoga is a program of Isha Foundation, founded by Sadhguru.</p>
</div></section>
"""
    page(g, "", title, desc, [site_schema, g.faq_schema(faqs)], body, "", preload="images/adiyogi-hero-1920.webp")


def build_centres(g):
    path = "isha-yoga-centres/"
    title = "Isha Yoga Centers in Erode, Salem, Namakkal, Karur & Tiruppur | Isha Yoga West"
    desc = f"All {len(g.CENTRES)} Isha Yoga centres and class venues in western Tamil Nadu – find the Isha Yoga center near you and its next yoga class."
    body = f"""
<div class="phead"><img src="/images/adiyogi-hero-960.webp" alt="Adiyogi – Isha Yoga centres" width="960" height="540" fetchpriority="high"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/{P}">Home</a> › Centres</div>
<h1>Isha Yoga centres</h1>
<p class="lead">{len(g.CENTRES)} places in Erode, Tiruppur, Karur, Namakkal and Salem districts – permanent Isha Yoga centres and towns where classes are held from time to time. Choose the yoga centre nearest to you to see its next class.</p>
</div></div></div>
<section class="s"><div class="wrap grid12"><div><h2>Isha Yoga centres by district</h2>{town_grid(g, g.CENTRES)}
<h2 style="margin-top:30px">Isha Yoga centres in western Tamil Nadu</h2><p>Find the Isha Yoga center (Isha Foundation centre) near you: permanent centres in Erode, Salem, Namakkal, Gobichettipalayam, Sathyamangalam, Velayuthampalayam, Kunjandiyur and Pallipalayam, and Isha Yoga programs held in local halls in the other towns above. Isha Yoga classes near me, Isha Yoga programs near me – choose your town.</p>
</div>{inquiry(g)}</div></section>"""
    page(g, path, title, desc, [crumbs(g, [("Isha Yoga West", ""), ("Centres", path)])], body, path)


def build_program(g):
    path = "isha-yoga-7-day-program/"
    title = "Isha Yoga 7 Days Program (Inner Engineering) – Shambhavi Mahamudra, in Tamil"
    desc = "The Isha Yoga 7 days program (Inner Engineering) in person, in Tamil, with Shambhavi Mahamudra Kriya – next dates in Erode, Salem, Namakkal and Karur."
    faqs = [
        ("Is the Isha Yoga program the same as Inner Engineering?", "Yes. The program designed by Sadhguru is called the Isha Yoga program in Tamil and Inner Engineering in English."),
        ("Is Shambhavi Mahamudra part of Inner Engineering?", "Yes. Initiation into Shambhavi Mahamudra Kriya is given at the end of the program – a 21-minute practice you then do daily at home."),
        ("How long is the class each day?", "Usually about two and a half hours, in the morning or the evening. The exact timing of each program is announced on that town's page."),
        ("Do I need to attend all 7 days?", "Yes. To receive initiation you need to attend all 7 days fully."),
        ("What is the fee (cost) of the Isha Yoga 7 days program?", "The course fee is announced with each program. You can ask for the details on your town's page."),
        ("Is it held in person (offline) near me?", "Yes – these are in-person programs held in Tamil in Erode, Salem, Namakkal, Karur and Tiruppur districts. Choose your town below."),
    ]
    course = {"@context": "https://schema.org", "@type": "Course", "name": "Isha Yoga 7-day program (Inner Engineering)",
              "description": "7-day Isha Yoga program designed by Sadhguru, with initiation into Shambhavi Mahamudra Kriya, conducted in Tamil.", "inLanguage": "ta", "provider": g.ORG}
    body = f"""
<div class="phead"><img src="/images/dhyanalinga-960.webp" alt="Dhyanalinga – the 7-day Isha Yoga program" width="960" height="540"><div class="wrap"><div class="hero-text">
<div class="crumbs"><a href="/{P}">Home</a> › 7-day program</div>
<h1>The Isha Yoga 7 days program</h1>
<p class="suben">Inner Engineering in person · Shambhavi Mahamudra Kriya</p>
<p class="lead">The Isha Yoga program designed by Sadhguru (Inner Engineering), with initiation into Shambhavi Mahamudra Kriya – in Tamil, near your town.</p>
<div class="btns"><a class="pill o" href="#dates">Next program dates</a><a class="pill ghost" href="#inq">Enquire</a></div>
</div></div></div>
<section class="s"><div class="wrap grid12"><div>
<h2>Who is this program for?</h2>
<p>For anyone who wants to live calmly and joyfully, free of stress, anger, sleeplessness and distraction. No yoga experience is needed – Isha Yoga programs for beginners as well as those who already practise.</p>
{IE_CARDS}
<h2 style="margin-top:44px">What happens in the 7 days?</h2>
<ul>
<li>Explanations that look at the basic questions of life from a new angle</li>
<li>Simple practices that keep the body and mind in balance</li>
<li>At the end, initiation into Shambhavi Mahamudra Kriya – to continue at home</li>
</ul>
<h2 style="margin-top:44px">Isha Yoga benefits and Shambhavi Mahamudra benefits</h2>
<p>People who take the Inner Engineering course often speak of more calm, better sleep, clearer focus and more energy through the day. For Isha's own description of the benefits of Shambhavi Mahamudra, see <a href="https://isha.sadhguru.org">isha.sadhguru.org</a>. The program is not a medical treatment; if you have a health condition, mention it when you register.</p>
<h2 id="dates" style="margin-top:44px">Next program dates</h2>
{program_rows(g, [p for p in g.LIVE if p["type"] == "ie"], "np-prog", "<b>New dates coming soon.</b> Choose your town below or register your name with the form.")}
<h2 style="margin-top:44px">Inner Engineering near me – choose your town</h2>
{town_grid(g, g.CENTRES)}
<h2 style="margin-top:44px">Frequently asked questions</h2>
{g.faq_html(faqs)}
<p>Program and course fees (the Isha Yoga course cost) are announced with each program's dates. Reviews from participants are on each centre's Google Maps listing.</p>
</div>{inquiry(g)}</div></section>"""
    page(g, path, title, desc, [course, g.faq_schema(faqs), crumbs(g, [("Isha Yoga West", ""), ("7-day program", path)])], body, path)


def build_free(g):
    path = "free-yoga-classes/"
    n = len(g.CENTRES)
    title = "Free Yoga Classes Near Me – Surya Shakti by Isha | Erode, Salem, Namakkal"
    desc = f"Free yoga classes near you in {n} towns: Surya Shakti by Isha Foundation, for ladies, beginners and seniors above 7 years, plus free meditation (Isha Kriya)."
    frees = [p for p in g.LIVE if g.PROGRAM_TYPES[p["type"]].get("free")]
    faqs = [
        ("What is Isha's free yoga class?", f"Surya Shakti – an Isha Hatha Yoga practice that strengthens the body by aligning it with the sun's cycle. Isha volunteers conduct it free of cost in all {n} towns of the West zone."),
        ("Are Surya Shakti and Surya Kriya the same?", "No. The free class teaches Surya Shakti – mainly a practice for physical strength. Surya Kriya is a separate 21-step practice with a stronger spiritual focus, taught in Isha Hatha Yoga programs."),
        ("Who can join? Is there an age limit?", "Everyone above 7 years can join. No yoga experience is needed – it suits beginners and seniors."),
        ("Who should not join?", "As per Isha Foundation's guidance, pregnant women, people with a hernia, and those who had major surgery in the last 6 months should not join. If you have any other health condition, tell the volunteer before the class."),
        ("How should I come to the class?", "Come on an empty stomach – 4 hours after a meal. Wear loose clothes; bring a yoga mat or a bedsheet. Arrive 10 minutes before the class starts."),
        ("Are there free yoga classes only for ladies?", "Women are welcome in every class. If a separate batch for ladies is held, it is announced on your town's page; you can ask the volunteer."),
        ("Are there free meditation classes?", "Isha Kriya, a simple guided meditation by Sadhguru, is free. For a deeper meditation practice, Shambhavi Mahamudra Kriya is taught in the 7-day Isha Yoga program."),
    ]
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/{P}">Home</a> › Free yoga classes</div>
<h1 style="font-size:clamp(28px,4vw,42px)">Free yoga classes – Surya Shakti</h1>
<p class="suben" style="color:var(--muted)">Free yoga classes near you · Isha free yoga sessions · Erode, Salem, Namakkal, Karur, Tiruppur</p>
<p class="lead">From Erode to Salem, Isha volunteers conduct free yoga classes in {n} towns – <b>Surya Shakti</b>, an Isha Hatha Yoga practice that strengthens the body by aligning it with the sun. No fee; for everyone above 7 years.</p>
<h2 style="margin-top:36px">Upcoming free classes</h2>
{program_rows(g, frees, "np-free", "<b>The next free class dates are coming soon.</b> Choose your town below and register your name – a volunteer will call you.")}
<h2 style="margin-top:44px">Benefits of Surya Shakti yoga</h2>
<ul><li>Strengthens the heart and builds stamina</li><li>More energy through the day</li><li>Better digestion</li><li>Helps balance the hormonal system</li><li>Loosens the joints</li><li>A clearer, more alert mind</li></ul>
<h2 style="margin-top:44px">Free yoga classes for ladies, beginners and seniors</h2>
<p>The free Surya Shakti class is open to women and men, first-timers and seniors – free yoga classes for women and free yoga classes for beginners, in Tamil, across Tamil Nadu's western districts. Morning or evening batches are announced for each town.</p>
<h2 style="margin-top:44px">Free meditation classes</h2>
<p>Isha Kriya is a free guided meditation by Sadhguru – a simple way to start. Isha Yoga free meditation can be learnt with the help of local volunteers; for a deeper practice, join the <a href="/{P}isha-yoga-7-day-program/">7-day Isha Yoga program</a>. Read about <a href="/isha-kriya-meditation-tamil/">Isha Kriya (in Tamil)</a> and how <a href="/surya-kriya/">Surya Kriya differs from Surya Shakti (in Tamil)</a>.</p>
<h2 style="margin-top:44px">Free yoga classes in your town</h2>
{town_grid(g, g.CENTRES)}
<h2 style="margin-top:44px">Frequently asked questions</h2>
{g.faq_html(faqs)}
<h2 style="margin-top:44px">Sources</h2><ul class="src"><li><a href="https://isha.sadhguru.org/yoga-meditation/in/ta/surya-shakti" rel="noopener">Surya Shakti – Isha Foundation (Tamil)</a></li><li><a href="https://isha.sadhguru.org/in/en/wisdom/article/classical-yoga-surya-kriya-and-surya-shakti" rel="noopener">Classical Yoga: Surya Kriya and Surya Shakti – Isha Foundation</a></li></ul>
</div>{inquiry(g, None, "Next free class – register your name")}</div></section>"""
    page(g, path, title, desc, [g.faq_schema(faqs), crumbs(g, [("Isha Yoga West", ""), ("Free yoga classes", path)])], body, path)


def build_search(g):
    body = f"""<section class="s"><div class="wrap" style="max-width:880px">
<div class="crumbs"><a href="/{P}">Home</a> › Search</div>
<h1 style="font-size:clamp(28px,4vw,40px)">Find a class</h1>
<form class="bigsearch" role="search" action="/{P}search/"><label class="sr" for="sq">Class or town</label><input id="sq" name="q" type="search" placeholder="Your town (e.g. Salem)"><button type="submit">Search</button></form>
<div id="results" style="margin-top:24px"></div>
</div></section>"""
    g.write(P + "search/index.html", g.head("Search – Isha Yoga West", "Search Isha Yoga classes by town.", P + "search/", noindex=True, lang="en") + header(g, "", None, "/search/") + body + footer(g))


def build(g):
    build_home(g)
    build_centres(g)
    build_program(g)
    build_free(g)
    build_search(g)
    for c in g.CENTRES:
        build_centre(g, c)


def paths(g):
    return [P + p for p in sorted(g.EN_PATHS)]
