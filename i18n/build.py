#!/usr/bin/env python3
"""Build the Huskron homepage in all languages from the approved English page.

python3 build.py site     -> ../site/        production paths (/es/, /fr/ ...)
python3 build.py preview  -> ../preview/     relative paths, for the artifact preview
"""
import html, importlib, json, os, re, sys
from pathlib import Path
from babel import Locale
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../products"))
import money   # one rate and one formatter for all generators (ES/FR/IT in EUR, ECB daily rate)

ROOT = Path(__file__).resolve().parent
SRC = (ROOT.parent / "index.html").read_text(encoding="utf-8")
STR = (ROOT / "strings.txt").read_text(encoding="utf-8").split("\n")   # line n = STR[n-1]
LANGS = ["en", "es", "fr", "ar", "ru", "it", "tr"]
NAMES = {"en": "English", "es": "Español", "fr": "Français", "ar": "العربية", "ru": "Русский", "it": "Italiano", "tr": "Türkçe"}
BASE = "https://huskron.com"
LOCALES = {"en": "en_US", "es": "es_ES", "fr": "fr_FR", "ar": "ar_AR", "ru": "ru_RU", "it": "it_IT", "tr": "tr_TR"}

# alt text of each product image = translated card name
ALT = {266: 106, 267: 109, 268: 111, 269: 113, 270: 115, 271: 118, 272: 121, 273: 123, 274: 125, 275: 127,
       276: 129, 277: 131, 278: 137, 279: 140, 280: 142, 281: 144, 282: 146, 283: 148, 284: 150, 285: 152}
# JSON-LD product list: (sku, card-name line, slug, price, online)
_PJ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../dist/huskron-products-en.json')))
MAINIMG = {q['sku']: q['images'][0]['file'] for q in _PJ}
MAINIMG['VEGA'] = MAINIMG.get('HM600V'); MAINIMG['MAGNUM 2'] = MAINIMG.get('MAGNUM2')
PRODUCTS = [("CKS40",106,"walnut-huller-cks40",445,1),("CKS80D",109,"walnut-huller-cks80d",834,1),("Master350",111,"walnut-huller-master350",1882,1),
            ("K500",113,"nut-dryer-k500",707,1),("1300E",115,"nut-dryer-1300e",1980,1),("BOOST500Z",118,"nut-separator-boost500z",455,1),
            ("C200E",121,"walnut-grader-c200e",1938,1),("B130F",123,"hazelnut-grader-b130f",1021,1),("CKK50",125,"nut-cracker-ckk50",564,1),
            ("CFSET",127,"cracking-set-cfset",925,1),("HM600M",129,"tree-shaker-vibrope-master",668,1),("VEGA",131,"walnut-harvester-vega",834,1),
            ("BOOST1900Z",137,"walnut-separator-boost1900z",3080,0),("Nutmec280ED2",140,"walnut-huller-nutmec280ed2",3423,0),("BKS3000",142,"almond-huller-bks3000",3482,0),
            ("BOOST3200Z",144,"walnut-separator-boost3200z",6386,0),("5200E",146,"nut-dryer-5200e",7563,0),("MAGNUM 2",148,"horizontal-walnut-huller-magnum-2",8402,0),
            ("CKAPRO1",150,"walnut-cracking-line-ckapro1",13264,0),("MX20E",152,"nut-dryer-mx20e",15727,0)]
COUNTRIES = "AF DZ AR AM AU AZ BA BG BF CL EG FR GE GR IN IQ IT JO KZ KG LB MX MD MA PE PT RO RU SA RS ES SY TJ TN TR TM UA US UZ".split()

EN_NOTES = re.findall(r"\['[^']+','([^']+)',\d+,'", SRC)


def load(lang):
    if lang == "en":
        return dict(META=dict(locale="en_US", title=None, desc=None, og_title=None, og_desc=None), FROM="From",
                    JS=dict(add="Add to cart", added="Added", quote="Get quote",
                            none="No standard model for this choice. Ask us for a custom solution.",
                            preview="Preview only: on huskron.com this form will send your request to the sales team."),
                    T={}, NOTES=EN_NOTES)
    m = importlib.import_module(f"tr_{lang}")
    import ship_ov
    META = dict(m.META); META["desc"] = ship_ov.DESC[lang]
    return dict(META=META, FROM=m.FROM, JS=m.JS, T={**m.T, **ship_ov.OV[lang]}, NOTES=m.NOTES, OV=ship_ov.OV[lang])


