#!/usr/bin/env python3
"""Build the Huskron homepage in all languages from the approved English page.

python3 build.py site     -> ../site/        production paths (/es/, /fr/ ...)
python3 build.py preview  -> ../preview/     relative paths, for the artifact preview
"""
import html, importlib, json, os, re, sys
from pathlib import Path
from babel import Locale
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../products"))
import dk
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../pages"))
import firma
import meta as head_meta   # title and description limits, share image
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
            ("BOOST3200Z",144,"walnut-separator-boost3200z",6386,0),("5200E",146,"nut-dryer-5200e",7562,0),("MAGNUM 2",148,"horizontal-walnut-huller-magnum-2",8402,0),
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
        for en, tr in dk.HOME[lang].items():   # new texts of the foundry design
            en_ = html.escape(en, quote=False)
            body, c1 = re.subn(r">(\s*)" + re.escape(en_) + r"(\s*)<", lambda m: ">" + m.group(1) + html.escape(tr, quote=False) + m.group(2) + "<", body)
            body, c2 = re.subn(r'(alt=")' + re.escape(html.escape(en)) + '"', lambda m: m.group(1) + html.escape(tr) + '"', body)
            assert c1 + c2, (lang, en)
        for n in sorted(d["T"], key=lambda k: -len(STR[k - 1])):
            en = STR[n - 1]
            tr = d["T"][n]
            body = re.sub(r">(\s*)" + re.escape(en) + r"(\s*)<", lambda m: ">" + m.group(1) + html.escape(tr, quote=False) + m.group(2) + "<", body)
            body = re.sub(r'((?:alt|data-alt|placeholder|aria-label|data-p)=")' + re.escape(en) + '"', lambda m: m.group(1) + html.escape(tr) + '"', body)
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
    if lang in ("ru", "ar"): body = re.sub(r'(<i style="width:[\d.]+%">[\d,.]+) L</i>', "\\1\u00a0" + {"ru": "л", "ar": "لتر"}[lang] + "</i>", body)
    # one currency per language: only the English page has the USD/EUR switch (Turkish: tools/tl_pass.py)
    if lang in ("es", "fr", "it", "ru", "ar"):
        body, k = re.subn(r'<span class="seg" role="group".*?</button></span>', f'<bdi dir="ltr">{"EUR" if money.is_eur(lang) else "USD"}</bdi>', body, flags=re.S)
        assert k == 1, lang
        if money.is_eur(lang): body = body.replace('M12 3v18M17 7H9.5a3 3 0 0 0 0 6h5a3 3 0 0 1 0 6H6', 'M18 6.5A7 7 0 1 0 18 17.5M4 10.5h9M4 13.5h8')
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
        head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(head_meta.fit_title(meta['title']))}</title>", head)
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
    assert "<!--share-->" in head
    head = head.replace("<!--share-->", head_meta.share(head_meta.BRAND_IMG, head_meta.brand_alt(lang)))
    # fonts per script (self-hosted)
    pre_, faces = _faces(lang)
    assert "<!--fonts-->" in head
    head = head.replace("<!--fonts-->", pre_).replace("<style>\n", "<style>\n" + faces, 1)
    head = head.replace("</style>", EXTRA_CSS.get(lang, "") + f"\n:root{{--hs:{HS[lang][0]}vw;--hsm:{HS[lang][1]}vw}}\n@media(max-width:{NAV[lang]}px){{.hd nav{{display:none}}.mm{{display:block}}.tools{{margin-inline-start:auto!important}}}}\n</style>", 1)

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
        {"@type": "Organization", "@id": f"{BASE}/#org", "name": "Huskron", "url": f"{BASE}/", "logo": f"{BASE}/logo.png", "slogan": "Agricultural Industry", "parentOrganization": firma.LD,
         "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "sales@huskron.com", "availableLanguage": LANGS}},
        {"@type": "WebSite", "@id": f"{BASE}/#site", "url": f"{BASE}/", "name": "Huskron", "publisher": {"@id": f"{BASE}/#org"}, "inLanguage": lang},
        {"@type": "ItemList", "name": text(lang, 100, d), "itemListElement": items},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": text(lang, q, d), "acceptedAnswer": {"@type": "Answer", "text": text(lang, a, d)}} for q, a in faq]}]}
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False) + "\n</script>", head, flags=re.S)
    return head + body


