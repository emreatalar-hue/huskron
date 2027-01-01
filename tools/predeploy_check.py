#!/usr/bin/env python3
"""Pre-deploy check for the built site (run after build_all.sh, before every push).
Exits 1 on any blocking error. Checks: required files, server.js syntax, JSON-LD validity,
inline script syntax (node --check, one page per template type and language), internal links,
hreflang targets, sitemap URLs, Docker files, image names vs the photo manifest.
Site rules (CLAUDE.md): no free-shipping wording in any of the 7 languages, no zero shipping rate and only
InStock availability in JSON-LD, every product card with a price has an add-to-cart button (cards without a price:
request-a-quote button, no cart button), no data-usd="0", footer "English" link points to the English version of the
same page, at most one robots meta per page, no duplicate or cut-off <title>, heading order, FAQPage text = visible text, sitemap lastmod.
Currency (products/money.py, data/eur_rate.json): the rate file must exist and be valid; ES/FR/IT pages show EUR
(no static "$" price, JSON-LD priceCurrency EUR), EN/RU/AR JSON-LD priceCurrency USD; TR pages show the TL havale price
from data/tl_fiyat.json (tools/tl_pass.py): no dollar or euro price, label on every price, product page price = list; every static price equals
the money helper's value for its data-usd; RATE_EUR in every page equals the rate in data/eur_rate.json."""
import csv, glob, html, json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
errors, warns = [], []
def err(m): errors.append(m)
sys.path.insert(0, os.path.join(ROOT, "products"))
try:
    import money   # loads and validates data/eur_rate.json
except ValueError as e:
    money = None; err(f"EUR rate: {e}")
EUR_LANGS = ("es", "fr", "it")
PV = re.compile(r'<span class="(?:pr )?pv" data-usd="(\d+)">([^<]*)</span>')
STATIC_USD = re.compile(r"\$\s?\d|\d\s?\$")   # "$445", "445 $", "US$445"
def ld_currencies(o, out):
    if isinstance(o, dict):
        if "priceCurrency" in o: out.append(o["priceCurrency"])
        for v in o.values(): ld_currencies(v, out)
    elif isinstance(o, list):
        for v in o: ld_currencies(v, out)
    return out

for f in ["index.html", "sitemap.xml", "robots.txt", "404.html"]:
    if not os.path.exists(os.path.join(SITE, f)): err(f"missing site/{f}")
DEP = "deploy/" if os.path.exists(os.path.join(ROOT, "deploy/server.js")) else ""   # project layout vs repo layout
for f in [DEP + "server.js", "tr-ip.txt", DEP + "package.json", DEP + "Dockerfile", "deploy/img/fetch_images.py", "deploy/img/image-manifest.csv"]:
    if not os.path.exists(os.path.join(ROOT, f)): err(f"missing {f}")
# every file the Dockerfile copies from the repository must pass the .dockerignore allow-list, or the build stops
_di = [l.strip() for l in open(os.path.join(ROOT, ".dockerignore")) if l.strip() and not l.startswith("#")]
if "*" in _di:
    for l in open(os.path.join(ROOT, "Dockerfile"), encoding="utf-8"):
        if l.startswith("COPY ") and "--from=" not in l:
            for src in l.split()[1:-1]:
                if "!" + src.strip("/") not in [x.rstrip("/") for x in _di]: err(f"Dockerfile copies {src}, but .dockerignore leaves it out")
node = subprocess.run(["node", "--version"], capture_output=True).returncode == 0
if node:
    r = subprocess.run(["node", "--check", os.path.join(ROOT, DEP + "server.js")], capture_output=True, text=True)
    if r.returncode: err("server.js syntax: " + r.stderr[:300])
r = subprocess.run([sys.executable, "-c", "import ast,sys;ast.parse(open(sys.argv[1]).read())", os.path.join(ROOT, "deploy/img/fetch_images.py")], capture_output=True, text=True)
if r.returncode: err("fetch_images.py syntax: " + r.stderr[-300:])

