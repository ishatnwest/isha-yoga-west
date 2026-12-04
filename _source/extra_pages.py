# -*- coding: utf-8 -*-
"""Article pages (Isha Kriya, Surya Kriya) and the privacy note.
Facts checked against Isha Foundation's official pages (Dec 2026) – see the "Sources" list on each page.
Free classes in this zone are Surya Shakti (not Surya Kriya).
Rule: never publish practice steps – Isha Kriya is learnt from Sadhguru's official guided video,
Surya Kriya only in person from a trained teacher."""

IK_PATH = "isha-kriya-meditation-tamil/"
SK_PATH = "surya-kriya/"
PRIV_PATH = "privacy/"
PUBLISHED = "2026-12-01"

IK_SOURCES = [("Isha Kriya – Isha Foundation (English)", "https://isha.sadhguru.org/in/en/yoga-meditation/yoga-program-for-beginners/isha-kriya-meditation"),
              ("குறிப்புகளுடன் கூடிய தியானம் – ஈஷா க்ரியா (தமிழ்)", "https://isha.sadhguru.org/ta/sadhguru/mission/kuripugaludan-koodiya-dhyanam"),
              ("ஈஷா கிரியா செய்வதால் என்னென்ன பலன்கள்? (தமிழ், வீடியோக்களுடன்)", "https://isha.sadhguru.org/ta/blog/article/isha-kriya-seivathal-ennenna-palangal")]
SK_SOURCES = [("Surya Kriya – Isha Foundation", "https://isha.sadhguru.org/yoga-meditation/in/en/surya-kriya"),
              ("Classical Yoga: Surya Kriya and Surya Shakti – Isha Foundation", "https://isha.sadhguru.org/in/en/wisdom/article/classical-yoga-surya-kriya-and-surya-shakti"),
              ("மீண்டும் உயிர் பெறும் சூரியக் கிரியா – சத்குரு (தமிழ்)", "https://isha.sadhguru.org/ta/wisdom/sadhguru-spot/meendum-vuyir-perum-surya-kriya")]


def build_extra(g):
    """g = the gen module (helpers: head, header, footer, write, faq_html, faq_schema, crumbs_schema, inquiry, program_rows, ...)."""
    _isha_kriya(g)
    _surya_kriya(g)
    _privacy(g)


def _article_schema(g, path, headline, desc, about):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "inLanguage": "ta",
            "datePublished": PUBLISHED, "dateModified": g.TODAY_S, "mainEntityOfPage": f"{g.DOM}/{path}",
            "image": f"{g.DOM}/images/isha-yoga-west-og.jpg", "about": about,
            "author": {"@type": "Organization", "name": "Isha Yoga West", "url": g.DOM + "/"},
            "publisher": {"@type": "Organization", "name": "Isha Yoga West", "logo": {"@type": "ImageObject", "url": f"{g.DOM}/images/isha-yoga-west-og.jpg"}}}


