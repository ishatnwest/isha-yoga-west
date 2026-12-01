# -*- coding: utf-8 -*-
"""All site content that changes: settings, centres, programs.
Edit this file, then run:  python3 _source/gen.py .
"""

SITE = {
    "domain": "https://ishatnwest.org",
    "name_en": "Isha Yoga West",
    "name_ta": "ஈஷா யோகா மேற்கு மண்டலம்",
    # Fallback phone/WhatsApp for centres without their own number. CHECK BEFORE GOING LIVE.
    "phone": "8300092000",
    "whatsapp": "918300092000",
    # Google Apps Script web-app URL that writes inquiries to the Google Sheet (see _source/apps-script.gs)
    "form_endpoint": "https://script.google.com/macros/s/AKfycbxfWO2PWYzjTClSgkYhxpYmt3l0yxhT76M2uHxDMPGKPIKDesjHrHn_ZRXTR7rAnRV-RA/exec",
    # The "Isha Yoga West" Google Sheet (programs, inquiries, volunteers) – owned by the Isha Google account
    "sheet_id": "1Llw5NQfN5Ia4BVX-nKRLVECFHlb9SFVrqbI2CpFUj0Y",
    "gtag": "G-8YW2S4BN0N",                                    # e.g. G-XXXXXXX or GTM-XXXX (optional)
}