# free-shipping wording, all site languages (rule: no product ships free)
FREE = re.compile("|".join([
    r"\bfree[ -](?:shipping|delivery|freight)\b", r"\bships? free\b", r"\b(?:shipping|delivery) is free\b",  # en
    r"env[ií]os? (?:gratis|gratuitos?)", r"transporte gratuito",                                         # es
    r"livraisons? (?:gratuites?|offertes?)", r"frais de port (?:offerts|gratuits)", r"port gratuit",     # fr
    r"spedizion[ei] gratuit[ae]", r"spedizion[ei] gratis", r"trasporto gratuito",                                                 # it
    r"ücretsiz (?:kargo|nakliye|gönderim|teslimat)", r"(?:kargo|nakliye) ücretsiz", r"kargo bedava", r"bedava kargo",                   # tr
    r"бесплатн\w* (?:доставк|пересылк)", r"доставк\w* бесплатн",                                       # ru
    r"شحن مجان", r"الشحن المجان", r"توصيل مجان",                                                       # ar
]), re.I)
def ld_walk(o, rel):
    if isinstance(o, dict):
        if "availability" in o and o["availability"] != "https://schema.org/InStock":
            err(f"{rel}: JSON-LD availability is not InStock ({o['availability']})")
        sr = o.get("shippingRate")
        if isinstance(sr, dict) and str(sr.get("value", "")).strip() in ("0", "0.0", "0.00"):
            err(f"{rel}: JSON-LD shippingRate value 0 (free shipping)")
        for v in o.values(): ld_walk(v, rel)
    elif isinstance(o, list):
        for v in o: ld_walk(v, rel)
# a title must not end in a preposition/conjunction, a dangling dash or an unclosed bracket (cut-off titles)
TITLE_WEAK = set("""a an and or of for with to the in on by from at as into via
de del la el los las y e o u con para por en al sin sobre du des le les et ou avec pour sur dans à au aux sans par
di da dal dei degli delle il lo gli ed su nel della dello alla ad per tra fra senza
и или для с со в на по от к из до без под при над о об ve ile veya için bir
و أو مع من في على إلى عن ل""".split())
def bad_title_end(t):
    t = re.sub(r"\s*\|\s*Huskron$", "", t).strip()
    if t.count("(") != t.count(")"): return "unclosed bracket"
    if re.search(r"[–—\-/,;:(]$", t): return "dangling punctuation"
    w = t.split()[-1] if t.split() else ""
    if w.lower() in TITLE_WEAK or w.endswith(("'", "’")): return f"ends with '{w}'"
    return None
OLDS = json.load(open(os.path.join(ROOT, "products/old_slugs.json")))
SLUG2SKU = {v: k for k, v in json.load(open(os.path.join(ROOT, "products/url_map.json"))).items()}
TLP = json.load(open(os.path.join(ROOT, "data/tl_fiyat.json"), encoding="utf-8"))["prices"]
CARD = re.compile(r'<li class="card"[^>]*>.*?</li>', re.S)
titles = {}
# words that never close a sentence ("built in", "in su", "traktörler için", "80 л. с." may)
DESC_WEAK = set("""a an and or of the with y e o u con de del para et ou avec du des pour ed di da per il un una un' и или для от ve veya و أو مع من في على إلى""".split())
DPRICE = re.compile(r"[$€]\s?\d|\d\s?[$€]|\d TL\b")
DCOND = {k: re.compile(v, re.I) for k, v in dict(en="shipping", es="env[ií]o", fr="livraison", ar="الشحن", ru="доставк", it="spedizion", tr="kargo").items()}

