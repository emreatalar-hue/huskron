#!/usr/bin/env python3
"""Build product and category pages in every language that has translated content.
English comes from dist/huskron-products-en.json; other languages from desc_i18n/<lang>/*.json
({sku: {name, short, body, features, specs}}). A category page is built in a language only when all
of its products are translated there. Run after i18n/build.py site (reuses each language's header,
footer, cookie banner and quote form)."""
import csv, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "products")); sys.path.insert(0, os.path.join(ROOT, "i18n"))
from ui import UI
from cats_i18n import cat as catname, intro as catintro
from guides import GUIDE
from avail import LANGS, load_tr, slugify
import money
import dk
import meta as head_meta   # title and description limits, share image
import importlib

SITE = os.path.join(ROOT, "site"); BASE = "https://huskron.com"; E = html.escape
P = json.load(open(os.path.join(ROOT, "dist/huskron-products-en.json"), encoding="utf-8"))
URL = json.load(open(os.path.join(ROOT, "products/url_map.json")))
SRC = {r["SKU"]: r["Images"].split(",")[0].strip() for r in csv.DictReader(open(os.path.join(ROOT, "data/huskron-products-en.csv"), encoding="utf-8"))}
TR = {l: ({} if l == "en" else load_tr(l)) for l in LANGS}
SHIP = json.load(open(os.path.join(ROOT, "products/ship.json"), encoding="utf-8"))
# photos listed in the manifest that kadmec.com no longer serves (checked 2026-12-24)
GONE = {"multicracker50-conical-professional-walnut-almond-hazelnut-apricot-2.webp"} | {f"c10-pro-disc-system-electric-walnut-almond-hazelnut-cracker-{i}.webp" for i in (2, 3, 4)}
for p in P:
    p["leaf"] = p["category"].split(" > ")[-1]; p["top"] = p["category"].split(" > ")[0]
    p["cat_slug"] = slugify(p["leaf"]); p["url_slug"] = URL[p["sku"]]
    p["ship"] = SHIP[p["sku"]]
    p["images"] = [im for im in p["images"] if os.path.basename(im["file"]) not in GONE] or p["images"]
    k = {"C3": 1, "C3A": 3}.get(p["sku"])   # first photo without the Turkish text box
    if k: p["images"].insert(0, p["images"].pop(k))
    p["online"] = p["ship"]["mode"] == "order"
    d = p["ship"]; p["small"] = (d["desi"] is not None and d["desi"] <= 100) or d["src"] == "estimate-small"
BYCAT = {}
for p in P: BYCAT.setdefault(p["leaf"], []).append(p)
def has(p, l): return l == "en" or p["sku"] in TR[l]
def cat_has(leaf, l): return all(has(q, l) for q in BYCAT[leaf])
def pre(l): return "/" if l == "en" else f"/{l}/"
def purl(p, l): return f"{pre(l)}products/{p['url_slug']}/"
def curl(leaf, l): return f"{pre(l)}{BYCAT[leaf][0]['cat_slug']}/"

def content(p, l):
    if l == "en": return dict(name=p["name"], short=p["short"], body=p["body"], features=p["features"], specs=p["specs"])
    c = dict(TR[l][p["sku"]]); c["specs"] = [[a, b[:1].upper() + b[1:]] for a, b in c["specs"]]
    return c

# Product page titles are never cut inside the name (word cuts left titles ending in a preposition or a half noun
# phrase; text after a middle bracket often carries the product type). A long name may only lose bracket groups at
# its very END, e.g. "… Cracker Tool (Wooden Base Included)"; otherwise the full name is kept.
TITLE_MAX = 60
TRAIL = re.compile(r"\s\([^()]*\)$")
def tcut(t, n=TITLE_MAX):
    while len(t) > n:
        m = TRAIL.search(t)
        if not m or m.start() < 18: break
        t = t[:m.start()].rstrip()
    return t

PCSS = open(os.path.join(ROOT, "products/pcss.css")).read()
SC = json.load(open(os.path.join(ROOT, "data/scenes.json"), encoding="utf-8")); SCENES = set(SC["scenes"]); HERO = SC["hero"]
def bare(name, code):
    """Name without the model code it starts with; the code is printed above it."""
    m = re.match(r"[\s-]?".join(re.escape(ch) for ch in re.sub(r"[\s-]", "", code)) + r"(?![\w])[\s–,:-]*", name, re.I)
    rest = name[m.end():] if m else name
    return rest[:1].upper() + rest[1:] if len(rest) > 3 else name
def fit(text, wide, lang, cap=99):
    """Font size in vw so that the longest word of a heading fits `wide` vw (width of one capital: .44 em, Arabic .5)."""
    w = max(len(x) for x in re.split(r"[\s-]", text)); k = {"ar": .47, "ru": .47}.get(lang, .46)
    return min(cap, wide / (w * k))
