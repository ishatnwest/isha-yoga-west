# -*- coding: utf-8 -*-
"""Keyword tracker source.
Every keyword below was returned by Google search suggestions (India, Nov 2026) unless marked "pattern".
"pattern" = no Google suggestion found for that town (low search volume) – kept so the page still covers it.
Run  python3 _source/tracker.py  after a build: it checks each keyword against its page and writes keyword-tracker.xlsx / .csv
"""

# Words that are NOT counted when checking if a keyword is used on a page
STOP = {"in", "near", "me", "the", "a", "at", "best", "with", "my", "for", "of", "to", "tamil", "nadu", "classes", "class",
        "எனக்கு", "அருகில்", "அருகிலுள்ள"}

# town slug -> observed suggestions (EN/TA). Competitor brand names are listed separately and not targeted.
TOWN = {
    "erode": ["yoga classes in erode", "yoga classes erode", "erode yoga class", "yoga classes in erode for ladies", "yoga classes in erode for ladies with fees",
              "best yoga class in erode", "best yoga classes in erode", "yoga classes near erode tamil nadu", "yoga classes near me erode", "yoga classes in erode near me",
              "yoga classes in thindal erode", "yoga center erode", "yoga centre in erode", "yoga centres in erode", "erode yoga centre", "erode yoga center",
              "best yoga centre in erode", "erode best yoga centre", "erode yoga", "yoga in erode", "meditation classes in erode", "meditation centre in erode",
              "erode meditation centre", "isha yoga erode", "erode isha yoga", "isha yoga center erode", "isha yoga centre erode", "isha erode", "isha foundation erode",
              "isha yoga information center erode", "erode isha time", "free yoga classes in erode", "ஈஷா யோகா ஈரோடு", "ஈரோடு யோகா வகுப்பு",
              "yoga class for kids in erode", "pregnancy yoga classes in erode", "aerial yoga erode", "yoga studio erode"],
    "perundurai": ["yoga classes in perundurai", "yoga class perundurai", "perundurai yoga centre", "isha yoga perundurai|pattern", "பெருந்துறை யோகா வகுப்பு|pattern"],
    "bhavani": ["yoga classes in bhavani", "yoga class in bhavani", "isha yoga bhavani", "isha bhavani", "bhavani yoga", "பவானி யோகா வகுப்பு|pattern"],
    "sathyamangalam": ["yoga classes in sathyamangalam", "yoga class in sathyamangalam", "sathyamangalam yoga centre", "isha sathy", "isha yoga sathyamangalam|pattern", "சத்தியமங்கலம் யோகா வகுப்பு|pattern"],
    "gobichettipalayam": ["isha yoga center gobichettipalayam", "isha yoga gobichettipalayam", "isha gobichettipalayam", "gobichettipalayam isha foundation", "isha gobi",
                          "yoga classes in gobichettipalayam", "yoga class in gobichettipalayam", "yoga gobi", "isha yoga center gobichettipalayam reviews", "isha yoga center gobichettipalayam photos",
                          "ஈஷா யோகா கோபி|pattern"],
    "anthiyur": ["yoga classes in anthiyur", "isha yoga anthiyur|pattern", "அந்தியூர் யோகா வகுப்பு|pattern"],
    "kodumudi": ["yoga classes in kodumudi|pattern", "isha yoga kodumudi|pattern", "கொடுமுடி யோகா வகுப்பு|pattern"],
    "vellakoil": ["yoga classes in vellakoil", "isha yoga vellakoil|pattern", "வெள்ளகோவில் யோகா வகுப்பு|pattern"],
    "kangeyam": ["yoga classes in kangayam", "isha yoga kangeyam|pattern", "காங்கேயம் யோகா வகுப்பு|pattern"],
    "karur": ["yoga classes in karur", "yoga classes karur", "karur yoga class", "yoga classes karur for ladies", "yoga classes near me karur", "yoga classes near karur tamil nadu",
              "yoga classes in gandhigramam karur", "yoga center in karur", "yoga centre in karur", "karur yoga centre", "karur best yoga centre", "yoga in karur", "karur yoga",
              "meditation classes in karur", "meditation centre in karur", "karur meditation centre", "isha yoga karur", "isha yoga center karur", "isha karur", "isha foundation karur",
              "isha time karur", "ஈஷா யோகா கரூர்|pattern", "aerial yoga karur"],
    "velayuthampalayam": ["isha yoga center velayuthampalayam", "isha yoga pugalur|pattern", "yoga classes in velayuthampalayam|pattern", "புகளூர் யோகா வகுப்பு|pattern"],
    "namakkal": ["yoga classes in namakkal", "yoga classes namakkal", "yoga class namakkal", "namakkal yoga class", "yoga centre in namakkal", "yoga center in namakkal", "namakkal yoga centre",
                 "namakkal yoga center", "namakkal yoga", "yoga namakkal", "meditation class in namakkal", "isha yoga namakkal", "isha yoga center namakkal", "isha yoga center in namakkal",
                 "isha namakkal", "isha yoga namakkal contact number", "isha time namakkal", "isha yoga center namakkal kk nagar reviews", "isha yoga center namakkal kk nagar photos",
                 "ஈஷா யோகா நாமக்கல்|pattern"],
    "rasipuram": ["yoga classes in rasipuram", "rasipuram yoga class", "isha yoga center rasipuram", "isha yoga rasipuram", "isha rasipuram"],
    "tiruchengode": ["yoga classes in tiruchengode", "yoga class in tiruchengode", "yoga class tiruchengode", "tiruchengode yoga class", "yoga classes near tiruchengode tamil nadu",
                     "tiruchengode yoga centre", "tiruchengode yoga center", "yoga centre in tiruchengode", "yoga center in tiruchengode", "isha yoga tiruchengode", "isha yoga thiruchengode|pattern"],
    "pallipalayam": ["yoga classes in pallipalayam", "yoga classes near pallipalayam tamil nadu", "isha yoga pallipalayam"],
    "salem": ["yoga classes in salem", "yoga classes salem", "salem yoga classes", "salem yoga class", "yoga classes in salem tamil nadu", "yoga classes near salem",
              "yoga classes salem near me", "salem yoga center near me", "best yoga classes in salem", "best yoga class in salem", "best yoga classes in salem with fees", "yoga classes salem with fees",
              "yoga classes salem for ladies", "yoga classes salem for ladies with fees", "yoga classes salem for ladies near me", "free yoga classes salem for ladies", "free yoga class in salem",
              "yoga classes salem ammapet", "yoga classes near hasthampatti salem", "yoga classes near seelanaickenpatti salem", "yoga center in salem", "salem yoga centre", "salem yoga center",
              "best yoga center in salem", "best yoga centre in salem", "salem yoga", "yoga courses in salem", "meditation classes in salem", "meditation center in salem", "meditation in salem",
              "isha yoga salem", "salem isha yoga", "isha yoga in salem", "isha yoga center salem", "isha yoga centre salem", "isha yoga center in salem", "isha yoga classes in salem",
              "isha yoga programs salem", "isha salem", "isha in salem", "isha foundation salem", "salem isha foundation", "salem isha time", "services offered by isha yoga center salem",
              "isha yoga center salem reviews", "isha yoga center salem photos", "ஈஷா யோகா சேலம்|pattern", "சேலம் யோகா வகுப்பு|pattern",
              "yoga classes salem for kids", "pregnancy yoga classes in salem", "online yoga classes in salem", "yoga studio salem", "salem yoga retreat", "vipassana meditation centre in salem"],
    "salem-swarnapuri": ["yoga classes in swarnapuri salem|pattern"],
    "salem-steel-plant": ["yoga classes salem steel plant|pattern"],
    "salem-gugai": ["yoga classes in gugai salem|pattern"],
    "salem-shevapet": ["yoga classes in shevapet salem|pattern"],
    "sankagiri": ["yoga classes in sankagiri|pattern", "sankari yoga", "isha yoga sankagiri|pattern"],
    "kunjandiyur": ["isha yoga centre kunjandiyur", "isha kunjandiyur", "yoga classes near mettur|pattern"],
    "mettur": ["yoga classes in mettur|pattern", "isha yoga mettur|pattern", "மேட்டூர் யோகா வகுப்பு|pattern"],
    "mecheri": ["yoga classes in mecheri|pattern"],
    "jalakandapuram": ["yoga classes in jalakandapuram|pattern"],
    "attur-vazhapadi": ["yoga classes in attur", "yoga classes in attur salem", "attur yoga centre", "isha yoga attur", "isha yoga center attur", "yoga classes in vazhapadi|pattern"],
}