pages = sorted(glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True))
exists = lambda p: os.path.isfile(os.path.join(SITE, p.lstrip("/"))) or os.path.isfile(os.path.join(SITE, p.lstrip("/"), "index.html"))
manifest = {r["file"] for r in csv.DictReader(open(os.path.join(ROOT, "deploy/img/image-manifest.csv"), encoding="utf-8"))}
broken, js_done, kinds = {}, set(), set()
for f in pages:
    rel = os.path.relpath(f, SITE)
    h = open(f, encoding="utf-8").read()
    lang_ = rel.split(os.sep)[0]
    plang = lang_ if lang_ in ("es", "fr", "ar", "ru", "it", "tr") else "en"
    want_cur = "TRY" if plang == "tr" else "EUR" if plang in EUR_LANGS else "USD"
    for m in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: o = json.loads(m)
        except Exception as e: err(f"{rel}: invalid JSON-LD ({e})"); continue
        ld_walk(o, rel)
        for c in set(ld_currencies(o, [])):
            if c != want_cur: err(f"{rel}: JSON-LD priceCurrency {c} (this language uses {want_cur})")
    # currency: no zero price data, static prices match the money helper, one client rate
    if re.search(r'data-usd="0*"', h): err(f"{rel}: data-usd=\"0\" (a product without a price must not be sold through the cart)")
    if money:
        for usd, txt in PV.findall(h):
            if html.unescape(txt) != money.price_txt(int(usd), plang):
                err(f"{rel}: static price '{txt}' for data-usd={usd} should be '{money.price_txt(int(usd), plang)}'"); break
        for r_ in set(re.findall(r"RATE_EUR=([0-9.]+)", h)):
            if r_ != money.js_rate(): err(f"{rel}: RATE_EUR={r_} differs from data/eur_rate.json ({money.js_rate()})")
    # FAQPage data = visible questions and answers
    if '"FAQPage"' in h:
        flat = lambda s: re.sub(r"[\s\u00a0\u2060]+", "", html.unescape(re.sub(r"<[^>]+>", "", s)))
        vis_ = flat(re.sub(r"<script\b.*?</script>", "", h, flags=re.S))
        for m in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
            o = json.loads(m)
            for g in (o.get("@graph", [o]) if isinstance(o, dict) else o):
                if g.get("@type") == "FAQPage":
                    for q in g["mainEntity"]:
                        if flat(q["name"]) + flat(q["acceptedAnswer"]["text"]) not in vis_: err(f"{rel}: FAQPage text differs from the page: {q['name']}")
    # heading order: one h1 before every other heading of <main>, no skipped level
    lv = [int(x) for x in re.findall(r"<h([1-6])\b", re.sub(r"<script\b.*?</script>", "", h, flags=re.S))]
    if lv.count(1) != 1 or lv[0] != 1 or any(b - a > 1 for a, b in zip(lv, lv[1:])): err(f"{rel}: heading order {lv[:12]}")
    if "hk_lang=" not in h: err(f"{rel}: language-choice script missing (tools/tl_pass.py)")
    if plang == "tr":
        vis = re.sub(r"<script\b.*?</script>", "", h, flags=re.S)
        bad = re.search(r"\$\s?\d|\d\s?\$|ABD dolar|data-usd=\"\d+\">|class=\"curnote\"", vis)
        if bad: err(f"{rel}: dollar price or text '{bad.group(0)}' on a Turkish page")
        if len(re.findall(r'<p class="price"><small[^>]*>Havale fiyatı</small>', h)) != len(re.findall(r'<p class="price">', h)): err(f"{rel}: price without the 'Havale fiyatı' label")
        for tl_, lab in re.findall(r'data-tl="([\d.]+)">[^<]*</span><small>([^<]*)</small>', h):   # shipping label follows the 1,500 TL rule
            if lab != ("KDV dahil, kargo 300 TL" if float(tl_) < 1500 else "KDV ve kargo dahil"): err(f"{rel}: {tl_} TL is labelled '{lab}'"); break
        ks = re.search(r"(?i)kargo hariç|kargo[^.<]{0,20}dahil değil|ülkenize göre[^.<]{0,30}(?:nakliye|kargo|fiyat)|navlun|liman[ıi]", h)
        if ks: err(f"{rel}: '{ks.group(0)}' on a Turkish page (shipping inside Türkiye is included)")
        hk = re.search(r"const HKTL=(\{.*?\});", h)
        if hk:
            for sl_, v_ in json.loads(hk.group(1)).items():
                if v_ != TLP.get(SLUG2SKU.get(sl_) or OLDS.get(sl_)): err(f"{rel}: script TL price {sl_}={v_} differs from data/tl_fiyat.json")
        if rel.replace(os.sep, "/") == "tr/index.html":
            fs_ = re.findall(r"\['[^'\]]+','[^'\]]*',\d+,'(?:harvest|hull|dry|sort|crack)','[a-z]+',\d,'([a-z0-9-]+)'\]", h); hk_ = json.loads(hk.group(1)) if hk else {}
            if len(fs_) < 45 or any(x not in hk_ for x in fs_): err(f"{rel}: finder machine without a TL price {[x for x in fs_ if x not in hk_]}")
            if "M12 3v18M17 7H9.5" in h: err(f"{rel}: dollar icon")
        pm = re.fullmatch(r"tr/products/([a-z0-9-]+)/index\.html", rel.replace(os.sep, "/"))
        if pm:
            v = TLP.get(SLUG2SKU.get(pm.group(1)))
            got = re.search(r'<div class="pbox"><p class="price">.*?data-tl="([\d.]+)"', h)
            if got and float(got.group(1)) != v: err(f"{rel}: TL price {got.group(1)} should be {v}")
    if plang in EUR_LANGS:
        sm_ = STATIC_USD.search(re.sub(r"<script\b.*?</script>", "", h, flags=re.S))
        if sm_: err(f"{rel}: static dollar price '{sm_.group(0)}' on a EUR page")
    fm = FREE.search(h)
    if fm: err(f"{rel}: free-shipping wording '{fm.group(0)}'")
    if len(re.findall(r'<meta name="robots"', h)) > 1: err(f"{rel}: more than one robots meta tag")
    tm = re.search(r"<title>(.*?)</title>", h, re.S)
    if tm:
        titles.setdefault(tm.group(1).strip(), []).append(rel)
        be = bad_title_end(html.unescape(tm.group(1).strip()))
        if be: err(f"{rel}: title looks cut off ({be}): {tm.group(1).strip()}")
    # every product card can be added to the cart
    is_home = rel in ("index.html",) or re.fullmatch(r"(es|fr|ar|ru|it|tr)/index\.html", rel)
    for c in CARD.findall(h):
        if not re.search(r'href="(?:/[a-z]{2})?/products/[^"]+"', c): continue
        name = (re.search(r"<h[23]>(?:<a[^>]*>)?([^<]*)", c) or [None, "?"])[1]
        if name == "?": err(f"{rel}: product card without a heading")
        b = re.search(r'<button class="btn [^"]*\badd\b[^"]*"[^>]*>', c)
        if 'class="pv"' not in c and 'class="pr pv"' not in c:   # no list price: quote button only
            if b: err(f"{rel}: product card '{name}' has no price but an add-to-cart button")
            if 'class="btn btn-line btn-sm rfq"' not in c: err(f"{rel}: product card '{name}' has no price and no request-quote button")
            continue
        if 'btn-sm q"' in c: err(f"{rel}: product card '{name}' has a quote-only button")
        if not b: err(f"{rel}: product card '{name}' has no add-to-cart button")
        elif is_home and not all(f'{a}="' in b.group(0) for a in ("data-sku", "data-mode", "data-desi")):
            err(f"{rel}: homepage card '{name}' add button lacks data-sku/data-mode/data-desi")
    # product page without a list price: request a quote, never the cart
    if re.search(r'<div class="pbox"><p class="price pq">', h):
        acts_ = re.search(r'<div class="acts">(.*?)</div>', h, re.S)
        if acts_ and re.search(r'class="btn [^"]*\badd\b', acts_.group(1)): err(f"{rel}: product without a price has an add-to-cart button")
        if not acts_ or 'rfq' not in acts_.group(1): err(f"{rel}: product without a price has no request-quote button")
    # footer "English" link = English version of this page (non-English pages)
    if lang_ in ("es", "fr", "ar", "ru", "it", "tr"):
        fe = re.search(r'<footer class="band">.*?<a href="([^"]*)" hreflang="en"', h, re.S)
        ae = re.search(r'<link rel="alternate" hreflang="en" href="https://huskron\.com([^"]*)"', h)
        want = ae.group(1) if ae else "/"
        if not fe: err(f"{rel}: footer English link missing")
        elif fe.group(1) != want: err(f"{rel}: footer English link {fe.group(1)} should be {want}")
    # head texts (products/meta.py): description length and share image on every page
    dm = re.search(r'<meta name="description" content="([^"]*)"', h)
    if dm and not 0 < len(html.unescape(dm.group(1))) <= 160: err(f"{rel}: meta description has {len(html.unescape(dm.group(1)))} characters (1-160)")
    for d_ in re.findall(r'<meta (?:name="description"|property="og:description") content="([^"]*)"', h):   # a price never stands without its shipping / VAT condition
        d_ = html.unescape(d_)
        if not re.search(r"[.!?؟]$", d_): err(f"{rel}: description does not end with a full stop: …{d_[-40:]}")
        lw = re.split(r"[\s’']", d_.rstrip(".!?؟"))[-1]
        if lw.lower() in DESC_WEAK and not lw.isupper(): err(f"{rel}: description ends with '{lw}': …{d_[-40:]}")
        if "KDV ve kargo dahil" in d_ and any(float(x) < 1500 for x in re.findall(r'data-tl="([\d.]+)"', "".join(CARD.findall(h)))): err(f"{rel}: 'KDV ve kargo dahil' but the page lists a product under 1,500 TL")
        if not DPRICE.search(d_): continue
        if not DCOND[plang].search(d_): err(f"{rel}: description states a price without the shipping condition: {d_}")
        elif plang == "tr":
            lo = min(float(x.replace(".", "").replace(",", ".")) for x in re.findall(r"([\d.]+(?:,\d+)?) TL", d_))
            if "KDV" not in d_ or (lo < 1500 and "1.500 TL" not in d_): err(f"{rel}: description without the VAT / 1,500 TL shipping rule: {d_}")
    if tm and len(html.unescape(tm.group(1).strip())) > 65 and tm.group(1).strip().endswith(" | Huskron"): err(f"{rel}: long title must drop ' | Huskron'")
    og_ = re.findall(r'<meta property="og:image" content="https://huskron\.com(/[^"]+)"', h)
    if len(og_) != 1 or not re.search(r'<meta property="og:image:alt" content="[^"]+"', h) or h.count('content="summary_large_image"') != 1: err(f"{rel}: og:image, og:image:alt or twitter:card missing or repeated")
    elif not (os.path.basename(og_[0]) in manifest if og_[0].startswith("/images/products/") else exists(og_[0])): err(f"{rel}: og:image file missing {og_[0]}")
    if "<title>" not in h or 'name="description"' not in h: err(f"{rel}: missing title or meta description")
    for u in re.findall(r'(?:href|src)="(/[^"#?]*)', h):
        if u.startswith("/images/products/"):
            if os.path.basename(u) not in manifest: err(f"{rel}: image not in manifest {u}")
            continue
        if "'+" in u or "+'" in u: continue   # URL built in a script template
        if not exists(u): broken.setdefault(u, rel)
    for u in re.findall(r'hreflang="[^"]+" href="https://huskron\.com(/[^"]*)"', h):
        if not exists(u): err(f"{rel}: hreflang target missing {u}")
    # JS syntax: one page per (language, template) is enough – templates are shared
    parts = rel.split(os.sep); lang = parts[0] if parts[0] in ("es", "fr", "ar", "ru", "it", "tr") else "en"
    scripts = re.findall(r"<script(?: [^>]*)?>(.*?)</script>", h, re.S)
    kind = (lang, "product" if "products" in parts else "home" if rel in ("index.html", f"{lang}/index.html") else "page", hash("".join(x for x in scripts if not x.lstrip().startswith(("{", "[")))))
    if node and kind not in js_done:
        js_done.add(kind)
        js = "\n;\n".join(x for x in re.findall(r'<script(?![^>]*application/ld\+json)(?![^>]*\bsrc=)[^>]*>(.*?)</script>', h, re.S))
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as t: t.write(js)
        r = subprocess.run(["node", "--check", t.name], capture_output=True, text=True); os.unlink(t.name)
        if r.returncode: err(f"{rel}: inline script syntax error: {r.stderr.strip().splitlines()[-1] if r.stderr else ''}")