# ---------------------------------------------------------------------------
# CENTRES
# kind: "permanent" = own building + Google listing; "hall" = programs held in a hall/mandapam
# kw_en / kw_ta: target search phrases found in Google search suggestions (Nov 2026 research)
# ---------------------------------------------------------------------------
CENTRES = [
    # ---------------- Erode district ----------------
    dict(listing="Isha Yoga Information Center, Erode", slug="erode", en="Erode", ta="ஈரோடு", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="permanent",
         phone="8300092000",
         address_ta="339/2, அருண் காம்ப்ளக்ஸ், சவிதா சிக்னல் அருகில், கைக்கோளர் தோட்டம், ஈரோடு 638001",
         address_en="339/2, Arun Complex, near Savitha Signal, Kaikolar Thottam, Erode, Tamil Nadu 638001",
         lat=11.3400831, lng=77.7187977, maps="https://www.google.com/maps/place/?q=place_id:ChIJs6IFAFpvqTsRkYEonpXrKLA",
         near_ta=["சூரம்பட்டி", "வீரப்பன்சத்திரம்", "கருங்கல்பாளையம்", "திண்டல்", "பழையபாளையம்", "சித்தோடு"],
         kw_en=["isha yoga center erode", "isha yoga erode", "yoga classes in erode", "meditation classes in erode", "isha foundation erode"],
         kw_ta=["ஈஷா யோகா ஈரோடு", "ஈரோடு யோகா வகுப்பு", "ஈஷா யோகா பயிற்சி வகுப்புகள்"]),
    dict(slug="perundurai", en="Perundurai", ta="பெருந்துறை", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="hall",
         near_ta=["சிப்காட்", "விஜயமங்கலம்", "சென்னிமலை", "ஈங்கூர்"], nearest="erode",
         kw_en=["yoga classes in perundurai", "perundurai yoga centre", "isha yoga perundurai"],
         kw_ta=["பெருந்துறை யோகா வகுப்பு", "ஈஷா யோகா பெருந்துறை"]),
    dict(slug="bhavani", en="Bhavani", ta="பவானி", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="hall",
         near_ta=["குமாரபாளையம்", "கவுந்தப்பாடி", "அம்மாபேட்டை", "சித்தோடு"], nearest="pallipalayam",
         kw_en=["yoga classes in bhavani", "yoga class in bhavani", "isha yoga bhavani"],
         kw_ta=["பவானி யோகா வகுப்பு", "ஈஷா யோகா பவானி"]),
    dict(slug="sathyamangalam", en="Sathyamangalam", ta="சத்தியமங்கலம்", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="permanent",
         aliases=["sathy", "சத்தி"], phone=None, address_ta=None, address_en=None, lat=None, lng=None, maps=None,
         near_ta=["புஞ்சை புளியம்பட்டி", "பவானிசாகர்", "கோபி சாலை"],
         kw_en=["yoga classes in sathyamangalam", "sathyamangalam yoga centre", "isha yoga sathyamangalam", "isha sathy"],
         kw_ta=["சத்தியமங்கலம் யோகா வகுப்பு", "ஈஷா யோகா சத்தியமங்கலம்"]),
    dict(listing="Isha Yoga Center, Gobichettipalayam", slug="gobichettipalayam", en="Gobichettipalayam", ta="கோபிசெட்டிபாளையம்", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="permanent",
         aliases=["gobi", "கோபி"], phone="8300056000",
         address_ta="சி.கே.எஸ். நகர், கோபிசெட்டிபாளையம் 638452",
         address_en="CKS Nagar, Gobichettipalayam, Tamil Nadu 638452",
         lat=11.4533679, lng=77.4243458, maps="https://www.google.com/maps/place/?q=place_id:ChIJq84XpoQ9qTsRnZvXcceJqPQ",
         near_ta=["நம்பியூர்", "டி.என்.பாளையம்", "கொளப்பலூர்", "கொடிவேரி"],
         kw_en=["isha yoga center gobichettipalayam", "isha yoga gobichettipalayam", "yoga classes in gobichettipalayam", "isha gobi"],
         kw_ta=["ஈஷா யோகா கோபி", "கோபி யோகா வகுப்பு"]),
    dict(slug="anthiyur", en="Anthiyur", ta="அந்தியூர்", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="hall",
         near_ta=["அத்தாணி", "பர்கூர்", "அம்மாபேட்டை", "வெள்ளித்திருப்பூர்"], nearest="gobichettipalayam",
         kw_en=["yoga classes in anthiyur", "isha yoga anthiyur"],
         kw_ta=["அந்தியூர் யோகா வகுப்பு", "ஈஷா யோகா அந்தியூர்"]),
    dict(slug="kodumudi", en="Kodumudi", ta="கொடுமுடி", district="Erode", district_ta="ஈரோடு மாவட்டம்", kind="hall",
         near_ta=["சிவகிரி", "ஊஞ்சலூர்"], nearest="velayuthampalayam",
         kw_en=["yoga classes in kodumudi", "isha yoga kodumudi"],
         kw_ta=["கொடுமுடி யோகா வகுப்பு", "ஈஷா யோகா கொடுமுடி"]),
    # ---------------- Tiruppur district ----------------
    dict(slug="vellakoil", en="Vellakoil", ta="வெள்ளகோவில்", district="Tiruppur", district_ta="திருப்பூர் மாவட்டம்", kind="hall",
         near_ta=["முத்தூர்", "மூலனூர்", "காங்கேயம்", "தாராபுரம்"], nearest="velayuthampalayam",
         kw_en=["yoga classes in vellakoil", "isha yoga vellakoil"],
         kw_ta=["வெள்ளகோவில் யோகா வகுப்பு", "ஈஷா யோகா வெள்ளகோவில்"]),
    dict(slug="kangeyam", en="Kangeyam", ta="காங்கேயம்", district="Tiruppur", district_ta="திருப்பூர் மாவட்டம்", kind="hall",
         aliases=["kangayam"], near_ta=["சிவன்மலை", "ஊதியூர்", "நத்தக்காடையூர்", "வெள்ளகோவில்", "தாராபுரம்"], nearest="erode",
         kw_en=["yoga classes in kangayam", "isha yoga kangeyam"],
         kw_ta=["காங்கேயம் யோகா வகுப்பு", "ஈஷா யோகா காங்கேயம்"]),
    # ---------------- Karur district ----------------
    dict(slug="karur", en="Karur", ta="கரூர்", district="Karur", district_ta="கரூர் மாவட்டம்", kind="hall",
         near_ta=["தாந்தோன்றிமலை", "காந்திகிராமம்", "புகளூர்"], nearest="velayuthampalayam",
         kw_en=["isha yoga center karur", "isha yoga karur", "yoga classes in karur", "meditation classes in karur", "isha foundation karur"],
         kw_ta=["ஈஷா யோகா கரூர்", "கரூர் யோகா வகுப்பு"]),
    dict(listing="Isha Yoga Center, Velayuthampalayam", slug="velayuthampalayam", en="Velayuthampalayam", ta="வேலாயுதம்பாளையம்", district="Karur", district_ta="கரூர் மாவட்டம்", kind="permanent",
         aliases=["pugalur", "புகளூர்"], phone="9789549512",
         address_ta="தேசிய நெடுஞ்சாலை 44, புகளூர், வேலாயுதம்பாளையம் 639117",
         address_en="NH 44, Pugalur, Velayuthampalayam, Tamil Nadu 639117",
         lat=11.0823503, lng=78.0072376, maps="https://www.google.com/maps/place/?q=place_id:ChIJo2pOWp4rqjsRkxpr-x2GC4c",
         near_ta=["புகளூர்", "பரமத்தி வேலூர்", "கரூர்", "கொடுமுடி"],
         kw_en=["isha yoga center velayuthampalayam", "isha yoga pugalur", "yoga classes in velayuthampalayam"],
         kw_ta=["ஈஷா யோகா வேலாயுதம்பாளையம்", "புகளூர் யோகா வகுப்பு"]),
    # ---------------- Namakkal district ----------------
    dict(listing="Isha yoga center, Namakkal", slug="namakkal", en="Namakkal", ta="நாமக்கல்", district="Namakkal", district_ta="நாமக்கல் மாவட்டம்", kind="permanent",
         phone=None,
         address_ta="கே.கே. நகர், நாமக்கல் 637001", address_en="K K Nagar, Namakkal, Tamil Nadu 637001",
         lat=11.2094626, lng=78.1642136, maps="https://www.google.com/maps/place/?q=place_id:ChIJGWBcuzvPqzsRvdK-PeVFw7M",
         near_ta=["மோகனூர்", "சேந்தமங்கலம்", "பரமத்தி", "புதுச்சத்திரம்"],
         kw_en=["isha yoga center namakkal", "isha yoga namakkal", "isha yoga namakkal contact number", "yoga classes in namakkal", "meditation class in namakkal"],
         kw_ta=["ஈஷா யோகா நாமக்கல்", "நாமக்கல் யோகா வகுப்பு"]),
    dict(slug="rasipuram", en="Rasipuram", ta="ராசிபுரம்", district="Namakkal", district_ta="நாமக்கல் மாவட்டம்", kind="hall",
         near_ta=["வெண்ணந்தூர்", "நாமகிரிப்பேட்டை", "ஆண்டகளூர் கேட்"], nearest="namakkal",
         kw_en=["isha yoga center rasipuram", "isha yoga rasipuram", "yoga classes in rasipuram"],
         kw_ta=["ஈஷா யோகா ராசிபுரம்", "ராசிபுரம் யோகா வகுப்பு"]),
    dict(slug="tiruchengode", en="Tiruchengode", ta="திருச்செங்கோடு", district="Namakkal", district_ta="நாமக்கல் மாவட்டம்", kind="hall",
         aliases=["thiruchengode"], near_ta=["மல்லசமுத்திரம்", "எலச்சிபாளையம்", "சங்ககிரி", "பள்ளிபாளையம்"], nearest="pallipalayam",
         kw_en=["isha yoga tiruchengode", "yoga classes in tiruchengode", "tiruchengode yoga centre"],
         kw_ta=["ஈஷா யோகா திருச்செங்கோடு", "திருச்செங்கோடு யோகா வகுப்பு"]),
    dict(listing="Isha Yoga Pallipalayam", slug="pallipalayam", en="Pallipalayam", ta="பள்ளிபாளையம்", district="Namakkal", district_ta="நாமக்கல் மாவட்டம்", kind="permanent",
         phone="7010692011",
         address_ta="4/1, தில்லை நகர் 1வது தெரு, ஆர்.வி. மருத்துவமனை பின்புறச் சாலை, பள்ளிபாளையம் 638008",
         address_en="4/1, Thilai Nagar 1st Street, RV Hospital Backside Road, Pallipalayam, Tamil Nadu 638008",
         lat=11.3702749, lng=77.7422341, maps="https://www.google.com/maps/place/?q=place_id:ChIJM4eoE6ppqTsRLZnSbOv21Xk",
         own_site="https://ishayogapallipalayam.github.io/",
         near_ta=["குமாரபாளையம்", "வெப்படை", "ஈரோடு", "திருச்செங்கோடு"],
         kw_en=["isha yoga pallipalayam", "yoga classes in pallipalayam"],
         kw_ta=["ஈஷா யோகா பள்ளிபாளையம்", "இலவச யோகா பயிற்சி"]),
    # ---------------- Salem district ----------------
    dict(listing="Isha Yoga Center, Salem", slug="salem", en="Salem", ta="சேலம்", district="Salem", district_ta="சேலம் மாவட்டம்", kind="permanent",
         phone="8300045000",
         address_ta="கௌ கௌ காம்ப்ளக்ஸ், 10/4B, அத்வைத ஆசிரம சாலை, ஃபேர்லேண்ட்ஸ், சேலம் 636004",
         address_en="Gou Gou Complex, 10/4B, Advaitha Ashram Rd, Fairlands, Salem, Tamil Nadu 636004",
         lat=11.6742396, lng=78.1415795, maps="https://www.google.com/maps/place/?q=place_id:ChIJQRxgIEXwqzsRSZIVpN8hyCg",
         near_ta=["ஃபேர்லேண்ட்ஸ்", "அழகாபுரம்", "ஹஸ்தம்பட்டி", "ஸ்வர்ணபுரி", "அம்மாப்பேட்டை", "சீலநாயக்கன்பட்டி", "ஏற்காடு"],
         kw_en=["isha yoga center salem", "isha yoga classes in salem", "yoga classes in salem", "free yoga class in salem", "meditation classes in salem", "isha foundation salem"],
         kw_ta=["ஈஷா யோகா சேலம்", "சேலம் யோகா வகுப்பு", "ஈஷா யோகா சென்டர்"]),
    dict(slug="salem-swarnapuri", en="Salem – Swarnapuri", ta="சேலம் – ஸ்வர்ணபுரி", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["swarnapuri"], near_ta=["ஃபேர்லேண்ட்ஸ்", "அழகாபுரம்", "ஹஸ்தம்பட்டி"], nearest="salem",
         kw_en=["yoga classes in swarnapuri salem", "isha yoga swarnapuri"],
         kw_ta=["ஸ்வர்ணபுரி யோகா வகுப்பு"]),
    dict(slug="salem-steel-plant", en="Salem – Steel Plant", ta="சேலம் – உருக்காலை", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["steel plant", "salem steel"], near_ta=["உருக்காலை குடியிருப்பு", "கருப்பூர்", "ஓமலூர் சாலை"], nearest="salem",
         kw_en=["yoga classes salem steel plant", "isha yoga salem steel plant"],
         kw_ta=["சேலம் உருக்காலை யோகா வகுப்பு"]),
    dict(slug="salem-gugai", en="Salem – Gugai", ta="சேலம் – குகை", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["gugai", "kugai"], near_ta=["கிச்சிப்பாளையம்", "தாதகாப்பட்டி", "செவ்வாய்பேட்டை"], nearest="salem",
         kw_en=["yoga classes in gugai salem", "isha yoga gugai"],
         kw_ta=["குகை யோகா வகுப்பு"]),
    dict(slug="salem-shevapet", en="Salem – Shevapet", ta="சேலம் – செவ்வாய்பேட்டை", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["shevvapet", "sevvaipet", "shevapet"], near_ta=["சேலம் டவுன்", "குகை", "கடைவீதி"], nearest="salem",
         kw_en=["yoga classes in shevapet salem", "isha yoga shevapet"],
         kw_ta=["செவ்வாய்பேட்டை யோகா வகுப்பு"]),
    dict(slug="sankagiri", en="Sankagiri", ta="சங்ககிரி", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["sankari"], near_ta=["இடைப்பாடி", "மகுடஞ்சாவடி", "திருச்செங்கோடு"], nearest="pallipalayam",
         kw_en=["yoga classes in sankagiri", "isha yoga sankagiri"],
         kw_ta=["சங்ககிரி யோகா வகுப்பு", "ஈஷா யோகா சங்ககிரி"]),
    dict(listing="Isha Yoga Centre, Kunjandiyur", slug="kunjandiyur", en="Kunjandiyur", ta="குஞ்சாண்டியூர்", district="Salem", district_ta="சேலம் மாவட்டம்", kind="permanent",
         aliases=["kunchandiyur"], phone=None,
         address_ta="குஞ்சாண்டியூர், பி.என். பட்டி 636404", address_en="Kunjandiyur, P.N. Patti, Tamil Nadu 636404",
         lat=11.8098668, lng=77.8566796, maps="https://www.google.com/maps/place/?q=place_id:ChIJu0HwgYyrrjsRTzrDF1si96M",
         near_ta=["மேட்டூர்", "பி.என். பட்டி", "மேச்சேரி", "கொளத்தூர்"],
         kw_en=["isha kunjandiyur", "isha yoga mettur", "yoga classes near mettur"],
         kw_ta=["ஈஷா யோகா குஞ்சாண்டியூர்", "மேட்டூர் யோகா வகுப்பு"]),
    dict(slug="mettur", en="Mettur", ta="மேட்டூர்", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         near_ta=["மேட்டூர் அணை", "கொளத்தூர்", "குஞ்சாண்டியூர்"], nearest="kunjandiyur",
         kw_en=["yoga classes in mettur", "isha yoga mettur"],
         kw_ta=["மேட்டூர் யோகா வகுப்பு", "ஈஷா யோகா மேட்டூர்"]),
    dict(slug="mecheri", en="Mecheri", ta="மேச்சேரி", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         near_ta=["மேட்டூர்", "ஓமலூர்", "ஜலகண்டாபுரம்", "நங்கவள்ளி"], nearest="kunjandiyur",
         kw_en=["yoga classes in mecheri", "isha yoga mecheri"],
         kw_ta=["மேச்சேரி யோகா வகுப்பு"]),
    dict(slug="jalakandapuram", en="Jalakandapuram", ta="ஜலகண்டாபுரம்", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["jalagandapuram"], near_ta=["நங்கவள்ளி", "ஓமலூர்", "மேச்சேரி"], nearest="kunjandiyur",
         kw_en=["yoga classes in jalakandapuram", "isha yoga jalakandapuram"],
         kw_ta=["ஜலகண்டாபுரம் யோகா வகுப்பு"]),
    dict(slug="attur-vazhapadi", en="Attur & Vazhapadi", ta="ஆத்தூர் & வாழப்பாடி", district="Salem", district_ta="சேலம் மாவட்டம்", kind="hall",
         aliases=["attur", "vazhapadi", "valapadi", "ஆத்தூர்", "வாழப்பாடி"], near_ta=["தலைவாசல்", "பெத்தநாயக்கன்பாளையம்", "ஏத்தாப்பூர்"], nearest="salem",
         kw_en=["yoga classes in attur salem", "isha yoga attur", "yoga classes in vazhapadi"],
         kw_ta=["ஆத்தூர் யோகா வகுப்பு", "வாழப்பாடி யோகா வகுப்பு"]),
]