# Competitor / other-brand suggestions seen for these towns – recorded, deliberately not targeted
COMPETITOR = {
    "erode": ["skm yoga classes in erode", "skm yoga erode", "sky yoga erode", "praana yoga centre erode", "asana andiappan yoga centre erode", "aara yoga erode", "jayam yogalaya erode", "heartfulness meditation erode", "kriya yoga erode"],
    "karur": ["vivekananda yoga centre karur", "madhavan yoga karur", "sky yoga karur", "karur yogashree"],
    "namakkal": ["vivekananda yoga centre namakkal", "sky yoga namakkal"],
    "gobichettipalayam": ["sky yoga gobichettipalayam", "yoga space gobichettipalayam"],
    "anthiyur": ["anthiyur sky yoga centre"],
    "salem": ["yogasakti salem"],
}

# Region-wide / generic suggestions -> page
GENERIC = [
    # near me (served mainly by Google Maps listings + the town pages)
    ("yoga classes near me", "home"), ("yoga near me", "home"), ("isha yoga center near me", "centres"), ("isha yoga classes near me", "centres"),
    ("isha yoga programs near me", "centres"), ("isha foundation near me", "centres"), ("isha foundation centre near me", "centres"),
    ("inner engineering program near me", "program"), ("inner engineering in person near me", "program"), ("inner engineering offline near me", "program"),
    ("isha inner engineering near me", "program"), ("shambhavi mahamudra classes near me", "program"), ("shambhavi mahamudra kriya near me", "program"),
    ("meditation classes near me", "home"), ("meditation classes near me for beginners", "home"), ("meditation classes near me for ladies", "home"),
    ("yoga classes near me for ladies", "home"), ("yoga classes for ladies near me", "home"), ("yoga classes near me for women", "home"),
    ("yoga classes near me for beginners", "home"), ("yoga classes near me with fees", "home"), ("morning yoga classes near me", "home"),
    ("evening yoga classes near me", "home"), ("early morning yoga classes near me", "home"), ("yoga for beginners near me", "home"),
        # program
    ("isha yoga 7 days program", "program"), ("isha yoga 7 days program cost", "program"), ("isha yoga 7 days program reviews", "program"),
    ("isha yoga program", "program"), ("isha yoga programs for beginners", "program"), ("isha yoga course fees", "program"), ("isha yoga classes fees", "program"),
    ("isha yoga program fees", "program"), ("inner engineering program", "program"), ("inner engineering course", "program"), ("inner engineering tamil", "program"),
    ("inner engineering in person", "program"), ("shambhavi mahamudra", "program"), ("shambhavi mahamudra kriya", "program"), ("shambhavi mahamudra benefits", "program"),
    ("is shambhavi mahamudra part of inner engineering", "program"), ("isha yoga benefits", "program"), ("isha yoga classes", "home"), ("isha yoga tamil nadu", "home"),
    ("isha yoga center tamil nadu", "home"),
    # Tamil
    ("ஈஷா யோகா பயிற்சி வகுப்புகள்", "home"), ("ஈஷா யோகா பயிற்சி", "program"), ("ஈஷா யோகா மையம்", "centres"), ("ஈஷா யோகா 7 நாள் வகுப்பு", "program"),
    ("யோகா வகுப்புகள்", "home"), ("யோகா பயிற்சி மையம்", "centres"), ("எனக்கு அருகில் யோகா வகுப்புகள்", "home"), ("எனக்கு அருகில் யோகா மையம்", "centres"),
    ("எனக்கு அருகில் தியான வகுப்புகள்", "home"), ("எனக்கு அருகில் பெண்களுக்கான யோகா வகுப்புகள்", "home"), ("எனக்கு அருகிலுள்ள யோகா வகுப்புகள் கட்டணத்துடன்", "home"),
    ("தியான வகுப்பு", "home"), ("பெண்கள் யோகா", "home"),
    ("ஷாம்பவி மஹாமுத்ரா", "program"), ("ஷாம்பவி மஹாமுத்ரா பயிற்சி", "program"), ("இன்னர் இன்ஜினியரிங்", "program"),
    # informational – would need article pages (not built yet)
    ("தூக்கம் வர யோகா", "article"), ("மன அழுத்தம் குறைய யோகா", "article"), ("ஷாம்பவி மஹாமுத்ரா செய்யும் முறை", "article"),
    ("யோகா பயிற்சி நன்மைகள்", "article"), ("shambhavi mahamudra dangers", "article"), ("isha kriya", "article"),
]