def _sources(lst):
    return ('<h2 style="margin-top:44px">ஆதாரங்கள் (Sources)</h2><ul class="src">'
            + "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in lst) + "</ul>")


def _isha_kriya(g):
    path = IK_PATH
    title = "Isha Kriya Meditation in Tamil – ஈஷா க்ரியா தியானம் | Isha Yoga West"
    desc = "ஈஷா க்ரியா – சத்குருவின் இலவச வழிகாட்டப்பட்ட தியானம், தினமும் 12 நிமிடம். Isha Kriya meditation in Tamil: what it is, benefits, how to learn it free online."
    faqs = [
        ("ஈஷா க்ரியா இலவசமா?", "ஆம். ஈஷா க்ரியா முழுவதும் இலவசம். சத்குரு வழிகாட்டும் அதிகாரப்பூர்வ வீடியோ மற்றும் Sadhguru App மூலம் வீட்டிலிருந்தே கற்கலாம்; எந்த வகுப்பிலும் சேர வேண்டியதில்லை."),
        ("யார் ஈஷா க்ரியா செய்யலாம்?", "12 வயதுக்கு மேற்பட்ட அனைவரும் செய்யலாம். தியான அனுபவம் தேவையில்லை – முதல்முறை தியானம் செய்பவர்களுக்கானது."),
        ("தினமும் எவ்வளவு நேரம்?", "தினமும் சுமார் 12 முதல் 18 நிமிடங்கள். வழிகாட்டும் வீடியோவுடன் செய்ய சுமார் 14 நிமிடம் ஆகும். நாளின் எந்த நேரத்திலும் செய்யலாம்."),
        ("ஈஷா க்ரியா செய்முறை (steps) என்ன?", "செய்முறையை சத்குருவே வழிகாட்டும் வீடியோவில் படிப்படியாகச் சொல்கிறார். இணையத்தில் உள்ள சுருக்கமான குறிப்புகளை விட, அதிகாரப்பூர்வ வீடியோவைப் பார்த்து அப்படியே செய்வதுதான் சரியான வழி. சந்தேகம் இருந்தால் உள்ளூர் தன்னார்வலர்கள் உதவுவார்கள்."),
        ("ஈஷா க்ரியாவும் ஷாம்பவி மஹாமுத்ராவும் ஒன்றா?", "இல்லை. ஈஷா க்ரியா இலவச ஆன்லைன் வழிகாட்டப்பட்ட தியானம். ஷாம்பவி மஹாமுத்ரா க்ரியா 7 நாள் ஈஷா யோகா வகுப்பில் (இன்னர் இன்ஜினியரிங்) நேரில் தீட்சையாக வழங்கப்படும் பயிற்சி."),
        ("ஆன்லைனில் (online) கற்கலாமா?", "ஆம். ஈஷா க்ரியா ஆன்லைனில் கற்கவே வடிவமைக்கப்பட்டது – ஈஷா அறக்கட்டளையின் இணையதளம், YouTube வீடியோ அல்லது Sadhguru App மூலம்."),
    ]
    about = {"@type": "Thing", "name": "Isha Kriya", "alternateName": "ஈஷா க்ரியா"}
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/">முகப்பு</a> › <a href="/{g.FREE_PATH}">இலவச வகுப்புகள்</a> › ஈஷா க்ரியா</div>
<h1 style="font-size:clamp(28px,4vw,42px)">ஈஷா க்ரியா – சத்குருவின் இலவச வழிகாட்டப்பட்ட தியானம்</h1>
<p class="suben" lang="en" style="color:var(--muted)">Isha Kriya meditation in Tamil · a free guided meditation by Sadhguru</p>
<p class="lead">ஈஷா க்ரியா (ஈஷா கிரியா) என்பது சத்குரு வடிவமைத்த எளிமையான, சக்திவாய்ந்த வழிகாட்டப்பட்ட தியானம். தினமும் சுமார் 12 நிமிடங்கள் போதும். இதைக் கற்கக் கட்டணம் இல்லை; எந்த வகுப்பிலும் சேர வேண்டியதில்லை – வீட்டிலிருந்தே தொடங்கலாம்.</p>
<dl class="facts"><dt>நேரம்</dt><dd>தினமும் சுமார் 12–18 நிமிடங்கள்</dd><dt>வயது</dt><dd>12 வயதுக்கு மேற்பட்ட அனைவரும்</dd><dt>கட்டணம்</dt><dd>இலவசம்</dd><dt>எப்போது</dt><dd>நாளின் எந்த நேரத்திலும்</dd><dt>எங்கே கற்பது</dt><dd>சத்குருவின் வழிகாட்டும் வீடியோ / Sadhguru App</dd></dl>

<h2 style="margin-top:40px">ஈஷா க்ரியா என்றால் என்ன?</h2>
<p>“ஈஷா” என்றால் படைப்பின் மூலம்; “க்ரியா” என்றால் அதை நோக்கிய உள்நிலைச் செயல். யோக அறிவியலின் தொன்மையான அறிவிலிருந்து சத்குரு இந்தப் பயிற்சியை வடிவமைத்து வழங்குகிறார். ஒவ்வொருவரும் தன் உயிரின் மூலத்துடன் தொடர்பு கொண்டு, தன் விருப்பப்படி வாழ்வை அமைத்துக்கொள்ள உதவுவதே ஈஷா க்ரியாவின் நோக்கம்.</p>
<p>இன்று பல தியான முறைகள் உள்ளன. ஈஷா க்ரியாவின் சிறப்பு அதன் எளிமை: இதற்காக ஒரு இடத்துக்குச் சென்று வகுப்பில் அமர வேண்டியதில்லை; வேகமான இன்றைய வாழ்க்கைக்கு நடுவிலும் தினமும் சில நிமிடங்கள் ஒதுக்கினால் போதும்.</p>

<h2 style="margin-top:40px">ஈஷா க்ரியாவின் பலன்கள்</h2>
<p>தினமும் ஈஷா க்ரியா செய்வதால் கிடைப்பதாக ஈஷா அறக்கட்டளை குறிப்பிடும் பலன்கள்:</p>
<ul><li>தெளிவும் கவனமும் அதிகரிக்கும்</li><li>மனம் நிலைத்தன்மை பெறும்</li><li>அமைதியும் நல்வாழ்வும்</li><li>ஆரோக்கியமும் உற்சாகமும்</li></ul>
<p class="note">ஈஷா க்ரியா ஒரு தியானப் பயிற்சி; மருத்துவ சிகிச்சைக்கு மாற்று அல்ல.</p>

<h2 style="margin-top:40px">ஈஷா க்ரியாவை தமிழில் இலவசமாகக் கற்பது எப்படி?</h2>
<ol>
<li><b>சத்குருவின் வழிகாட்டும் வீடியோ:</b> கீழே உள்ள ஈஷா அறக்கட்டளையின் அதிகாரப்பூர்வ தமிழ் வீடியோக்களை (பகுதி 1, 2) பார்த்து, அதில் சொல்வது போலவே செய்யுங்கள். செய்முறையை சத்குருவே படிப்படியாகச் சொல்கிறார்.</li>
<li><b>Sadhguru App:</b> ஈஷா க்ரியாவை தினசரிப் பயிற்சியாக்க ஈஷா அறக்கட்டளை Sadhguru App-ஐப் பரிந்துரைக்கிறது.</li>
<li><b>உள்ளூர் தன்னார்வலர்கள்:</b> நேரில் வழிகாட்டுதல் வேண்டுமென்றால், இந்தப் பக்கத்தில் பெயர் பதிவு செய்யுங்கள் – உங்கள் ஊர் ஈஷா தன்னார்வலர் அழைப்பார்.</li>
</ol>
<h3>ஈஷா க்ரியா – பகுதி 1</h3>
<div class="vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/qA8t8c0U8eQ" title="ஈஷா க்ரியா – பகுதி 1 (Sadhguru Tamil)" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
<h3>ஈஷா க்ரியா – பகுதி 2</h3>
<div class="vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/e7sU5ZWlu1w" title="ஈஷா க்ரியா – பகுதி 2 (Sadhguru Tamil)" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
<p class="note">வீடியோக்கள்: ஈஷா அறக்கட்டளையின் அதிகாரப்பூர்வ “Sadhguru Tamil” சேனல். இணையத்தில் கிடைக்கும் சுருக்கமான “steps” குறிப்புகளை விட, இந்த வீடியோக்களைப் பின்பற்றுங்கள்.</p>

<h2 style="margin-top:40px">அடுத்த படி</h2>
<p>ஈஷா க்ரியா தினசரிப் பழக்கமான பிறகு, இன்னும் ஆழமாகச் செல்ல விரும்பினால் <a href="/isha-yoga-7-day-program/">7 நாள் ஈஷா யோகா வகுப்பில்</a> (இன்னர் இன்ஜினியரிங்) ஷாம்பவி மஹாமுத்ரா க்ரியா கற்றுக்கொள்ளலாம். உடலுக்கான பயிற்சியாக, மேற்கு மண்டலத்தின் எல்லா ஊர்களிலும் <a href="/{g.FREE_PATH}">இலவச சூர்ய சக்தி யோகா வகுப்புகள்</a> நடைபெறுகின்றன.</p>

<h2 style="margin-top:44px">அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{g.faq_html(faqs)}

<div class="en" lang="en" style="margin-top:40px"><h2>Isha Kriya meditation – free, guided, in Tamil</h2>
<p>Isha Kriya is a free guided meditation designed by Sadhguru. “Isha” means the source of creation and “Kriya” means an inward action towards it. It takes about 12 minutes a day (around 14 minutes with the guided video), can be done at any time of day, and is open to anyone above 12 years of age – no experience needed.</p>
<p>Benefits listed by Isha Foundation include more clarity and focus, mental stability, and peace and wellbeing. You can learn Isha Kriya online for free: follow Sadhguru's official guided videos in Tamil (Part 1 and Part 2, on the Sadhguru Tamil channel) or the Sadhguru App, which give the steps one by one. Isha volunteers in Erode, Salem, Namakkal, Karur and Tiruppur districts can also guide you in person – register your name on this page.</p></div>
{_sources(IK_SOURCES)}
</div>{g.inquiry(None, "ஈஷா க்ரியா – நேரில் வழிகாட்டுதல்")}</div></section>"""
    schemas = [_article_schema(g, path, "ஈஷா க்ரியா – சத்குருவின் இலவச வழிகாட்டப்பட்ட தியானம்", desc, about), g.faq_schema(faqs),
               g.crumbs_schema([("Isha Yoga West", ""), ("இலவச வகுப்புகள்", g.FREE_PATH), ("ஈஷா க்ரியா", path)])]
    g.write(path + "index.html", g.head(title, desc, path, schemas) + g.header(path) + body + g.footer())


def _surya_kriya(g):
    path = SK_PATH
    title = "Surya Kriya (Isha) – சூர்ய க்ரியா: பலன்கள், சூர்ய நமஸ்காரம், சூர்ய சக்தி வேறுபாடு | Isha Yoga West"
    desc = "சூர்ய க்ரியா – சத்குரு வழங்கும் 21 படிநிலை ஹட யோகப் பயிற்சி. Surya Kriya by Isha: benefits, Surya Kriya vs Surya Namaskar and Surya Shakti, who can learn, where it is taught."
    faqs = [
        ("இலவச யோகா வகுப்பில் சூர்ய க்ரியா கற்றுத்தரப்படுகிறதா?", f"இல்லை. மேற்கு மண்டலத்தின் {len(g.CENTRES)} ஊர்களிலும் நடைபெறும் இலவச வகுப்பு சூர்ய சக்தி. சூர்ய க்ரியா ஈஷா ஹட யோகா நிகழ்ச்சிகளில் கற்றுத்தரப்படுகிறது; உங்கள் பகுதியில் எப்போது என்று அறிய பெயர் பதிவு செய்யுங்கள்."),
        ("சூர்ய க்ரியாவை வீடியோ அல்லது PDF பார்த்து கற்கலாமா?", "ஈஷா சூர்ய க்ரியாவை நேரில் மட்டுமே கற்றுத்தருகிறது. 21 படிநிலைகளிலும் உடல் நிலையின் துல்லியமும் சுவாசமும் முக்கியம் என்பதால், இதைக் கவனமாகக் கற்றுக்கொள்ள வேண்டும் என்று சத்குரு கூறுகிறார். வகுப்பு முடிந்ததும் வீட்டில் தினமும் தனியாகப் பயிற்சி செய்யலாம்."),
        ("யோகா அனுபவம் தேவையா? வயது வரம்பு உண்டா?", "யோகா அனுபவம் தேவையில்லை. 14 வயதுக்கு மேற்பட்டவர்கள் கற்கலாம்."),
        ("யார் சூர்ய க்ரியா கற்கக் கூடாது?", "கர்ப்பிணிப் பெண்கள், கருத்தரிக்கத் திட்டமிடுபவர்கள், கடந்த 6 மாதங்களில் பெரிய (open) அறுவை சிகிச்சை செய்தவர்கள், கடந்த 6 வாரங்களில் லேப்ராஸ்கோப்பி அறுவை சிகிச்சை அல்லது கடுமையான தசைக் காயம் ஏற்பட்டவர்கள் இப்போது சேர வேண்டாம் என்று ஈஷா அறக்கட்டளை குறிப்பிடுகிறது. வேறு உடல்நிலை இருந்தால் வகுப்புக்கு முன் தன்னார்வலரிடமும் மருத்துவரிடமும் சொல்லுங்கள்."),
        ("சூர்ய க்ரியாவும் சூர்ய நமஸ்காரமும் ஒன்றா?", "இல்லை. சத்குருவின் விளக்கப்படி, சூர்ய நமஸ்காரம் சூர்ய க்ரியாவிலிருந்து உருவானது – அதிகம் பேருக்குக் கற்றுத்தருவதற்காக எளிமைப்படுத்தப்பட்ட வடிவம். சூர்ய க்ரியாவில் குறிப்பிட்ட சுவாசமும் சக்தியைத் தூண்டும் செயல்முறையும் உண்டு."),
    ]
    about = {"@type": "Thing", "name": "Surya Kriya", "alternateName": "சூர்ய க்ரியா"}
    body = f"""
<section class="s"><div class="wrap grid12"><div>
<div class="crumbs"><a href="/">முகப்பு</a> › சூர்ய க்ரியா</div>
<h1 style="font-size:clamp(28px,4vw,42px)">சூர்ய க்ரியா – 21 படிநிலை ஹட யோகப் பயிற்சி</h1>
<p class="suben" lang="en" style="color:var(--muted)">Surya Kriya by Isha · what it is, benefits, and how it differs from Surya Namaskar and Surya Shakti</p>
<p class="lead">சூர்ய க்ரியா மிகத் தொன்மையான, சக்திவாய்ந்த ஹட யோகப் பயிற்சி – உடல் ஆரோக்கியம், நலம், முழுமையான உள்நிலை நல்வாழ்வுக்கான செயல்முறையாக சத்குரு இதை வழங்குகிறார். இது ஈஷா ஹட யோகா நிகழ்ச்சிகளில் கற்றுத்தரப்படுகிறது. (மேற்கு மண்டலத்தின் ஊர்களில் நடைபெறும் இலவச யோகா வகுப்பு வேறு – அது <a href="/{g.FREE_PATH}">சூர்ய சக்தி</a>.)</p>
<dl class="facts"><dt>படிநிலைகள்</dt><dd>21</dd><dt>வகை</dt><dd>ஹட யோகா</dd><dt>வயது</dt><dd>14 வயதுக்கு மேல்</dd><dt>கற்கும் முறை</dt><dd>நேரில் மட்டும், பயிற்சி பெற்ற ஆசிரியரிடம்</dd><dt>யோகா அனுபவம்</dt><dd>தேவையில்லை</dd><dt>எங்கே</dt><dd>ஈஷா ஹட யோகா நிகழ்ச்சிகளில்</dd></dl>

<h2 style="margin-top:40px">சூர்ய க்ரியா என்றால் என்ன?</h2>
<p>“சூர்ய” என்றால் சூரியன்; “க்ரியா” என்றால் உள்நிலை சக்திச் செயல்முறை. சூர்ய க்ரியா உடலின் சூரிய மையத்தை (solar plexus) தூண்டி, உடலில் உள்ள சூரிய வெப்பத்தை (சமத் பிராணா) உயர்த்துகிறது. இடது, வலது சக்தி நாடிகளை (இடா, பிங்களா) சமநிலைப்படுத்தி, உடலுக்கு உறுதியையும் மனதுக்கு அமைதியையும் தருகிறது.</p>
<p>பழங்காலத்தில் தேர்ந்தெடுக்கப்பட்ட யோகிகளுக்கு மட்டுமே கிடைத்த இந்தப் பயிற்சியை, இன்றைய வேகமான வாழ்க்கைக்கு ஏற்ற முழுமையான ஆன்மீகப் பயிற்சியாக சத்குரு அனைவருக்கும் வழங்குகிறார்.</p>

<h2 style="margin-top:40px">சூர்ய க்ரியாவின் பலன்கள்</h2>
<p>ஈஷா அறக்கட்டளை குறிப்பிடும் பலன்கள்:</p>
<ul><li>மனத் தெளிவும் கவனமும் வளரும்</li><li>பலவீனமான உடலமைப்பை வலுப்படுத்தும்</li><li>உற்சாகமும் உயிர்ச்சக்தியும் கூடும்</li><li>உடலின் ஹார்மோன் அளவுகளைச் சமநிலைப்படுத்தும்</li><li>ஆழமான தியான நிலைகளுக்குத் தயார்படுத்தும்</li></ul>
<p class="note">சூர்ய க்ரியா ஒரு யோகப் பயிற்சி; மருத்துவ சிகிச்சைக்கு மாற்று அல்ல.</p>

<h2 style="margin-top:40px">சூர்ய க்ரியா, சூர்ய நமஸ்காரம், சூர்ய சக்தி – என்ன வேறுபாடு?</h2>
<table class="dist"><tr><th>பயிற்சி</th><th>சுருக்கமாக</th></tr>
<tr><td><b>சூர்ய க்ரியா</b></td><td>அடிப்படையான பயிற்சி; உள்ளிருக்கும் சூரிய சக்தியைத் தூண்டும் செயல்முறை. உடல் நிலைகளின் துல்லியம் முக்கியம்; ஆன்மீக நோக்கம் அதிகம்.</td></tr>
<tr><td><b>சூர்ய நமஸ்காரம்</b></td><td>சூர்ய க்ரியாவிலிருந்து உருவானது; பரவலாகக் கற்றுத்தர எளிமைப்படுத்தப்பட்டது. உடல் நலத்துடன் ஒரு ஆன்மீக அம்சமும் உண்டு.</td></tr>
<tr><td><b>சூர்ய சக்தி</b></td><td>முக்கியமாக உடல் வலிமைக்கான பயிற்சி.</td></tr></table>
<p class="note">ஆதாரம்: ஈஷா அறக்கட்டளையின் “Classical Yoga: Surya Kriya and Surya Shakti” கட்டுரை.</p>

<h2 style="margin-top:40px">யார் கற்கலாம்? யார் இப்போது தவிர்க்க வேண்டும்?</h2>
<p>14 வயதுக்கு மேற்பட்ட ஆண்கள், பெண்கள் அனைவரும் கற்கலாம்; யோகா அனுபவம் தேவையில்லை. ஈஷா அறக்கட்டளையின் வழிகாட்டுதலின்படி, கீழ்க்கண்டவர்கள் இப்போது சேர வேண்டாம்:</p>
<ul><li>கர்ப்பிணிப் பெண்கள், கருத்தரிக்கத் திட்டமிடுபவர்கள்</li><li>கடந்த 6 மாதங்களில் பெரிய (open) அறுவை சிகிச்சை செய்தவர்கள்</li><li>கடந்த 6 வாரங்களில் லேப்ராஸ்கோப்பி அறுவை சிகிச்சை அல்லது கடுமையான தசைக் காயம் ஏற்பட்டவர்கள்</li></ul>
<p>வேறு உடல்நிலை இருந்தால், வகுப்புக்கு முன் தன்னார்வலரிடமும் உங்கள் மருத்துவரிடமும் சொல்லுங்கள்.</p>

<h2 style="margin-top:40px">வீடியோ அல்லது PDF பார்த்து கற்கலாமா?</h2>
<p>இணையத்தில் “Surya Kriya steps”, “PDF” என்று பலர் தேடுகிறார்கள். ஆனால் ஈஷா சூர்ய க்ரியாவை <b>நேரில் மட்டுமே</b> கற்றுத்தருகிறது. சக்திவாய்ந்த பயிற்சி என்பதால், இதைக் கவனமாகக் கற்றுத்தந்து, ஈடுபாட்டுடன் கற்றுக்கொள்ள வேண்டும் என்று சத்குரு கூறுகிறார். பயிற்சி பெற்ற ஆசிரியரிடம் கற்றுக்கொண்ட பிறகு, வீட்டில் தினமும் தனியாகச் செய்யலாம்.</p>

<h2 style="margin-top:40px">சூர்ய க்ரியா எங்கே கற்கலாம்?</h2>
<p>சூர்ய க்ரியா ஈஷா ஹட யோகா நிகழ்ச்சிகளில் பயிற்சி பெற்ற ஆசிரியர்களால் நேரில் கற்றுத்தரப்படுகிறது. மேற்கு மண்டலத்தில் சூர்ய க்ரியா வகுப்பு அறிவிக்கப்பட்டால் இந்தத் தளத்தில் வெளியிடப்படும்; தெரிந்துகொள்ள இந்தப் பக்கத்தில் பெயர் பதிவு செய்யுங்கள்.</p>
<p>இப்போதே இலவசமாகத் தொடங்க: எல்லா {len(g.CENTRES)} ஊர்களிலும் <a href="/{g.FREE_PATH}">இலவச சூர்ய சக்தி யோகா வகுப்புகள் →</a> · தியானம்: <a href="/{IK_PATH}">ஈஷா க்ரியா (இலவசம்)</a></p>

<h2 style="margin-top:44px">அடிக்கடி கேட்கப்படும் கேள்விகள்</h2>
{g.faq_html(faqs)}

<div class="en" lang="en" style="margin-top:40px"><h2>Surya Kriya (Isha) – benefits, Surya Kriya vs Surya Namaskar and Surya Shakti</h2>
<p>Surya Kriya is a potent 21-step hatha yoga practice (21 steps, often searched as “21 postures”) of great antiquity, offered by Sadhguru for health, wellness and inner wellbeing. “Surya” means sun and “kriya” means inner energy process. Benefits listed by Isha Foundation include clarity and focus, vigour and vitality, strengthening a weak constitution, balancing hormone levels and preparing for deeper states of meditation.</p>
<p>Surya Kriya vs Surya Namaskar: Surya Namaskar evolved from Surya Kriya as a simpler form for wider teaching; Surya Shakti is mainly for physical strength. Isha teaches Surya Kriya in person only, so the steps are learnt from a trained teacher, not from a video or PDF. It is open to anyone aged 14 and above with no yoga experience; pregnant women and people recovering from recent surgery or a severe muscle injury should not join yet. Surya Kriya is taught in Isha Hatha Yoga programs; the free yoga classes held by Isha volunteers in all {len(g.CENTRES)} towns of the West Zone (Erode, Salem, Namakkal, Karur and Tiruppur districts) are Surya Shakti, a different practice.</p></div>
{_sources(SK_SOURCES)}
</div>{g.inquiry(None, "சூர்ய க்ரியா / இலவச யோகா – பெயர் பதிவு")}</div></section>"""
    schemas = [_article_schema(g, path, "சூர்ய க்ரியா – 21 படிநிலை ஹட யோகப் பயிற்சி", desc, about), g.faq_schema(faqs),
               g.crumbs_schema([("Isha Yoga West", ""), ("சூர்ய க்ரியா", path)])]
    g.write(path + "index.html", g.head(title, desc, path, schemas) + g.header(path) + body + g.footer())


def _privacy(g):
    path = PRIV_PATH
    p = g.fmt_phone(g.SITE["phone"])
    title = "தனியுரிமை – Privacy | Isha Yoga West"
    desc = "Isha Yoga West இணையதளத்தில் நீங்கள் தரும் பெயர், கைபேசி எண் எப்படிப் பயன்படுத்தப்படுகிறது. How we use the details you share on this website."
    body = f"""
<section class="s"><div class="wrap" style="max-width:820px">
<div class="crumbs"><a href="/">முகப்பு</a> › தனியுரிமை</div>
<h1 style="font-size:clamp(28px,4vw,40px)">தனியுரிமை – உங்கள் விவரங்கள்</h1>
<p class="lead">இந்தப் படிவத்தில் நீங்கள் தரும் விவரங்கள் யோகா வகுப்பு பற்றி உங்களைத் தொடர்புகொள்வதற்கு மட்டுமே பயன்படுத்தப்படும்.</p>
<h2>என்ன விவரங்களைப் பெறுகிறோம்?</h2>
<p>படிவத்தில் நீங்கள் தரும் பெயர், கைபேசி எண், ஊர், விருப்பமான வகுப்பு, எங்களை எப்படி அறிந்தீர்கள் என்ற பதில், படிவம் அனுப்பிய பக்கம் மற்றும் நேரம்.</p>
<h2>சிறப்பு நிகழ்ச்சிப் பதிவு</h2>
<p>சிறப்பு நிகழ்ச்சிக்குப் (Special Events) பதிவு செய்யும்போது, அந்தப் படிவத்தில் கேட்கப்படும் விவரங்கள் (பெயர், கைபேசி எண், மின்னஞ்சல், ஊர், சமூக ஊடக லிங்க் போன்றவை) அந்த நிகழ்ச்சியை ஏற்பாடு செய்வதற்கு மட்டுமே பயன்படுத்தப்படும். அவை அதே தனிப்பட்ட Google Sheet-ல் சேமிக்கப்பட்டு, ஏற்பாட்டாளர்களுக்கு மின்னஞ்சலில் அனுப்பப்படும்; மின்னஞ்சல் முகவரி தந்தால் பதிவு உறுதிப்படுத்தும் மின்னஞ்சல் உங்களுக்கு வரும்.</p>
<h2>எதற்காக?</h2>
<p>உங்கள் பகுதி ஈஷா தன்னார்வலர் உங்களை அழைத்து, வகுப்பு தேதி, இடம், நேரம் பற்றிச் சொல்வதற்காக மட்டும். “எங்களை எப்படி அறிந்தீர்கள்” என்ற பதில், மக்கள் எங்களை எங்கே கண்டுபிடிக்கிறார்கள் என்று அறிய மட்டுமே.</p>
<h2>யார் பார்க்க முடியும்?</h2>
<p>விவரங்கள் ஈஷா யோகா மேற்கு மண்டலத்தின் தனிப்பட்ட Google Sheet-ல் சேமிக்கப்படும்; வகுப்புகளை ஒருங்கிணைக்கும் ஈஷா தன்னார்வலர்கள் மட்டுமே பார்க்க முடியும். அவை இணையதளத்தில் வெளியிடப்படுவதில்லை; வேறு யாருக்கும் விற்கப்படுவதோ பகிரப்படுவதோ இல்லை.</p>
<h2>உங்கள் விவரங்களை நீக்க</h2>
<p>எப்போது வேண்டுமானாலும் <a href="tel:+91{g.SITE['phone']}">{p}</a> எண்ணில் அழைத்தோ <a href="https://wa.me/{g.SITE['whatsapp']}">WhatsApp</a> செய்தோ உங்கள் விவரங்களை நீக்கச் சொல்லலாம்.</p>
<h2>இணையதளம் பற்றி</h2>
<p>இந்தத் தளம் விளம்பர cookies எதையும் பயன்படுத்துவதில்லை. எத்தனை பேர் எந்தப் பக்கங்களைப் பார்க்கிறார்கள் என்று அறிய Google Analytics பயன்படுத்தப்படுகிறது – இது உங்கள் பெயரையோ எண்ணையோ சேகரிப்பதில்லை. 30 வினாடி அறிவிப்பு மீண்டும் மீண்டும் வராமல் இருக்க, உங்கள் உலாவியில் (browser) ஒரு சிறிய குறிப்பு மட்டும் சேமிக்கப்படும். வரைபடம் (Google Maps), வீடியோ (YouTube) போன்றவை அந்தந்த நிறுவனங்களின் சேவைகள்.</p>
<div class="en" lang="en" style="margin-top:40px"><h2>Privacy – in short</h2>
<p>The details you send through the form on this website – name, mobile number, town, the class you are interested in, how you found us, the page and the time – are used only so that an Isha volunteer in your area can call you about classes. They are stored in a private Google Sheet of Isha Yoga West, seen only by the volunteers who coordinate classes, never published on the website, and never sold or shared. To have your details removed at any time, call or WhatsApp {p}.</p>
<p>Special event registrations: the details asked on an event's registration form (such as name, mobile, email, city and social media link) are used only to organise that event. They are kept in the same private sheet and emailed to the organisers; if you give an email address you receive a confirmation email.</p>
<p>The site uses no advertising cookies. Google Analytics counts visits and pages viewed so we can see which towns people look for; it does not receive your name or number. A small note is kept in your browser so the 30-second pop-up does not keep returning. Maps and videos are provided by Google Maps and YouTube.</p></div>
<p class="note" style="margin-top:24px">தகவல் புதுப்பிக்கப்பட்டது: {g.TODAY_S}</p>
</div></section>"""
    g.write(path + "index.html", g.head(title, desc, path, [g.crumbs_schema([("Isha Yoga West", ""), ("தனியுரிமை", path)])]) + g.header(path) + body + g.footer())