# Salem area pages also link to the main Salem centre
DISTRICT_ORDER = ["Erode", "Tiruppur", "Karur", "Namakkal", "Salem"]
DISTRICT_TA = {"Erode": "ஈரோடு மாவட்டம்", "Tiruppur": "திருப்பூர் மாவட்டம்", "Karur": "கரூர் மாவட்டம்",
               "Namakkal": "நாமக்கல் மாவட்டம்", "Salem": "சேலம் மாவட்டம்"}

# ---------------------------------------------------------------------------
# PROGRAMS: normally entered in the Google Sheet ("Programs" tab) – see _source/SETUP.md.
# Entries here are added on top of the sheet (useful for testing). Remove each after it ends.
# Dates as YYYY-MM-DD. The site hides a program automatically once end date has passed.
# ---------------------------------------------------------------------------
PROGRAMS = [
    # dict(centre="erode", type="ie",
    #      start="2026-12-10", end="2026-12-16",
    #      batches_ta=["காலை 6:00 – 8:30", "மாலை 6:00 – 8:30"],
    #      venue_ta="[மண்டபத்தின் பெயர்], [தெரு], ஈரோடு",
    #      venue_en="[Hall name], [street], Erode",
    #      register=""),   # online registration link, if any; empty = inquiry form + call
]