def text(lang, n, d):
    """Translated text for strings.txt line n (raw, unescaped)."""
    if n in d.get("OV", {}):
        return d["OV"][n]
    if n in d["T"]:
        return d["T"][n]
    return html.unescape(STR[n - 1])


def page_url(lang):
    return f"{BASE}/" if lang == "en" else f"{BASE}/{lang}/"


def link(frm, to, mode):
    if mode == "site":
        return "/" if to == "en" else f"/{to}/"
    up = "" if frm == "en" else "../"
    return f"{up}index.html" if to == "en" else f"{up}{to}/index.html"


def build(lang, mode):
    d = load(lang)
    s = SRC
    head, body = s[: s.index("<body>")], s[s.index("<body>"):]

    # ---- countries in the form, localised and sorted
    loc = Locale.parse(lang)
    opts = sorted(((loc.territories.get(c, c), c) for c in COUNTRIES), key=lambda x: x[0])
    opt_html = "".join(f'<option value="{c}">{html.escape(n)}</option>' for n, c in opts)
    body = re.sub(r'(<option value="">Choose country</option>)(?:<option>[^<]*</option>)*?<option>Other</option>', lambda m: m.group(1) + opt_html + '<option value="other">Other</option>', body, count=1)

    # ---- body text nodes and attributes
    if lang != "en":
        for n in sorted(d["T"], key=lambda k: -len(STR[k - 1])):
            en = STR[n - 1]
            tr = d["T"][n]
            body = re.sub(r">(\s*)" + re.escape(en) + r"(\s*)<", lambda m: ">" + m.group(1) + html.escape(tr, quote=False) + m.group(2) + "<", body)
            body = re.sub(r'((?:alt|placeholder|aria-label|data-p)=")' + re.escape(en) + '"', lambda m: m.group(1) + html.escape(tr) + '"', body)
        for a, c in ALT.items():
            body = body.replace(f'alt="{STR[a - 1]}"', f'alt="{html.escape(text(lang, c, d))}"')
        body = re.sub(r">From (\$[\d,]+)<", lambda m: f">{d['FROM']} {m.group(1)}<", body)
        body = body.replace("<em>From <span class=\"pv\"", f"<em>{d['FROM']} <span class=\"pv\"")
        # finder notes
        notes = d["NOTES"]
        assert len(notes) == len(EN_NOTES), (lang, len(notes), len(EN_NOTES))
        it = iter(notes)
        body = re.sub(r"(\['[^']+',)'[^']+'(,\d+,')", lambda m: m.group(1) + "'" + next(it).replace("'", "\\'") + "'" + m.group(2), body)
        js = {k: v.replace("\\", "\\\\").replace("'", "\\'") for k, v in d["JS"].items()}
        body = body.replace("'Add to cart'", f"'{js['add']}'").replace("'Added'", f"'{js['added']}'")
        body = body.replace(">Get quote</a>", f">{html.escape(d['JS']['quote'], quote=False)}</a>")
        body = body.replace("No standard model for this choice. Ask us for a custom solution.", html.escape(d["JS"]["none"], quote=False))
        body = body.replace("Preview only: on huskron.com this form will send your request to the sales team.", js["preview"])
        body = body.replace("b.textContent='Added'", f"b.textContent='{js['added']}'")

    # currency: client rate, currency note and (ES/FR/IT) static euro prices from products/money.py
    body = money.set_curnote(money.set_js_rate(body), lang)
    if money.is_eur(lang):
        body = money.pv_static(body, lang)
        body = body.replace('data-cur="USD" aria-pressed="true"', 'data-cur="USD" aria-pressed="false"', 1).replace('data-cur="EUR" aria-pressed="false"', 'data-cur="EUR" aria-pressed="true"', 1)

    # internal links get the language prefix on the live site
    if lang != "en":
        # product and category pages exist in English only for now: keep those links unprefixed
        # product and category pages: link to this language only where a translation exists, else to English
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../products"))
        from avail import availability
        _pa, _ca = availability()
        allcats = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../products/cats.json"))))
        def _pref(m):
            parts = m.group(1).split("#")[0].split("/")
            if parts[0] == "products" and len(parts) > 1 and parts[1] not in _pa[lang]: return m.group(0)
            if parts[0] in allcats and parts[0] not in _ca[lang]: return m.group(0)
            return f'href="/{lang}/{m.group(1)}"'
        body = re.sub(r'href="/(?!/)(?!(?:es|fr|ar|ru|it|tr)/)([^"]*)"', _pref, body)
        if mode == "preview":
            pass
    # ---- language menu and footer links
    sel = "".join(f'<option value="{link(lang, l, mode)}"{" selected" if l == lang else ""}>{l.upper()}</option>' for l in LANGS)
    body = re.sub(r'<select class="lang" id="lang" aria-label="[^"]*">.*?</select>', lambda m: re.sub(r">.*</select>", ">" + sel + "</select>", m.group(0), flags=re.S), body, flags=re.S)
    foot = "".join(f'<li><a href="{link(lang, l, mode)}" hreflang="{l}" lang="{l}"{" dir=\"rtl\"" if l == "ar" else ""}>{NAMES[l]}</a></li>' for l in LANGS)
    # the English link may already carry this language's prefix (href="/es/") after the internal-link pass above
    body, nfoot = re.subn(r'(<h2>[^<]*</h2><ul>)<li><a href="/(?:[a-z]{2}/)?" hreflang="en".*?</ul>', lambda m: m.group(1) + foot + "</ul>", body, count=1, flags=re.S)
    assert nfoot == 1, (lang, "footer language list not found")

    body = body.replace('href="/" aria-label=', f'href="{link(lang, lang, mode)}" aria-label=')

    # ---- head
    meta = d["META"]
    if money.is_eur(lang):   # "from $177" in the meta texts -> euro amount at the same rate
        usd_re = re.compile(r"\$(\d[\d,]*)|(\d[\d,]*)\s?\$")
        meta = {k: (usd_re.sub(lambda m: money.price_txt(int((m.group(1) or m.group(2)).replace(",", "")), lang), v) if isinstance(v, str) else v) for k, v in meta.items()}
    if lang != "en":
        head = head.replace('<html lang="en" dir="ltr">', f'<html lang="{lang}" dir="{"rtl" if lang == "ar" else "ltr"}">')
        head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(meta['title'])}</title>", head)
        head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(meta["desc"])}">', head)
        head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(meta["og_title"])}">', head)
        head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(meta["og_desc"])}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{page_url(lang)}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{page_url(lang)}">', head)
    alts = "".join(f'<meta property="og:locale:alternate" content="{LOCALES[l]}">' for l in LANGS if l != lang)
    head = re.sub(r'<meta property="og:locale" content="[^"]*">(?:<meta property="og:locale:alternate" content="[^"]*">)+',
                  f'<meta property="og:locale" content="{meta["locale"]}">{alts}', head)
    head = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?)+',
                  "".join(f'<link rel="alternate" hreflang="{l}" href="{page_url(l)}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n', head, count=1)
    # fonts per script
    fonts = "family=Archivo:wght@600;800;900&family=Inter:wght@400;500;600;700;800;900"
    if lang == "ar":
        fonts += "&family=Noto+Kufi+Arabic:wght@400;500;600;700;800"
    head = re.sub(r"family=Archivo:wght@[^\"]+&display=swap", fonts + "&display=swap", head)
    bp = json.loads((ROOT / "header_bp.json").read_text())[lang] if (ROOT / "header_bp.json").exists() else None
    hdr = ""
    if bp:
        hdr = (f"\n/* header fit for this language (measured) */\n@media(max-width:{bp['bp_btn']}px){{.tools .btn{{display:none}}}}"
               f"\n@media(max-width:{bp['bp_wrap']}px){{.hd{{flex-wrap:wrap}}nav{{order:3;width:100%}}nav ul{{overflow-x:auto}}}}")
    head = head.replace("</style>", EXTRA_CSS.get(lang, "") + hdr + "\n</style>", 1)

    if mode == "preview":
        up = "" if lang == "en" else "../"
        for f in ("favicon.svg", "favicon.ico", "apple-touch-icon.png", "site.webmanifest"):
            head = head.replace(f'href="/{f}"', f'href="{up}{f}"')
    # ---- JSON-LD
    # product URLs in this page's language where the product page exists in it (same rule as the card links)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../products"))
    from avail import availability
    _pa = availability()[0]
    items = []
    for i, (sku, ln, slug, price, online) in enumerate(PRODUCTS):
        url = f"{BASE}/products/{slug}/" if lang == "en" or slug not in _pa[lang] else f"{BASE}/{lang}/products/{slug}/"
        o_price, o_cur = money.offer_price(price, lang)
        offer = {"@type": "Offer", "price": o_price, "priceCurrency": o_cur, "availability": "https://schema.org/InStock", "url": url}
        items.append({"@type": "ListItem", "position": i + 1, "item": {"@type": "Product", "name": text(lang, ln, d), "sku": sku,
                      "image": BASE + MAINIMG.get(sku, f"/images/products/{slug}.jpg"), "brand": {"@type": "Brand", "name": "Huskron"}, "url": url, "offers": offer}})
    faq = [(238, 239), (240, 241), (242, 243)]
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": f"{BASE}/#org", "name": "Huskron", "url": f"{BASE}/", "logo": f"{BASE}/logo.png", "slogan": "Agricultural Industry",
         "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "sales@huskron.com", "availableLanguage": LANGS}},
        {"@type": "WebSite", "@id": f"{BASE}/#site", "url": f"{BASE}/", "name": "Huskron", "publisher": {"@id": f"{BASE}/#org"}, "inLanguage": lang},
        {"@type": "ItemList", "name": text(lang, 100, d), "itemListElement": items},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": text(lang, q, d), "acceptedAnswer": {"@type": "Answer", "text": text(lang, a, d)}} for q, a in faq]}]}
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False) + "\n</script>", head, flags=re.S)
    return head + body