# WhatsApp: the number must be set and every contact page must link to it
_wa = re.search(r'^WA_NUMBER\s*=\s*"([^"]*)"', open(os.path.join(ROOT, "pages/build_pages.py"), encoding="utf-8").read(), re.M)
if not _wa or not re.fullmatch(r"\d{10,15}", _wa.group(1)): err("pages/build_pages.py: WA_NUMBER is empty or invalid")
else:
    for _l in ("", "es/", "fr/", "ar/", "ru/", "it/", "tr/"):
        _f = os.path.join(SITE, _l + "contact/index.html")
        if os.path.exists(_f) and f'href="https://wa.me/{_wa.group(1)}"' not in open(_f, encoding="utf-8").read():
            err(f"{_l}contact/index.html: WhatsApp link missing")
# product titles come from the product name: only bracket groups at the END of the name may be dropped
TM = os.path.join(ROOT, "dist/title-manifest.json")
if os.path.exists(TM):
    for rel, m in json.load(open(TM, encoding="utf-8")).items():
        t = m["title"]
        t = t[:-len(" | Huskron")] if t.endswith(" | Huskron") else t
        if t.endswith(" – " + m["sku"]): t = t[:-len(" – " + m["sku"])]
        n = m["name"]
        while n != t and re.search(r"\s\([^()]*\)$", n): n = re.sub(r"\s\([^()]*\)$", "", n).rstrip()
        if n != t: err(f"{rel}: title is not the product name (only trailing brackets may be dropped): '{m['title']}' vs '{m['name']}'")
        if not os.path.exists(os.path.join(SITE, rel)): err(f"title manifest: missing page {rel}")
        else:
            got = re.search(r"<title>(.*?)</title>", open(os.path.join(SITE, rel), encoding="utf-8").read(4000), re.S)
            if not got or html.unescape(got.group(1).strip()) != m["title"]: err(f"{rel}: page title differs from the title manifest")