UNIT = re.compile(r"(?<=\d)([\s\u00a0]?)(mm|cm³|см³|cc|cm|kg/h|kg|kW|m³|m²|m|ml|V|W|A|L|l|t|g|HP|hp|ch|CV|pcs|rpm|Вт|т|кг/ч|кг|мм|см|кВт|м|л|В|kg/sa|kg/saat)(?![\w])")
LATRUN = re.compile(r"(?:(?<![\w.,])\d+)?[A-Za-z][A-Za-z0-9 .+/&;-]*[A-Za-z0-9]|(?<![\w.,])\d+[A-Za-z](?![A-Za-z])")   # codes may start with a figure: 2600EMF, 1900Z
def iso(h, l):
    """Arabic pages: Latin model names keep their own direction inside right-to-left text (h: escaped text)."""
    return LATRUN.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', h) if l == "ar" else h
def ltr_(s, l):
    """Arabic pages: a value without Arabic letters (126 × 118 cm) reads left to right."""
    return f'<bdi dir="ltr">{E(s)}</bdi>' if l == "ar" and not re.search(r"[\u0600-\u06ff]", s) else E(s)
BRAND = re.compile(r"Vibrope|Stihl|Euromill|Grifo|Hitchmax|Kawasaki|Micron|Multicracker50|Pratiko|Fuji|ALPINA-CASTOR|Alpina-Castor|Jet Fix|Kriko20|Cikcik|Mini", re.I)
def brands(h): return BRAND.sub(lambda m: f'<span lang="en">{m.group(0)}</span>', h)   # Turkish capitals: VIBROPE, not VİBROPE
def lcu(s): return UNIT.sub(lambda m: ("\u00a0" if m.group(1) else "") + f'<span class="lc">{m.group(2)}</span>', E(s))   # units keep their case in capital headings
CHECK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
TRUCK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 6h11v10H2zM13 9h4l3 3v4h-7"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/></svg>'
LOC = {"en": "en_US"}

def strip_head(h):
    for pat in [r"<title>.*?</title>\n?", r'<meta name="description"[^>]*>\n?', r'<link rel="canonical"[^>]*>\n?', r'<link rel="alternate"[^>]*>\n?',
                r'<meta property="og:[^>]*>', r'<meta name="twitter:[^>]*>\n?', r'<script type="application/ld\+json">.*?</script>\n?', r'<meta name="robots"[^>]*>\n?']:
        h = re.sub(pat, "", h, flags=re.S)
    return h
def block(s, start, end):
    i = s.index(start); return s[i:s.index(end, i) + len(end)]

SHELL = {}
for l in LANGS:
    home = open(os.path.join(SITE, "" if l == "en" else l, "index.html"), encoding="utf-8").read()
    trm = importlib.import_module("tr_" + l) if l != "en" else None
    if trm: LOC[l] = trm.META["locale"]
    SHELL[l] = dict(
        html=re.search(r"<html[^>]*>", home).group(0),
        head=strip_head(home[:home.index("</head>")]).replace("</style>", PCSS + "</style>", 1),
        skip=block(home, '<a class="skip"', "</a>"),
        header=block(home, "<header>", "</header>"), footer=block(home, '<footer class="band">', "</footer>"),
        ck=home[home.index('<div class="ck"'): home.index('<div class="mbar">')], mbar=block(home, '<div class="mbar">', "</div>"),
        quote=re.sub(r'<h2 id="h-quote" data-alt="([^"]*)">[^<]*</h2>', r'<h2 id="h-quote">\1</h2>', block(home, '<section class="band" id="quote"', "</section>")),
        need=re.search(r'id="h-quote" data-alt="([^"]*)"', home).group(1),
        faq_h=re.search(r'<h2 id="h-faq">([^<]*)</h2>', home).group(1),
        curnote=re.search(r'<p class="curnote" hidden>.*?</p>', home).group(0),
        added=(trm.JS["added"] if trm else "Added"), preview=(trm.JS["preview"] if trm else "Preview only: on huskron.com this form will send your request to the sales team."))

def lang_links(sh, l, target):
    """target(lang) -> url of this page in that lang (or that lang's homepage)."""
    hd = re.sub(r'<option value="/(?:([a-z]{2})/)?"', lambda m: f'<option value="{target(m.group(1) or "en")}"', sh["header"])
    ft = re.sub(r'href="/(?:([a-z]{2})/)?" hreflang=', lambda m: f'href="{target(m.group(1) or "en")}" hreflang=', sh["footer"])
    return hd, ft

JS = open(os.path.join(ROOT, "products/page.js")).read()