# keywords containing these are recorded but not targeted (program not offered / not our page type)
NOT_TARGETED = {"kids": "Kids' yoga not offered by these programs", "pregnancy": "Not offered", "aerial": "Not offered",
                "online": "Online programs are on isha.sadhguru.org", "studio": "Studio intent (fitness)", "retreat": "Not offered locally",
                "vipassana": "Other tradition", "reviews": "Handled by the Google Maps listing", "photos": "Handled by the Google Maps listing",
                "services offered": "Handled by the Google Maps listing"}


# ---------------------------------------------------------------------------
# Free yoga (Surya Shakti – the free class in every town) + meditation – researched 1 Dec 2026 from Google search suggestions (India).
# Finding: town-level searches exist only for the bigger towns (Erode, Salem, Karur, Namakkal); small towns show none,
# so every town gets the same phrases as "pattern" and the big "near me / for ladies / in Tamil" demand goes to the free-classes page.
# ---------------------------------------------------------------------------
_FREE_TOWN = {  # slug: (english name used in searches, tamil name)
    "erode": ("erode", "ஈரோடு"), "perundurai": ("perundurai", "பெருந்துறை"), "bhavani": ("bhavani", "பவானி"),
    "sathyamangalam": ("sathyamangalam", "சத்தியமங்கலம்"), "gobichettipalayam": ("gobichettipalayam", "கோபி"), "anthiyur": ("anthiyur", "அந்தியூர்"),
    "kodumudi": ("kodumudi", "கொடுமுடி"), "vellakoil": ("vellakoil", "வெள்ளகோவில்"), "kangeyam": ("kangeyam", "காங்கேயம்"), "karur": ("karur", "கரூர்"),
    "velayuthampalayam": ("velayuthampalayam", "வேலாயுதம்பாளையம்"), "namakkal": ("namakkal", "நாமக்கல்"), "rasipuram": ("rasipuram", "ராசிபுரம்"),
    "tiruchengode": ("tiruchengode", "திருச்செங்கோடு"), "pallipalayam": ("pallipalayam", "பள்ளிபாளையம்"), "salem": ("salem", "சேலம்"),
    "salem-swarnapuri": ("swarnapuri salem", "ஸ்வர்ணபுரி"), "salem-steel-plant": ("salem steel plant", "உருக்காலை"), "salem-gugai": ("gugai salem", "குகை"),
    "salem-shevapet": ("shevapet salem", "செவ்வாய்பேட்டை"), "sankagiri": ("sankagiri", "சங்ககிரி"), "kunjandiyur": ("kunjandiyur", "குஞ்சாண்டியூர்"),
    "mettur": ("mettur", "மேட்டூர்"), "mecheri": ("mecheri", "மேச்சேரி"), "jalakandapuram": ("jalakandapuram", "ஜலகண்டாபுரம்"), "attur-vazhapadi": ("attur", "ஆத்தூர்"),
}
_SEEN = {"free yoga classes in erode", "free yoga class in salem", "free yoga classes salem for ladies", "meditation classes in erode", "meditation classes in karur",
         "meditation classes in salem", "meditation class in namakkal"}