else: err("dist/title-manifest.json missing (run build_all.sh)")
dups = {t: v for t, v in titles.items() if len(v) > 1}
for t, v in list(dups.items())[:20]: err(f"duplicate title '{t}' on {len(v)} pages, e.g. {v[:2]}")
for u, rel in list(broken.items())[:30]: err(f"broken link {u} (e.g. in {rel})")
if len(broken) > 30: err(f"... {len(broken) - 30} more broken links")
sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>https://huskron\.com(/[^<]*)</loc>", sm)
missing = [u for u in locs if not exists(u)]
if missing: err(f"sitemap: {len(missing)} URLs without a page, e.g. {missing[:3]}")
# lastmod: every URL has the date kept in data/sayfa_tarihleri.json (tools/sitemap.py), never in the future
import datetime
_days = json.load(open(os.path.join(ROOT, "data/sayfa_tarihleri.json"), encoding="utf-8")); _mods = dict(re.findall(r"<loc>https://huskron\.com(/[^<]*)</loc><lastmod>(\d{4}-\d{2}-\d{2})</lastmod>", sm))
_now = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()
_bad = [u for u in locs if u not in _mods or _mods[u] != _days.get(u, [0, 0])[1] or _mods[u] > _now]
if _bad: err(f"sitemap: {len(_bad)} URLs without a valid lastmod, e.g. {_bad[:3]}")
# category guides (products/guides.py): same number of entries and the same figures and model codes in every language; every model is in the catalogue
from guides import GUIDE
_all = " ".join(x["name"] + " " + x["sku"] + " " + x["short"] for x in json.load(open(os.path.join(ROOT, "dist/huskron-products-en.json"), encoding="utf-8"))); _all = re.sub(r"[\s-]", "", _all).lower()
_num = lambda s: sorted(re.sub(r"[.,\s\u00a0](?=\d{3}(?!\d))", "", n).replace(",", ".") for n in re.findall(r"\d+(?:[.,\u00a0 ]\d{3})*(?:[.,]\d+)?", s))
for _leaf, _g in GUIDE.items():
    for _c in set(re.findall(r"\b[A-Z][A-Za-z]*-?\d+[A-Za-z0-9]*\b", str(_g["en"]))):
        if _c.replace("-", "").lower() not in _all: err(f"guides {_leaf}: {_c} is not in the catalogue")
    for _l, (_h, _p, _q) in _g.items():
        if len(_p) != len(_g["en"][1]) or len(_q) != len(_g["en"][2]): err(f"guides {_leaf} {_l}: number of entries differs from English")
        for _k, (_a, _b) in enumerate(zip(_p + _q, _g["en"][1] + _g["en"][2])):
            if _num(_a[1]) != _num(_b[1]): err(f"guides {_leaf} {_l} {_k + 1}: figures differ from English {_num(_a[1])} / {_num(_b[1])}")