PROGRAM_TYPES = {
    # key: ta = full Tamil name, short_ta = short name in lists, en = English name, days = default length (end = start + days - 1)
    "ie": dict(ta="ஈஷா யோகா 7 நாள் வகுப்பு (இன்னர் இன்ஜினியரிங்)", short_ta="ஈஷா யோகா – 7 நாள் வகுப்பு",
               en="Isha Yoga 7-day program (Inner Engineering)", days=7,
               desc_ta="ஷாம்பவி மஹாமுத்ரா க்ரியா தீட்சையுடன் கூடிய 7 நாள் ஈஷா யோகா வகுப்பு. தமிழில்."),
    "sathsang": dict(ta="சத்சங்கம் – மாதாந்திர தியான சத்சங்கம்", short_ta="சத்சங்கம்",
                     en="Sathsang (monthly meditation gathering)", days=1,
                     desc_ta="ஈஷா தியானிகள் ஒன்றுகூடும் மாதாந்திர சத்சங்கம் – தியானம், சத்குருவின் உரை, பகிர்வு."),
    "surya-kriya": dict(ta="சூர்ய க்ரியா வகுப்பு", short_ta="சூர்ய க்ரியா", en="Surya Kriya", days=1, free=False,
                        desc_ta="சத்குரு வழங்கும் சூர்ய க்ரியா – 21 படிநிலை ஹட யோகப் பயிற்சி (ஈஷா ஹட யோகா நிகழ்ச்சி)."),
    # The free yoga class in every West Zone town is Surya Shakti
    "surya-shakti": dict(ta="இலவச சூர்ய சக்தி யோகா வகுப்பு", short_ta="சூர்ய சக்தி", en="Surya Shakti", days=1, free=True,
                         desc_ta="இலவச சூர்ய சக்தி யோகா வகுப்பு – உடலை சூரியனுடன் ஒத்திசைவாக்கி வலிமையாக்கும் ஈஷா ஹட யோகப் பயிற்சி. 7 வயதுக்கு மேல்."),
    "upa-yoga": dict(ta="உப-யோகா வகுப்பு", short_ta="உப-யோகா", en="Upa Yoga", days=1,
                     desc_ta="அனைவரும் செய்யக்கூடிய எளிய உப-யோகா பயிற்சிகள்."),
    "yoga-namaskar": dict(ta="யோக நமஸ்காரம் வகுப்பு", short_ta="யோக நமஸ்காரம்", en="Yoga Namaskar", days=1,
                          desc_ta="முதுகுத்தண்டு, மூட்டுகளுக்கு நலம் தரும் யோக நமஸ்காரம் பயிற்சி."),
    "angamardana": dict(ta="அங்கமர்தனா வகுப்பு", short_ta="அங்கமர்தனா", en="Angamardana", days=1,
                        desc_ta="உடல் வலிமையும் உறுதியும் தரும் அங்கமர்தனா ஹட யோகப் பயிற்சி."),
    "bhuta-shuddhi": dict(ta="பூத சுத்தி வகுப்பு", short_ta="பூத சுத்தி", en="Bhuta Shuddhi", days=1,
                          desc_ta="ஐம்பூதங்களைச் சுத்திகரிக்கும் பூத சுத்தி பயிற்சி."),
    "intro": dict(ta="இலவச அறிமுக உரை", short_ta="இலவச அறிமுக உரை", en="Free introductory talk", days=1, free=True,
                  desc_ta="ஈஷா யோகா வகுப்பு பற்றிய இலவச அறிமுக உரை."),
    "other": dict(ta="ஈஷா நிகழ்ச்சி", short_ta="ஈஷா நிகழ்ச்சி", en="Isha event", days=1,
                  desc_ta="ஈஷா தன்னார்வலர்கள் நடத்தும் நிகழ்ச்சி."),
}