# self-hosted fonts (i18n/static/fonts): the files each language needs, the two preloaded first
_LAT = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-200B,U+2012-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"
_EXT = "U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0,U+2113"
_CYR = "U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116"
_ARA = "U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC"
def _faces(lang):
    D, B = "Big Shoulders Display", "Barlow"
    if lang == "ru":
        L = [("Sofia Sans Extra Condensed", w, f"sofiaxc-{s}-{w}", r) for w in (900, 800) for s, r in (("cyrillic", _CYR), ("latin", _LAT))]
        L += [("Sofia Sans", w, f"sofia-{s}-{w}", r) for w in (500, 600) for s, r in (("cyrillic", _CYR), ("latin", _LAT))]
        pre = ["sofiaxc-cyrillic-900", "sofia-cyrillic-500"]
    else:
        L = [(D, w, f"bsd-{s}-{w}", r) for w in (900, 800) for s, r in (("latin", _LAT), ("latin-ext", _EXT))]
        L += [(B, w, f"barlow-{s}-{w}", r) for w in (500, 600) for s, r in (("latin", _LAT), ("latin-ext", _EXT))]
        pre = ["bsd-latin-900", "barlow-latin-500"]
        if lang == "ar":
            L += [("Changa", "800 900", "changa-800", _ARA)] + [("IBM Plex Sans Arabic", w, f"plexar-{w}", _ARA) for w in (500, 600)]
            pre = ["changa-800", "plexar-500"]
    css = "".join(f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url(/fonts/{n}.woff2) format('woff2');unicode-range:{r}}}\n" for f, w, n, r in L)
    # until the narrow heading font arrives: Arial/Roboto at its width, so headings keep their line count (no layout shift)
    if lang != "ar": css += f"@font-face{{font-family:HkD;src:local('Arial Bold'),local('Arial-BoldMT'),local('Liberation Sans Bold'),local('Roboto Bold'),local('Roboto');size-adjust:{65 if lang == 'ru' else 73}%}}\n"
    return "".join(f'<link rel="preload" href="/fonts/{n}.woff2" as="font" type="font/woff2" crossorigin>' for n in pre), css

# hero headline size: vw that lets the longest line of each language fill the screen
HS = {"en": (18.5, 21.4), "es": (18.5, 22.3), "fr": (18.5, 24.3), "it": (18.5, 21.5), "tr": (18, 28), "ru": (21, 26.5), "ar": (21, 30)}   # desktop, phone
NAV = {"en": 1240, "es": 1370, "fr": 1330, "ar": 1200, "ru": 1300, "it": 1385, "tr": 1200}   # below this width the menu folds (measured)
_ACC = "/* room between the lines for accents, commas and the opening ¿ */\nh1,h2{line-height:1.17}"
EXTRA_CSS = {
    "ru": """/* Cyrillic: Sofia Sans Extra Condensed stands in for Big Shoulders, which has no Cyrillic */
:root{--d:'Sofia Sans Extra Condensed',HkD,Impact,sans-serif;--b:'Sofia Sans',system-ui,sans-serif}
h1,h2{line-height:1.12}.code{font-size:calc(var(--cs,50px)*1.12)}.price{font-size:42px}""",
    "tr": """/* room between the lines for Ş, Ç and İ */
h1,h2{line-height:1.2}.hero h1 .big{line-height:1.06}""",
    "es": _ACC, "fr": _ACC, "it": _ACC,
    "ar": """/* Arabic, right to left: Changa for headings, Plex Arabic for text; no letter-spacing, more line height */
:root{--d:'Big Shoulders Display',Changa,sans-serif;--b:Barlow,'IBM Plex Sans Arabic',system-ui,sans-serif}
h1,h2{line-height:1.36;letter-spacing:0!important}.hero h1 .big{line-height:1.12;letter-spacing:0}h2{font-size:clamp(38px,4.8vw,78px)}
.stage .n{line-height:1.3}.sz .pr,.res .p,.price,.stage em .pv,.count .pv{direction:ltr}.stage em .pv,.count .pv{display:inline-block}.price{text-align:right}.hx .cov{transform-origin:70% 50%}""",
}

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "site"
    langs = sys.argv[2:] or LANGS
    out = ROOT.parent / ("site" if mode == "site" else "preview")
    import shutil
    out.mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "static").iterdir():
        shutil.copytree(f, out / f.name, dirs_exist_ok=True) if f.is_dir() else shutil.copy(f, out / f.name)
    for lang in langs:
        p = out / ("index.html" if lang == "en" else f"{lang}/index.html")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(build(lang, mode), encoding="utf-8")
        print("wrote", p.relative_to(ROOT.parent))