# Turkish legal documents (pages/yasal_tr.py; Emre's decision, 2026-12-28): only on the Turkish site, in the sitemap, hreflang tr only;
# the Turkish cart asks for the approval; the Turkish terms speak about Turkish consumers; empty MERSİS / KEP / chamber never printed.
sys.path.insert(0, os.path.join(ROOT, "pages"))
import firma, yasal_tr
_tr = lambda p: open(os.path.join(SITE, p), encoding="utf-8").read() if os.path.exists(os.path.join(SITE, p)) else ""
for _s in yasal_tr.DOCS:
    _h = _tr(f"tr/{_s}/index.html")
    if not _h: err(f"missing Turkish legal page site/tr/{_s}/index.html"); continue
    if f"/tr/{_s}/" not in locs: err(f"sitemap: /tr/{_s}/ missing")
    if re.findall(r'hreflang="([^"]+)" href="https://huskron', _h) != ["tr"]: err(f"tr/{_s}: hreflang must be tr only")
    for _l in ("", "es/", "fr/", "ar/", "ru/", "it/"):
        if os.path.exists(os.path.join(SITE, _l + _s)): err(f"{_l}{_s}: Turkish legal page in another language")
    if 'class="legal"' in _h and not all(f'href="{u}"' in _h for _, u in yasal_tr.ALT): err(f"tr/{_s}: footer legal links missing")