for _slug, (_en, _ta) in _FREE_TOWN.items():
    _have = {x.split("|")[0] for x in TOWN.get(_slug, [])}
    for _kw in [f"free yoga classes in {_en}", f"meditation classes in {_en}", f"surya shakti {_en}", f"{_ta} இலவச யோகா", f"{_ta} தியான வகுப்பு"]:
        if _kw in _have or (_en == "namakkal" and _kw == "meditation classes in namakkal"):
            continue
        TOWN.setdefault(_slug, []).append(_kw if _kw in _SEEN else _kw + "|pattern")

GENERIC += [(kw, "free") for kw in [
    "free yoga classes", "free yoga classes near me", "free yoga classes near me for ladies", "free yoga classes near me only for ladies",
    "free yoga classes for women", "free yoga classes for ladies near me", "free yoga classes near me for beginners", "free yoga classes near me for seniors",
    "free yoga class in tamil", "free yoga classes in tamil nadu", "free yoga classes for beginners in tamil", "isha yoga free classes",
    "isha foundation free yoga classes", "isha foundation free yoga", "isha free yoga sessions", "free isha yoga programs for beginners", "isha yoga free meditation",
    "surya kriya", "surya kriya isha", "surya kriya classes near me", "surya kriya yoga", "surya kriya sadhguru",
    "free meditation classes", "free meditation classes near me", "meditation classes for beginners near me",
    "இலவச யோகா", "இலவச யோகா பயிற்சி", "எனக்கு அருகில் இலவச யோகா வகுப்புகள்", "இலவச யோகா வகுப்பு", "தியான பயிற்சி", "தியான பயிற்சி மையம்", "சூர்ய க்ரியா"]]