def page(l, title, desc, canon, alts, ld, body, og_img=None, target=None, mbar=None, og_alt=None, og_type="website"):
    sh = SHELL[l]
    hd, ft = lang_links(sh, l, target)
    al = "".join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{u}">\n' for x, u in alts.items())
    if "en" in alts: al += f'<link rel="alternate" hreflang="x-default" href="{BASE}{alts["en"]}">\n'
    meta = (f"<title>{E(title)}</title>\n<meta name=\"description\" content=\"{E(desc)}\">\n<meta name=\"robots\" content=\"index, follow, max-image-preview:large\">\n"
            f"<link rel=\"canonical\" href=\"{canon}\">\n{al}"
            f'<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Huskron"><meta property="og:title" content="{E(title)}">'
            f'<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">' + head_meta.share(og_img or head_meta.BRAND_IMG, og_alt or head_meta.brand_alt(l))
            + f'<meta property="og:locale" content="{LOC[l]}">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<script>function hkImg(i){{var f=i.getAttribute("data-fb");if(f&&i.src!==f){{i.removeAttribute("data-fb");i.src=f}}else{{i.remove()}}}}function hkTh(i){{var l=i.closest("li"),u=l.parentNode;l.remove();if(u.children.length<2)u.remove()}}</script>\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>\n')
    head = sh["head"].replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + meta, 1)
    js = money.set_js_rate(JS).replace("__ADDED__", json.dumps(sh["added"], ensure_ascii=False)).replace("__PREVIEW__", json.dumps(sh["preview"], ensure_ascii=False))
    return (head.replace(re.search(r"<html[^>]*>", head).group(0), sh["html"]) + "</head>\n<body>\n" + sh["skip"] + "\n" + hd + "\n" + body
            + "\n</main>\n" + ft + "\n" + sh["ck"] + (mbar or sh["mbar"]) + "\n" + js + "\n</body>\n</html>\n")

def price_txt(u, l): return money.price_txt(u, l)   # ES/FR/IT: EUR at the daily ECB rate; other languages: USD
# WhatsApp number: single source in pages/build_pages.py (WA_NUMBER)
WA = re.search(r'^WA_NUMBER\s*=\s*"(\d{10,15})"', open(os.path.join(ROOT, "pages/build_pages.py"), encoding="utf-8").read(), re.M).group(1)
def imgtag(src, fb, alt, w, h, lazy):
    return (f'<img src="{E(src)}"' + (f' data-fb="{E(fb)}"' if fb else "") + f' alt="{E(alt)}" width="{w}" height="{h}"'
            + (' loading="lazy"' if lazy else ' fetchpriority="high"') + ' onerror="hkImg(this)">')
def addattrs(p, l):
    c = content(p, l)
    assert p["price_usd"], f'{p["sku"]}: products without a price get no cart button'
    usd = f'{p["price_usd"]:.0f}'
    desi = p["ship"]["desi"] if p["ship"]["desi"] is not None else ""
    return f' data-sku="{E(p["sku"])}" data-name="{E(c["name"])}" data-usd="{usd}" data-url="{purl(p, l)}" data-mode="{p["ship"]["mode"]}" data-desi="{desi}"'

DKSIZE = dk.SIZE
PARTS = {"KCP80F", "YC301AUC2", "YC301AUC4", "NANO1", "APT1", "NANO2", "NANOKB2", "NANO3", "XN1", "cikcik", "HMA100K", "HMA100", "X75S", "X75L", "KDM300EKO", "KDM505T", "KDM300", "ROCKET1", "ROCKET1B", "MGF1", "GMG1x"}
PART_CATS = {"Spare Parts & Accessories", "Trimmer Heads & Accessories", "Harvest Spare Parts"}
SHARE = {"Trimmer Heads & Accessories": "TOB201"}   # share image of a category whose first product does not represent it
LEAD = {"Weed Sprayers": ["SPD2", "NANO600", "SPD1", "NANOM2"]}   # shown first; then price order, attachments and parts last
def part(p): return p["sku"] in PARTS or p["leaf"] in PART_CATS or (p["leaf"] == "Inter-row Cultivators" and "Compatible" in p["name"])
def order(items, leaf=None):
    ld = LEAD.get(leaf, [])
    return sorted(items, key=lambda q: (ld.index(q["sku"]) if q["sku"] in ld else 99, part(q), q["price_usd"] is None, q["price_usd"] or 0))