# English names of nearby areas (checked against OpenStreetMap, Nov 2026)
NEAR_EN = {'erode': ['Surampatti', 'Veerappanchatram', 'Karungalpalayam', 'Thindal', 'Palayapalayam', 'Chithode'], 'perundurai': ['SIPCOT', 'Vijayamangalam', 'Chennimalai', 'Ingur'], 'bhavani': ['Komarapalayam (Kumarapalayam)', 'Kavundapadi', 'Ammapettai', 'Chithode'], 'sathyamangalam': ['Punjai Puliampatti', 'Bhavanisagar'], 'gobichettipalayam': ['Nambiyur', 'T.N. Palayam', 'Kolappalur', 'Kodiveri'], 'anthiyur': ['Athani', 'Bargur', 'Ammapettai', 'Vellithiruppur'], 'kodumudi': ['Sivagiri', 'Unjalur'], 'vellakoil': ['Muthur', 'Mulanur', 'Kangeyam', 'Dharapuram'], 'kangeyam': ['Sivanmalai', 'Uthiyur', 'Nathakadaiyur', 'Vellakoil', 'Dharapuram'], 'karur': ['Thanthonrimalai', 'Gandhigramam', 'Pugalur'], 'velayuthampalayam': ['Pugalur', 'Paramathi Velur', 'Karur', 'Kodumudi'], 'namakkal': ['Mohanur', 'Sendamangalam', 'Paramathi', 'Puduchatram'], 'rasipuram': ['Vennandur', 'Namagiripettai', 'Andagalur Gate'], 'tiruchengode': ['Mallasamudram', 'Elachipalayam', 'Sankagiri', 'Pallipalayam'], 'pallipalayam': ['Komarapalayam (Kumarapalayam)', 'Veppadai', 'Erode', 'Tiruchengode'], 'salem': ['Fairlands', 'Alagapuram', 'Hasthampatti', 'Swarnapuri', 'Ammapet', 'Seelanaickenpatti', 'Yercaud'], 'salem-swarnapuri': ['Fairlands', 'Alagapuram', 'Hasthampatti'], 'salem-steel-plant': ['Steel Plant township', 'Karuppur', 'Omalur Road'], 'salem-gugai': ['Kitchipalayam', 'Dadagapatti', 'Shevapet'], 'salem-shevapet': ['Salem Town', 'Gugai', 'Kadai Veedhi'], 'sankagiri': ['Edappadi', 'Magudanchavadi', 'Tiruchengode'], 'kunjandiyur': ['Mettur', 'P.N. Patti', 'Mecheri', 'Kolathur'], 'mettur': ['Mettur Dam', 'Kolathur', 'Kunjandiyur'], 'mecheri': ['Mettur', 'Omalur', 'Jalakandapuram', 'Nangavalli'], 'jalakandapuram': ['Nangavalli', 'Omalur', 'Mecheri'], 'attur-vazhapadi': ['Attur', 'Vazhapadi', 'Thalaivasal', 'Pethanaickenpalayam', 'Ethapur']}