_c = _tr("tr/cart/index.html")
if not re.search(r'<input type="checkbox" name="onay" value="evet" required', _c) or not all(f'href="{yasal_tr.URL[k]}"' in _c for k in ("on", "mss")) or f'name="belge_surum" value="{yasal_tr.SURUM}"' not in _c:
    err("tr/cart: required approval box with links to the pre-information form and the contract missing")
for _p in ("tr/terms/index.html", "tr/shipping/index.html"):
    _b = re.search(r"(?i)AB[’']deki|sipariş onayında bildiri", _tr(_p))
    if _b: err(f"{_p}: '{_b.group(0)}' (Turkish consumers: withdrawal and total before the order)")
for _v, _lab in ((firma.MERSIS, "MERSİS no"), (firma.KEP, "KEP adresi"), (firma.ODA, "Kayıtlı olduğu meslek odası")):
    if not _v and any(_lab in _tr(p) for p in ["tr/contact/index.html"] + [f"tr/{s}/index.html" for s in yasal_tr.DOCS]): err(f"'{_lab}' printed without a value")
size = sum(os.path.getsize(p) for p in glob.glob(os.path.join(SITE, "**"), recursive=True) if os.path.isfile(p)) / 1e6
print(f"pages {len(pages)} · sitemap {len(locs)} · script checks {len(js_done)} · site {size:.0f} MB · node {'yes' if node else 'no'}")
for w in warns: print("WARN", w)
if errors:
    print(f"{len(errors)} ERROR(S):"); [print(" -", e) for e in errors[:60]]; sys.exit(1)
print("pre-deploy check: OK")