def endtile(l): return f'<li class="endt"><a href="#quote"><b>{SHELL[l]["need"]}</b><span class="btn btn-line">{E(UI[l]["rq"])}</span></a></li>'
def card(p, l, idx=0, hl="h3"):
    """hl: heading level, h2 on category pages where the cards follow the h1 directly (same style, .card :is(h2,h3))."""
    U = UI[l]; c = content(p, l); u = purl(p, l)
    spec = next((b for _, b in c["specs"] if re.search(r"[^\W\d]", b)), "") if c["specs"] else ""   # a bare number says nothing without its label
    if p["price_usd"] is None:   # no list price: request a quote on the product page, never the cart
        buy = f'<p class="price pq">{E(U["pq"])}</p><a class="btn btn-line btn-sm rfq" href="{u}#quote">{E(U["rq"])}</a>'
    elif p["online"]:
        buy = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"], l)}</span><small>{E(U["incl"])}</small></p><button class="btn btn-acc btn-sm add" type="button"{addattrs(p, l)}>{E(U["add"])}</button>'
    else:
        buy = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"], l)}</span><small>{E(U["onquote"])}</small></p><button class="btn btn-line btn-sm add" type="button"{addattrs(p, l)}>{E(U["add_q"])}</button>'
    sku = p["sku"]; cut = dk.CUT.get(sku); cs = min(54, int(560 / max(9, len(sku)))); nm = bare(c["name"], sku)
    tone = cut[1] if cut else ("a" if idx % 7 == 4 else "d")
    if cut:
        w, h = DKSIZE[cut[0]]
        fig = f'<figure class="ph" data-sku="{E(sku)}" data-cut><img src="/images/dk/c-{cut[0]}.webp" alt="{E(c["name"])}" width="{w}" height="{h}" loading="lazy">'
    else: fig = f'<figure class="ph" data-sku="{E(sku)}">' + imgtag(p["images"][0]["file"], SRC.get(sku), c["name"], 400, 300, True)
    return (f'<li class="card" data-tone="{tone}"{" data-part" if part(p) else ""}>{fig}</figure><div class="cb"><{hl}><a href="{u}"><span class="code" lang="en" style="--cs:{cs}px">{E(sku)}</span> <span class="nm">{iso(E(nm), l)}</span></a></{hl}>'
            f'<p class="spec">{ltr_(spec, l)}</p><div class="buy">{buy}</div></div></li>')

def pack_block(p, l):
    d = p["ship"]
    if not d.get("show"): return ""
    U = UI[l]
    num = (lambda x: f"{x:,.2f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")) if l in ("es", "it", "tr", "fr", "ru") else (lambda x: f"{x:,.2f}")
    cm, kg, m3 = {"ru": ("см", "кг", "м³"), "ar": ("سم", "كغ", "م³")}.get(l, ("cm", "kg", "m³"))
    vol = d["L"] * d["W"] * d["H"] / 1e6
    rows = [(U["pack_t"], U["pkg"].get(d["pkg"], d["pkg"])), (U["pack_s"], f'{d["L"]} × {d["W"]} × {d["H"]} {cm}'),
            (U["pack_w"], f'{d["kg"]} {kg}'), (U["pack_v"], f'{num(vol)} {m3}')]
    return ('<div class="sheet" id="packaging"><table><caption>' + E(U["pack_h"]) + f' <span>{E(p["sku"])}</span></caption><tbody>'
            + "".join(f'<tr><th scope="row">{E(a)}</th><td>{ltr_(b, l)}</td></tr>' for a, b in rows) + "</tbody></table></div>")

def val(b, l="en"):
    """Specification value: short figures are printed huge, a figure followed by a bracket splits into figure and note."""
    m = re.fullmatch(r"([^()]{1,16}?)\s*\(([^()]+)\)", b)
    head, note = (m.group(1), m.group(2)) if m else (b, "")
    if len(head) <= 9 and re.search(r"\d", head): s = f'<span class="v1">{ltr_(head, l)}</span>'
    elif len(head) <= 18: s = f'<span class="v2">{ltr_(head, l)}</span>'
    else: return ltr_(b, l)
    return s + (f' <span class="nt">{E(note[:1].upper() + note[1:])}</span>' if note else "")

def cover(name, alt="", sizes="(max-width:700px) 60vw, 100vw", hi=False):
    """Background photo: dk:<scene> from /images/dk (two sizes) or a product photo file."""
    pr = ' fetchpriority="high"' if hi else ' loading="lazy"'
    if name.startswith("dk:"):
        n = name[3:]; return f'<img class="cov" src="/images/dk/{n}.webp" srcset="/images/dk/{n}-s.webp 760w, /images/dk/{n}.webp 1203w" sizes="{sizes}" alt="{E(alt)}" width="1203" height="903"{pr}>'
    return f'<img class="cov" src="/images/products/{E(name)}" alt="{E(alt)}" width="1200" height="1200"{pr} onerror="this.remove()">'