EXTRA_CSS = {
    "ru": """/* Cyrillic: Archivo has no Cyrillic glyphs, so headings use Inter */
:root[lang=ru] :is(h1,h2,h3,summary,.price,.kicker,.stage .n,.sz .nm,.sz .pr,.res .m,.res .p,.flow b,footer h2){font-family:Inter,system-ui,sans-serif;letter-spacing:-.01em}""",
    "ar": """/* Arabic, right to left */
:root[lang=ar] body,:root[lang=ar] :is(h1,h2,h3,summary,.price,.kicker,.stage .n,.sz .nm,.res .m,.flow b,footer h2,button,input,select,textarea,.btn){font-family:"Noto Kufi Arabic",Inter,system-ui,sans-serif;letter-spacing:0}
:root[lang=ar] h1{line-height:1.3}:root[lang=ar] h2{line-height:1.3}
:root[lang=ar] .wm,:root[lang=ar] .logo small,:root[lang=ar] .price,:root[lang=ar] .sz .pr,:root[lang=ar] .res .p{direction:ltr;font-family:Archivo,Inter,sans-serif}
:root[lang=ar] .logo{align-items:flex-start}
:root[lang=ar] .res .p,:root[lang=ar] .sz .pr,:root[lang=ar] .sz .how{text-align:left}
:root[lang=ar] .bar i{inset:0 0 0 auto;padding-inline-end:8px}
:root[lang=ar] .flow li:not(:last-child)::after{right:auto;left:-6px;transform:rotate(-135deg)}
:root[lang=ar] .linefig svg{direction:ltr}""",
}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "site"
    langs = sys.argv[2:] or LANGS
    out = ROOT.parent / ("site" if mode == "site" else "preview")
    import shutil
    out.mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, out / f.name) if out.exists() else None
    for lang in langs:
        p = out / ("index.html" if lang == "en" else f"{lang}/index.html")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(build(lang, mode), encoding="utf-8")
        print("wrote", p.relative_to(ROOT.parent))