# ---------------------------------------------------------------------------
# Carried over from the old Isha Yoga Pallipalayam site (titles, headings and the queries it ranked for on 24 Nov 2026)
# ---------------------------------------------------------------------------
_OLD = {
    "pallipalayam": ["isha yoga pallipalayam", "ஈஷா யோகா பள்ளிபாளையம்", "inner engineering pallipalayam", "free yoga class pallipalayam", "yoga class pallipalayam",
                     "meditation class pallipalayam", "yoga kumarapalayam", "isha yoga classes near erode", "contact isha yoga pallipalayam", "isha yoga pallipalayam location",
                     "surya shakti pallipalayam", "free yoga class near erode", "free yoga class kumarapalayam", "free yoga class veppadai", "isha yoga programs in pallipalayam",
                     "shambhavi mahamudra kriya pallipalayam", "free surya shakti yoga class pallipalayam", "devi pooja pallipalayam", "satsang pallipalayam",
                     "yoga classes near komarapalayam", "yoga classes near veppadai", "yoga classes near bhavani", "yoga classes near tiruchengode", "yoga classes near sankagiri",
                     "distance to pallipalayam", "பள்ளிபாளையம் யோகா வகுப்புகள்", "குமாரபாளையம் யோகா", "வெப்படை யோகா", "இலவச சூர்ய சக்தி பள்ளிபாளையம்",
                     "இன்னர் இன்ஜினியரிங் பள்ளிபாளையம்", "ஷாம்பவி பள்ளிபாளையம்"],
    "erode": ["yoga class erode", "isha yoga programs erode", "inner engineering erode", "yoga and meditation classes in erode", "meditation classes for stress sleep and focus",
              "shambhavi mahamudra near erode", "ஈரோடு யோகா வகுப்புகள்", "ஈரோடு தியான வகுப்புகள்"],
}
for _slug, _kws in _OLD.items():
    _have = {x.split("|")[0] for x in TOWN.get(_slug, [])}
    TOWN.setdefault(_slug, []).extend(kw + "|old" for kw in _kws if kw not in _have)