def product_page(p, l):
    U = UI[l]; c = content(p, l); sh = SHELL[l]
    canon = BASE + purl(p, l)
    alts = {x: purl(p, x) for x in LANGS if has(p, x)}
    imgs = p["images"]; alt = lambda i: c["name"] if i == 0 else f'{c["name"]} – {i + 1}'
    cut = dk.CUT.get(p["sku"])
    main = imgtag(imgs[0]["file"], SRC.get(p["sku"]), alt(0), 800, 600, False)
    if cut: main = f'<img class="cut" src="/images/dk/c-{cut[0]}.webp" alt="{E(alt(0))}" width="{DKSIZE[cut[0]][0]}" height="{DKSIZE[cut[0]][1]}" fetchpriority="high">'
    ghost = dk.BIG.get(p["sku"], p["sku"])
    if l == "ru": ghost = ghost.replace(" L", " л")
    elif l == "ar": ghost = ghost.replace(" L", "")
    gw = dk.width(ghost.replace("л", "L"), l); gs = min(22, 47.5 / gw); gm = min(34, 88 / gw)   # photo column on desktop, full width on phones
    shots = [im["file"] for im in imgs[1:] if os.path.basename(im["file"]) in SCENES][:3]
    prow = (f'<section class="prow{" p2" if len(shots) == 2 else ""}" aria-label="{E(dk.PAGE[l]["photos"])}">'
            + "".join(f'<img src="{E(s)}" alt="{E(c["name"])}" width="800" height="800" loading="lazy" onerror="this.remove()">' for s in shots) + "</section>") if len(shots) > 1 else ""
    G = dk.PAGE[l]; inside = ""
    if p["sku"] in ("Master350", "Master350S"):
        inside = (f'<section class="inside" aria-label="{E(G["inside"])}"><input type="radio" name="in" id="i1" checked aria-label="{E(G["h1"])}"><input type="radio" name="in" id="i2" aria-label="{E(G["h2"])}">'
                  f'<figure>{cover("dk:drum", G["inside"])}<label class="hot" for="i1" style="left:17%;top:46%" aria-hidden="true">+</label><label class="hot" for="i2" style="left:74%;top:70%" aria-hidden="true">+</label></figure>'
                  f'<div class="cap c1"><h2>{E(G["h1"])}</h2><p>{E(G["d1"])}</p></div><div class="cap c2"><h2>{E(G["h2"])}</h2><p>{E(G["d2"])}</p></div></section>')
    thumbs = ""
    if len(imgs) > 1:
        thumbs = '<ul class="thumbs">' + "".join(
            f'<li><button type="button" aria-current="{str(i == 0).lower()}" aria-label="{i + 1}">{i + 1}<img src="{E(im["file"])}" alt="{E(alt(i))}" width="152" height="116" loading="lazy" onerror="hkTh(this)"></button></li>'
            for i, im in enumerate(imgs[:8])) + "</ul>"
    facts = "".join(f"<div><dt>{E(a)}</dt><dd>{ltr_(b, l)}</dd></div>" for a, b in c["specs"][:4])
    if p["price_usd"] is None:   # no list price: quote form and WhatsApp instead of the cart
        pr = f'<p class="price pq">{E(U["pq"])}</p>'
        acts = (f'<a class="btn btn-acc rfq" href="#quote">{E(U["rq"])}</a>'
                f'<a class="btn btn-line" href="https://wa.me/{WA}" rel="noopener">{E(U["wa"])}</a>')
    elif p["online"]:
        pr = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"], l)}</span><small>{E(U["incl"])}</small></p>'
        acts = f'<button class="btn btn-acc add" type="button"{addattrs(p, l)}>{E(U["add"])}</button><a class="btn btn-line" href="#quote">{E(U["rq"])}</a>'
    else:
        pr = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"], l)}</span><small>{E(U["exw"])}</small></p>'
        acts = f'<button class="btn btn-acc add" type="button"{addattrs(p, l)}>{E(U["add_q"])}</button><a class="btn btn-line" href="{pre(l)}contact/#whatsapp">{E(U["wa"])}</a>'
    ship = f'<p class="ship">{TRUCK}<span>{E(U["ship_on"] if p["online"] else U["ship_q"])}</span></p>'
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>{val(b, l)}</td></tr>' for a, b in c["specs"])
    rel = sorted([q for q in BYCAT[p["leaf"]] if q is not p and has(q, l)], key=lambda q: abs((q["price_usd"] or 99999) - (p["price_usd"] or 99999)))[:4]
    related = ""
    if rel:
        see = f'<a class="btn btn-line btn-sm" href="{curl(p["leaf"], l)}">{E(U["all"].format(n=len(BYCAT[p["leaf"]])))}</a>' if cat_has(p["leaf"], l) else ""
        related = (f'<section class="band full rel" aria-labelledby="hr" style="padding-bottom:0"><div class="wrap"><div class="head"><h2 id="hr">{E(U["more"].format(cat=(catname(p["leaf"], l) if l == "en" else catname(p["leaf"], l).lower())))}</h2>{see}</div>'
                   f'</div><ul class="grid catgrid four" style="margin-top:40px">{"".join(card(q, l, i) for i, q in enumerate(rel))}</ul></section>')
    quote = sh["quote"].replace('id="qp"', f'id="qp" value="{E(c["name"])} ({E(p["sku"])})"', 1)
    offer = None
    if p["price_usd"] is not None:   # products without a price get no offers block
        price, cur = money.offer_price(p["price_usd"], l)
        offer = {"@type": "Offer", "url": canon, "priceCurrency": cur, "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition", "price": price}
    crumb_cat = [{"@type": "ListItem", "position": 2, "name": catname(p["leaf"], l), "item": BASE + curl(p["leaf"], l)}] if cat_has(p["leaf"], l) else []
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "@id": canon + "#product", "name": c["name"], "sku": p["sku"], "mpn": p["sku"], "description": c["short"],
         "category": catname(p["leaf"], l), "brand": {"@type": "Brand", "name": "Huskron"}, "image": [BASE + im["file"] for im in imgs[:8]], "url": canon,
         "additionalProperty": [{"@type": "PropertyValue", "name": a, "value": b} for a, b in c["specs"]], **({"offers": offer} if offer else {})},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + pre(l)}] + crumb_cat +
            [{"@type": "ListItem", "position": 2 + len(crumb_cat), "name": c["name"], "item": canon}]}]}
    crumbs = (f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{pre(l)}">{E(U["home"])}</a></li>'
              + (f'<li><a href="{curl(p["leaf"], l)}">{E(catname(p["leaf"], l))}</a></li>' if cat_has(p["leaf"], l) else "")
              + f'<li aria-current="page">{E(p["sku"])}</li></ol></nav>')
    body = f"""<main id="main">
<section class="ph0{"" if cut else " flat"}" aria-labelledby="h1" style="--gs:{gs:.1f}vw;--gm:{gm:.1f}vw">
 {crumbs}
 <p class="ghost" lang="en" aria-hidden="true">{E(ghost)}</p>
 <div class="pd">
 <div class="gal"><figure class="ph" id="gm" data-sku="{E(p['sku'])}">{main}</figure>{thumbs}</div>
 <div class="bb">
  <h1 id="h1">{iso(E(c["name"]), l) if l == "ar" else (brands(lcu(c["name"])) if l == "tr" else lcu(c["name"]))}</h1>
  <div class="model"><span>{E(U['model'])} {E(p['sku'])}</span><span class="stock">{E(U['stock'])}</span><span>{E(U['made'])}</span></div>
  <p class="sd">{E(c['short'])}</p>
  <div class="pbox">{pr}</div>
  {sh['curnote'] if p['price_usd'] is not None else ''}
  <div class="acts">{acts}</div>
  {ship}
  {'<dl class="facts">' + facts + '</dl>' if facts else ''}
  <ul class="trust">{''.join(f'<li>{E(t)}</li>' for t in ([U['trust'][0], U['trust'][2]] if part(p) else U['trust']))}</ul>
 </div>
</div></section>
{inside}
<section class="band" aria-labelledby="ho"><div class="wrap">
 <div class="ov"><div class="txt">{'<h2 id="ho">' + E(U['ov']) + '</h2>' if part(p) else '<p class="kicker">' + E(U['ov']) + '</p><h2 id="ho">' + (iso(E(U['ovh'].format(sku=p['sku'])), l)) + '</h2>'}{''.join(f'<p>{E(x)}</p>' for x in c['body'])}</div>
 <div><p class="kicker">{E(U['kf'])}</p><ul class="feat">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in c['features'])}</ul></div></div>
 <div class="sheet"><table><caption>{E(U['sheet'])} <span>{E(p['sku'])}</span></caption><tbody>{rows}</tbody></table></div>
 {pack_block(p, l)}
</div></section>
{prow}
{related}
{quote}"""
    title = TITLE[l][p["sku"]]
    desc = p["meta_description"].rstrip(" .") + "." if l == "en" else head_meta.product_desc(c["short"], l, p["sku"])
    target = lambda x: purl(p, x) if has(p, x) else pre(x)
    mbar = None
    if p["price_usd"] is not None:   # phones: the bar at the bottom sells this machine
        mbar = (f'<div class="mbar"><p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"], l)}</span></p>'
                f'<button class="btn btn-acc add" type="button"{addattrs(p, l)}>{E(U["add"])}</button></div>')
    return page(l, title, desc, canon, alts, ld, body, BASE + imgs[0]["file"], target, mbar, c["name"], "product")

# Product page titles: full name (or name without a trailing qualifier); variants that would share a title get the model code.
SUFFIX = " | Huskron"
def _titles(l):
    items = [p for p in P if has(p, l)]
    name = {p["sku"]: (p["name"] if l == "en" else content(p, l)["name"]) for p in items}
    b = {s: tcut(n) for s, n in name.items()}
    count = {}
    for t in b.values(): count[t.lower()] = count.get(t.lower(), 0) + 1
    full = {p["sku"]: (b[p["sku"]] + (" – " + p["sku"] if count[b[p["sku"]].lower()] > 1 else "")) + SUFFIX for p in items}
    return {s: head_meta.fit_title(t) for s, t in full.items()}
TITLE = {l: _titles(l) for l in LANGS}
# name -> title manifest, checked by tools/predeploy_check.py (a title may only drop trailing bracket groups)
json.dump({(f"{l}/" if l != "en" else "") + f"products/{p['url_slug']}/index.html":
           {"sku": p["sku"], "name": p["name"] if l == "en" else content(p, l)["name"], "title": TITLE[l][p["sku"]]}
           for l in LANGS for p in P if has(p, l)},
          open(os.path.join(ROOT, "dist/title-manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)

# "1 modelli" -> "1 modello": singular form for a category with a single model (Russian and Turkish texts need none)
ONE = {"en": ("1 models", "1 model"), "es": ("1 modelos", "1 modelo"), "fr": ("1 modèles", "1 modèle"),
       "it": ("1 modelli", "1 modello"), "ar": ("1 طرازًا", "طراز واحد")}
def counted(s, n, l):
    if l == "ar" and n == 2: return s.replace("2 طرازًا", "طرازان", 1)
    if l == "ar" and 3 <= n % 100 <= 10: return s.replace(f"{n} طرازًا", f"{n} طرازات", 1)   # 3–10 take the plural
    return s.replace(*ONE[l], 1) if n == 1 and l in ONE else s

def opening(l, h1, text, count, photo, kicker=""):
    """Photo opening of a category or list page: breadcrumb, giant title, intro, number of models."""
    ts = fit(h1, 88, l, {True: 14, False: 10.5}[len(h1) <= 18] if len(h1) <= 34 else 8)
    small = fit(h1, 88, l, 17 if len(h1) <= 18 else 14)
    return (f'<main id="main"><section class="hx cat" aria-labelledby="h1" style="--ts:clamp({min(44, small * 3.6):.0f}px,{ts:.1f}vw,{170 if len(h1) <= 34 else 120}px)">{cover(photo, hi=True) if photo else ""}<div class="in">'
            f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{pre(l)}">{E(UI[l]["home"])}</a></li><li aria-current="page">{E(h1)}</li></ol></nav>'
            + (f'<p class="kicker">{E(kicker)}</p>' if kicker else "") + f'<h1 id="h1">{E(h1)}</h1><p class="hp">{E(text)}</p><p class="count">{count}</p></div></section>\n')

def guide(leaf, l):
    """"How to choose" and questions of a category (products/guides.py): page block and the FAQPage data with the same text."""
    if leaf not in GUIDE: return "", []
    h, points, qa = GUIDE[leaf][l]; t = lambda x: iso(E(x), l)
    block = (f'<section class="band guide" aria-labelledby="hg"><div class="wrap"><h2 id="hg">{t(h)}</h2><div class="gp">'
             + "".join(f"<div><h3>{t(a)}</h3><p>{t(b)}</p></div>" for a, b in points)
             + f'</div><h2 id="hq">{SHELL[l]["faq_h"]}</h2><div class="faq">'
             + "".join(f'<details{" open" if i == 0 else ""}><summary><span>{t(q)}</span></summary><p>{t(a)}</p></details>' for i, (q, a) in enumerate(qa)) + "</div></div></section>")
    return block, [{"@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]

def cat_page(leaf, l):
    U = UI[l]; items = order(BYCAT[leaf], leaf)
    canon = BASE + curl(leaf, l); top = items[0]["top"]
    alts = {x: curl(leaf, x) for x in LANGS if cat_has(leaf, x)}
    sibs = sorted({q["leaf"] for q in P if q["top"] == top and cat_has(q["leaf"], l)}, key=lambda s: (s != leaf, catname(s, l)))   # the open category first, so phones show it
    sub = ""
    if len(sibs) > 1:
        sub = '<nav class="subnav" aria-label="' + E(catname(top, l)) + '">' + "".join(
            f'<a href="{curl(s, l)}"' + (' aria-current="page"' if s == leaf else "") + f'>{E(catname(s, l))}</a>' for s in sibs) + "</nav>"
    prices = [q["price_usd"] for q in items if q["price_usd"] and (not part(q) or leaf in PART_CATS)]
    it = catintro(leaf, l) or U["cgeneric"].format(cat=catname(leaf, l))
    frm = U["cfrm"].format(p=price_txt(min(prices), l)) if prices else ""
    title = head_meta.fit_title(U["ctitle"].format(cat=catname(leaf, l)))
    desc = head_meta.category_desc(counted(U["cdesc"].format(intro=it, n=len(items), frm=frm), len(items), l), it, frm, l, leaf)
    how, faq = guide(leaf, l)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": catname(leaf, l), "url": canon, "description": it, "inLanguage": l,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": BASE + purl(q, l), "name": content(q, l)["name"]} for i, q in enumerate(items)]}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + pre(l)},
                                                       {"@type": "ListItem", "position": 2, "name": catname(leaf, l), "item": canon}]}] + faq}
    count = E(counted(U["models"].format(n=len(items)), len(items), l) + (" · " + U["frm"].format(p=price_txt(min(prices), l)) if prices else ""))
    if prices and l != "tr":   # same amount format as the cards (the page script rewrites .pv); Turkish: tools/tl_pass.py
        count = count.replace(E(price_txt(min(prices), l)), f'<span class="pv" data-usd="{min(prices):.0f}">{price_txt(min(prices), l)}</span>', 1)
    body = opening(l, catname(leaf, l), it, count, HERO.get(leaf), catname(top, l) if top != leaf else "") + (
            f'{sub}<section class="full" aria-label="{E(catname(leaf, l))}"' + ('' if sub else ' style="padding-top:28px"') + f'><ul class="grid catgrid" style="margin:0">{"".join(card(q, l, i, "h2") for i, q in enumerate(items))}{endtile(l)}</ul></section><p class="shipnote" style="padding-top:26px">{E(U["cat_note"])}</p>{how}{SHELL[l]["quote"]}')
    target = lambda x: curl(leaf, x) if cat_has(leaf, x) else pre(x)
    first = next(q for q in items if q["sku"] == SHARE.get(leaf, q["sku"]))   # share image: the first machine of the list
    return page(l, title, desc, canon, alts, ld, body, BASE + first["images"][0]["file"], target, og_alt=f'{catname(leaf, l)} – {content(first, l)["name"]}')