# ---------------------------------------------------------------------------
# Nearby towns and areas: Google search suggestions found for places near each centre (Dec 2026).
# 74 nearby places were checked ("yoga classes in <place>"); only these returned real searches.
# Places with no search demand (e.g. Veppadai, Kavundapadi, Mohanur) are still named on the page.
# ---------------------------------------------------------------------------
_NEAR = {
    "pallipalayam": ["yoga classes in komarapalayam", "yoga classes in kumarapalayam"],
    "bhavani": ["yoga classes in kumarapalayam"],
    "erode": ["yoga classes in thindal erode", "yoga class in thindal"],
    "perundurai": ["yoga class in chennimalai", "yoga classes in chennimalai"],
    "anthiyur": ["yoga classes in athani"],
    "kangeyam": ["yoga classes in dharapuram"],
    "vellakoil": ["yoga classes in dharapuram"],
    "karur": ["yoga classes in gandhigramam karur"],
    "velayuthampalayam": ["yoga classes in paramathi velur"],
    "salem": ["yoga classes in fairlands", "yoga classes near yercaud tamil nadu", "yoga classes in yercaud"],
    "salem-swarnapuri": ["yoga classes in fairlands"],
    "attur-vazhapadi": ["yoga classes in attur salem", "yoga classes in attur"],
    "mecheri": ["yoga classes in omalur", "yoga class in omalur"],
}
for _slug, _kws in _NEAR.items():
    _have = {x.split("|")[0] for x in TOWN.get(_slug, [])}
    TOWN.setdefault(_slug, []).extend(kw + "|near" for kw in _kws if kw not in _have)

# Meditation follow-up check (Dec 2026): city-level "meditation <city> …" suggestions and Isha meditation names
TOWN["salem"] += ["meditation centre in salem", "salem meditation center", "meditation classes salem"]
COMPETITOR.setdefault("erode", []).append("heartfulness meditation erode")
GENERIC += [("meditation centre near me", "home"), ("isha kriya meditation", "free"), ("isha kriya tamil", "free"),
            ("isha kriya online", "article"), ("shambhavi mahamudra isha", "program")]

# Articles (Dec 2026): information searches move from the free-classes page to the two articles.
_ART = {"kriya": ["isha kriya", "isha kriya tamil", "isha kriya meditation", "isha kriya online", "isha kriya benefits", "isha kriya sadhguru",
                  "isha kriya meditation by sadhguru", "isha kriya steps", "isha kriya yoga", "isha kriya app", "isha kriya meditation benefits",
                  "ஈஷா கிரியா", "ஈஷா கிரியா தமிழ்", "ஈஷா க்ரியா"],
        "surya": ["surya kriya", "surya kriya isha", "surya kriya sadhguru", "surya kriya yoga", "surya kriya benefits", "surya kriya steps",
                  "surya kriya vs surya namaskar", "surya kriya vs surya shakti", "surya kriya 21 postures", "surya kriya isha yoga", "surya kriya classes near me", "சூர்ய க்ரியா"],
        # the free class in every town is Surya Shakti -> the free classes page
        "free": ["surya shakti", "surya shakti isha", "surya shakti yoga", "surya shakti yoga benefits", "surya shakti benefits", "surya shakti isha hatha yoga",
                 "surya shakti hatha yoga", "free surya shakti yoga class", "சூர்ய சக்தி", "சூரிய சக்தி யோகா", "இலவச சூர்ய சக்தி யோகா வகுப்பு"]}
_moved = {k for v in _ART.values() for k in v}
GENERIC[:] = [(k, s) for k, s in GENERIC if k not in _moved] + [(k, s) for s, ks in _ART.items() for k in ks]