TOPS = ["Nut Processing", "Harvest", "Orchard & Vineyard", "Fruit & Grape Processing", "Grain & Feed", "Garden & Outdoor", "Poultry Equipment", "Spare Parts & Accessories", "Trimmer Heads & Accessories"]
def list_page(kind, l):
    U = UI[l]
    items = [q for q in P if has(q, l) and (q["small"] if kind == "shop" else not q["small"])]
    groups = {}
    for g in TOPS:
        qs = sorted([q for q in items if q["top"] == g], key=lambda q: (part(q), q["sku"] not in dk.CUT, q["price_usd"] is None, q["price_usd"] or 0))
        if qs: groups[g] = qs
    assert sum(map(len, groups.values())) == len(items), "a top category is missing in TOPS"
    t, d = (U["shop_t"], U["shop_d"]) if kind == "shop" else (U["pro_t"], U["pro_d"])
    canon = f"{BASE}{pre(l)}{kind}/"
    alts = {x: f"{pre(x)}{kind}/" for x in LANGS}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": t, "url": canon, "inLanguage": l, "mainEntity": {"@type": "ItemList", "numberOfItems": len(items)}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + pre(l)},
                                                       {"@type": "ListItem", "position": 2, "name": t, "item": canon}]}]}
    body = opening(l, t, d, U["models"].format(n=len(items)), "dk:magyard" if kind == "shop" else "dk:hall") + (
            '<nav class="subnav" aria-label="' + E(t) + '">' + "".join(f'<a href="#s{i}">{E(catname(g, l))}</a>' for i, g in enumerate(groups)) + "</nav>"
            + "".join(f'<section class="full gsec" id="s{i}" aria-labelledby="g{i}"><h2 id="g{i}">{E(catname(g, l))}</h2><ul class="grid catgrid" style="margin:0">'
                      + "".join(card(q, l, k) for k, q in enumerate(qs)) + endtile(l) + "</ul></section>" for i, (g, qs) in enumerate(groups.items()))
            + f'<p class="shipnote" style="padding-top:26px">{E(U["cat_note"])}</p>{SHELL[l]["quote"]}')
    return page(l, head_meta.fit_title(t + SUFFIX), d, canon, alts, ld, body, None, lambda x: f"{pre(x)}{kind}/")

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf-8").write(s)

n = 0
for l in LANGS:
    base = SITE if l == "en" else os.path.join(SITE, l)
    for p in P:
        if has(p, l): write(os.path.join(base, "products", p["url_slug"], "index.html"), product_page(p, l)); n += 1
    for leaf in BYCAT:
        if cat_has(leaf, l): write(os.path.join(base, BYCAT[leaf][0]["cat_slug"], "index.html"), cat_page(leaf, l)); n += 1
for l in LANGS:
    for kind in ("shop", "professional"):
        write(os.path.join(SITE if l == "en" else os.path.join(SITE, l), kind, "index.html"), list_page(kind, l)); n += 1
json.dump(sorted({p["cat_slug"] for p in P}), open(os.path.join(ROOT, "products/cats.json"), "w"))
print("catalog pages:", n, {l: sum(has(p, l) for p in P) for l in LANGS})
