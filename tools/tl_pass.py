#!/usr/bin/env python3
"""Last pass over site/ (build_all.sh, after all generators).
1) /tr/ pages: every price becomes the TL "havale fiyatı" from data/tl_fiyat.json (text, JSON-LD, meta, finder, cart).
2) every page: the language picked in the menu is remembered (hk_lang cookie); English pages also send visitors in the
   Istanbul time zone to the Turkish page, in case the server could not see their country (server.js does it by IP)."""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = os.path.join(ROOT, "site")
TL = json.load(open(os.path.join(ROOT, "data/tl_fiyat.json"), encoding="utf-8"))["prices"]
UM = json.load(open(os.path.join(ROOT, "products/url_map.json"))); OLD = json.load(open(os.path.join(ROOT, "products/old_slugs.json")))
S2 = {v: TL[k] for k, v in UM.items() if k in TL}
S2.update({sl: TL[k] for sl, k in OLD.items() if k in TL})
STAGE = {}   # homepage steps: cheapest machine of each step, the same machine the other languages show

def tl(v):
    s = f"{v:,.2f}" if v != int(v) else f"{int(v):,}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".") + " TL"
SLUG = re.compile(r"/tr/products/([a-z0-9-]+)/")
PV = re.compile(r'<span class="((?:pr )?pv)" data-usd="\d+">[^<]*</span>')
PV_NOTE = re.compile(PV.pattern + r"(<small>KDV dahil, kargo hariç</small>)?")
FMT = ("const TLF=n=>new Intl.NumberFormat('tr-TR',{minimumFractionDigits:n%1?2:0,maximumFractionDigits:2}).format(n)+'\u00a0TL',"
       "TLS=u=>HKTL[(String(u||'').match(/products\\/([^/]+)/)||[])[1]]||0;")

# Turkish pages, shipping inside Türkiye (Emre's rule, 2026-12-24, same as pesinkaca.com): included in the price from ESIK TL;
# cheaper products pay KARGO_TL once per product line, whatever the quantity. Abroad it is quoted after the order.
# The rule itself lives in products/kargo_tr.py (also used by the legal documents, pages/yasal_tr.py).
sys.path.insert(0, os.path.join(ROOT, "products"))
from kargo_tr import ESIK, KARGO_TL, GENEL
import meta as head_meta   # description limit
sys.path.insert(0, os.path.join(ROOT, "pages"))
import yasal_tr   # Turkish legal documents: footer links on every Turkish page
ALT_HTML = "".join(f' <a href="{u}">{html.escape(a)}</a>' for a, u in yasal_tr.ALT)
assert GENEL == "1.500 TL ve üzeri ürünlerde Türkiye içi kargo fiyata dahildir; daha düşük fiyatlı her ürün çeşidi için 300 TL kargo eklenir.", "kargo rule changed: update the texts below"
UCUZ = "KDV dahil, kargo 300 TL"
KARGO = [
 ("Fiyatlar kargo hariç; nakliye teklifini siparişten sonra gönderiyoruz.", "Fiyatlara KDV dahildir. " + GENEL),
 ("Sepete ekleyin; siparişten sonra ambalaj dahil nakliye teklifi gönderiyoruz.", "Sepete ekleyin; fiyatlara KDV dahildir. " + GENEL),
 ("Tüm makineler sepete eklenebilir. Fiyatlar kargo hariç: siparişinizden sonra ülkenize göre nakliye teklifini ayrıca gönderiyoruz.", "Tüm ürünler sepete eklenebilir, fiyatlara KDV dahildir. " + GENEL),
 ("Kargo ücreti dahil değildir. Siparişinizi oluşturduktan sonra ülkenize göre nakliye teklifini ayrıca gönderiyoruz.", "Türkiye içi kargo fiyata dahildir. Yurt dışına teslimat için nakliye teklifini siparişinizden sonra gönderiyoruz."),
 ("Havale fiyatları KDV dahil, kargo hariç.", "KDV ve kargo dahil."), ("KDV dahil, kargo hariçtir. Nakliye teklifi siparişten sonra ayrıca gönderilir.", "KDV dahildir. " + GENEL + " Yurt dışına teslimatta nakliye teklifi siparişten sonra ayrıca gönderilir."),
 ("KDV dahil, kargo hariçtir.", "KDV dahildir. " + GENEL), 
 ("Online sipariş; kargo ülkenize göre ayrıca fiyatlanır.", "Online sipariş, KDV dahil; 1.500 TL ve üzeri ürünlerde kargo dahil."),
 ("Tüm makineler online sipariş edilir. Nakliye siparişten sonra fiyatlanır.", "Tüm makineler online sipariş edilir. 1.500 TL ve üzeri ürünlerde kargo dahildir."),
 ("Nakliye ülkenize göre fiyatlanır", "1.500 TL ve üzeri kargo dahil"), ("Fiyatlar kargo hariçtir.", "Fiyatlara KDV dahildir; 1.500 TL ve üzeri ürünlerde kargo da dahildir."),
 ("Siparişten sonra nakliye teklifi gönderiyoruz; komple hatlar için lütfen", "Komple hatlar için lütfen"),
 ("ambalaj ve limanınıza kadar navlunu birlikte", "ambalaj ve teslimat ayrıntılarını birlikte"), ("Limanınıza kadar navlunlu fiyat", "Adresinize teslim fiyat"),
 ("Fiyatlar kargo hariçtir: siparişinizi oluşturduktan sonra ülkenize göre ambalaj dahil nakliye teklifini ayrıca gönderiyoruz.", "Fiyatlara KDV dahildir. " + GENEL + " Yurt dışına teslimat için ambalaj dahil nakliye teklifini siparişinizden sonra ayrıca gönderiyoruz."),
 ("Fiyatlar fabrika teslimdir, kargo dahil değildir.", GENEL),
 ("Siparişinizi aldıktan sonra stoku onaylıyor ve ülkenize göre ambalaj dahil nakliye teklifini e-postayla ayrıca gönderiyoruz. Toplamı onayladıktan sonra ödeme yaparsınız.", "Siparişinizi aldıktan sonra stoku e-postayla onaylıyoruz; ödemeyi onaydan sonra yaparsınız. Yurt dışına teslimatta ambalaj dahil nakliye teklifini ayrıca gönderiyoruz."),
 ("Ülkenizde ithalat vergisi veya gümrük ücreti çıkabilir. Bildiğimiz tutarları ödeme öncesinde size bildiriyoruz.", "Türkiye içi siparişlerde gümrük ücreti yoktur. Yurt dışına teslimatta ithalat vergisi veya gümrük ücreti çıkabilir; bildiğimiz tutarları ödeme öncesinde size bildiriyoruz."),
 ("Fiyatlara kargo dahil değildir. Siparişinizden sonra ülkenize göre nakliye teklifini ayrıca gönderiyoruz.", "Fiyatlara KDV dahildir. " + GENEL),
 ("Siparişi ülkeniz ve teslimat adresinizle gönderin.", "Siparişi teslimat adresinizle gönderin."),
 ("Stoku onaylıyor, ülkenize göre nakliye teklifini ayrıca gönderiyoruz.", "Stoku onaylıyor, ödeme bilgilerini gönderiyoruz."),
 ("Onaylarsınız, kartla veya havaleyle ödersiniz, fabrikadan sevk ederiz.", "Havale/EFT ile ödersiniz, adresinize kargolarız."),
 ("Stok durumunu onaylıyor, ülkenize göre nakliye teklifini ayrıca gönderiyoruz. Toplamı onaylamadan hiçbir ücret alınmaz.", "Stok durumunu onaylayıp ödeme bilgilerini gönderiyoruz. Türkiye içi kargo sepette hesaplanır. Siz onaylamadan hiçbir ücret alınmaz."),
 ("Kargo ücreti dahil değildir; nakliye teklifini siparişinizden sonra gönderiyoruz.", "Türkiye içi kargo fiyata dahildir."),
 ("Kargo hariç. Ambalaj ve ülkenize nakliye dahil kesin fiyat gönderiyoruz.", "Kesin fiyatı ambalaj ve teslimat dahil gönderiyoruz."),
 ("Bir makine, ülkenize nakliye veya komple işleme hattı", "Bir makine, teslimat veya komple işleme hattı"),
]
KULLANILAN = set()

def swap(t, pairs, rel):
    for a, b, n in pairs:
        c = t.count(a)
        assert c == n, f"{rel}: expected {n}x, found {c}x: {a[:80]}"
        t = t.replace(a, b)
    return t

def offers(o, url, rel):
    if isinstance(o, dict):
        url = o.get("url") or url
        if "priceCurrency" in o:
            m = SLUG.search(o.get("url") or url or "")
            assert m and m.group(1) in S2, f"{rel}: offer without a product url {o}"
            o["price"], o["priceCurrency"] = str(S2[m.group(1)]), "TRY"
        for v in o.values(): offers(v, url, rel)
    elif isinstance(o, list):
        for v in o: offers(v, url, rel)

def turkish(t, rel):
    page = re.fullmatch(r"tr/products/([a-z0-9-]+)/index\.html", rel); home = rel == "tr/index.html"
    def block(b, slug):
        v = tl(S2[slug]); note = "</span><small>" + (UCUZ if S2[slug] < ESIK else "KDV ve kargo dahil") + "</small>"
        return PV_NOTE.sub(lambda m: f'<span class="{m.group(1)}" data-tl="{S2[slug]}">{v}' + (note if m.group(2) else "</span>"), b)
    def by_link(m):
        s = SLUG.search(m.group(0)); return block(m.group(0), s.group(1)) if s and PV.search(m.group(0)) else m.group(0)
    if home:
        for m in re.finditer(r'<a class="stage[^"]*".*?</a>', t, re.S):
            usd = re.search(r'data-usd="(\d+)"', m.group(0)).group(1); step = re.search(r'<span class="n"><i>(\d)', m.group(0)).group(1)
            STAGE[m.group(0)] = re.search(r"\['[^\]]*?'," + usd + r",'(?:harvest|hull|dry|sort|crack)'[^\]]*?'([a-z0-9-]+)'\]", t).group(1)
        for a, s in STAGE.items(): t = t.replace(a, block(a, s))
        t = re.sub(r'<a class="sz.*?</a>', by_link, t, flags=re.S)
        t = re.sub(r'<div class="mag">.*?</div>', by_link, t, flags=re.S)
    t = re.sub(r'<li class="card".*?</li>', by_link, t, flags=re.S)
    if page: t = block(t, page.group(1)) if page.group(1) in S2 else t
    left = PV.search(t); assert not left, f"{rel}: price without a product: {t[left.start() - 200:left.end()]}"
    # label above the amount
    t = re.sub(r'(<p class="price">)(<small>Havale fiyatı</small>)?(<span class="pv")', r'\1<small class="hv">Havale fiyatı</small>\3', t)
    t = re.sub(r'<p class="curnote" hidden>.*?</p>\s*', "", t, flags=re.S)
    # "from" price of a category (count line and meta texts)
    crd = re.findall(r'<li class="card"[^>]*?( data-part)?>.*?/tr/products/([a-z0-9-]+)/', t, re.S)   # machines first; parts only if the page has nothing else
    cat = [S2[s] for d, s in crd if s in S2 and not d] or [S2[s] for d, s in crd if s in S2]
    t = re.sub(r"\$[\d,]+ başlayan fiyatlarla", lambda m: f"{tl(min(cat))}’den başlayan havale fiyatlarıyla", t)
    if home: t = re.sub(r"177 \$(?:'|&#x27;)dan başlayan fiyatlarla", f"{tl(S2['nut-cracker-ckk45'])}’den başlayan havale fiyatlarıyla", t)
    if page and S2.get(page.group(1), ESIK) < ESIK:
        t = t.replace("Kargo ücreti dahil değildir. Siparişinizi oluşturduktan sonra ülkenize göre nakliye teklifini ayrıca gönderiyoruz.",
                      "Türkiye içi kargo ücreti 300 TL’dir; aynı üründen kaç adet alırsanız alın değişmez. Yurt dışına teslimat için nakliye teklifini siparişinizden sonra gönderiyoruz.", 1)
    if page and page.group(1) not in S2:   # no price yet: the quote states the delivery terms
        t = t.replace("Kargo ücreti dahil değildir. Siparişinizi oluşturduktan sonra ülkenize göre nakliye teklifini ayrıca gönderiyoruz.", "Fiyatı ve teslimat koşullarını teklifinizde birlikte bildiriyoruz.", 1)
    if cat and min(cat) < ESIK: t = t.replace("Havale fiyatları KDV dahil, kargo hariç.", "KDV dahil; 1.500 TL ve üzeri ürünlerde kargo dahil.")
    for a, b in KARGO:
        if a in t: KULLANILAN.add(a); t = t.replace(a, b)
    cheap = not page and any(S2.get(s, ESIK) < ESIK for _, s in crd)   # a listed product pays shipping
    t = re.sub(r'(<meta (?:name="description"|property="og:description") content=")([^"]*)"',
               lambda m: m.group(1) + html.escape(head_meta.tr_desc(html.unescape(m.group(2)), cheap)) + '"', t)
    if 'class="legal"' in t:   # footer: links to the legal documents next to the terms of sale
        t, n_ = re.subn(r'(<div class="legal">.*?<a href="/tr/terms/">[^<]*</a>)', lambda m: m.group(1) + ALT_HTML, t, count=1, flags=re.S); assert n_ == 1, rel
        t = t.replace("</head>", "<style>.legal a{padding:10px 0;min-width:44px}</style>\n</head>", 1)   # more links: 44 px touch rows
    def ld(m):
        o = json.loads(m.group(2))
        if "priceCurrency" not in m.group(2): return m.group(0)
        offers(o, "", rel); return m.group(1) + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    t = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, t, flags=re.S)
    # scripts: static TL text stays as it is, finder and cart use the TL price list
    if home:
        t = swap(t, [("document.querySelectorAll('.pv').forEach(e=>{e.textContent=fmt(+e.dataset.usd)});", "", 1), ("fmt(m[2])", "(TLS('/products/'+m[6]+'/')?TLF(TLS('/products/'+m[6]+'/')):'—')", 1)], rel)
        t, n = re.subn(r'(<li class="cur"><svg[^>]*>)<path[^>]*/>(</svg>)<span>[^<]*</span><span class="seg" role="group".*?</span></li>',
                         r'\1<path d="M8 4v16c5 0 9-3 9-8M5 11l8-4M5 15l8-4"/>\2<span>Havale fiyatları, TL</span></li>', t, flags=re.S); assert n == 1, rel
        # TL amounts are longer than dollar amounts: wider price column in the size table
        t = t.replace("</head>", "<style>.sz{grid-template-columns:minmax(200px,270px) minmax(0,1fr) 170px 130px}@media(max-width:1000px){.sz{grid-template-columns:200px minmax(0,1fr) auto}}@media(max-width:700px){.sz{grid-template-columns:minmax(0,1fr) auto}}</style>\n</head>", 1)
        finder = re.findall(r"\['[^'\]]+','[^'\]]*',\d+,'(?:harvest|hull|dry|sort|crack)','[a-z]+',\d,'([a-z0-9-]+)'\]", t)
        assert len(finder) >= 45 and all(s in S2 for s in finder), (rel, len(finder), [s for s in finder if s not in S2])
        need = {s: S2[s] for s in finder}
        # finder results open the Turkish product page
        assert all(os.path.exists(os.path.join(SITE, "tr/products", s, "index.html")) for s in finder), rel
        t = t.replace('href="/products/\'+esc(m[6])', 'href="/tr/products/\'+esc(m[6])').replace('data-url="/products/\'+esc(m[6])', 'data-url="/tr/products/\'+esc(m[6])')
        t = re.sub(r"<!--(?:(?!-->).)*USD(?:(?!-->).)*-->\s*", "", t, flags=re.S)   # internal price notes
    elif "document.querySelectorAll('.pv').forEach(e=>e.textContent=fmt(+e.dataset.usd));" in t:
        t = swap(t, [("document.querySelectorAll('.pv').forEach(e=>e.textContent=fmt(+e.dataset.usd));", "", 1)], rel); need = None
    elif rel == "tr/cart/index.html":
        t = swap(t, [("(i.usd>0?fmt(i.usd*i.qty):'—')", "(TLS(i.url)?TLF(TLS(i.url)*i.qty):'—')", 1), ("(i.usd>0?fmt(i.usd*i.qty):'')", "(TLS(i.url)?TLF(TLS(i.url)*i.qty)+' havale':'')", 1),
                     ("ot+=i.usd*i.qty", "ot+=TLS(i.url)*i.qty", 1), ("+fmt(ot)+", "+TLF(ot)+", 2),
                     ("const shipCost=(c,o)=>{", f"const shipCost=(c,o)=>{{return c&&c!=='TR'?null:{KARGO_TL}*o.filter(i=>TLS(i.url)>0&&TLS(i.url)<{ESIK}).length;", 1),
                     ("(sh!=null?fmt(sh):'<span>'+esc(T.shipp)+'</span>')", "(sh?TLF(sh):'<span>'+esc(sh===0?'Dahil':T.shipp)+'</span>')", 1), ("fmt(ot+sh)", "TLF(ot+sh)", 1),
                     ("(sh!=null?' + '+T.ship_h+' '+fmt(sh):'')", "'\\n'+(sh===null?'Yurt dışı: nakliye teklifi ayrıca':'Türkiye içi kargo: '+(sh?TLF(sh):'dahil')+'\\nGenel toplam (KDV dahil): '+TLF(ot+sh)+' havale')", 1),
                     (".includes(g))sel.value=g;", ".includes('TR'))sel.value='TR';", 1)], rel)
        need = S2
    else: need = None
    if need is not None:
        assert need, rel
        t = t.replace("</head>", f"<script>const HKTL={json.dumps(need, separators=(',', ':'))};{FMT}</script>\n</head>", 1)
    return t

KEEP = ("<script>(function(d){var s=function(l){d.cookie='hk_lang='+l+';path=/;max-age=31536000;samesite=lax'},"
        "g=function(u){var m=/^\\/(es|fr|ar|ru|it|tr)(\\/|$)/.exec(u);return m?m[1]:'en'};"
        "d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[hreflang]');if(a)s(a.getAttribute('hreflang'))});"
        "d.addEventListener('change',function(e){if(e.target.id==='lang')s(g(e.target.value))},true);")
GEO = ("var c=/(?:^|; )hk_lang=([a-z]{2})/.exec(d.cookie),z='';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}"
       "if((!c||c[1]==='tr')&&/^(Europe\\/Istanbul|Asia\\/Istanbul|Turkey)$/.test(z)&&/(^|\\.)huskron\\.com$/.test(location.hostname)&&!/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)){"
       "var l=d.querySelector('link[rel=alternate][hreflang=tr]');if(l)location.replace(l.getAttribute('href')+location.search+location.hash)}")

U_ = r"(?:bar|rpm|об/мин|мА·ч|mAh|см³|cm³|м²|м³|مم|سم|م²|م³|م|كم|EUR|USD|kg/sa(?:at)?|kg/h|кг/ч|kg|кг|كغ|mm|мм|cm|см|kW|кВт|كيلوواط|ml|m²|m³|m|м|L|л|لترًا|لتر|V|В|فولت|W|Вт|TL|t|т|cc|hp|HP|litre|litres|litros|litri|литров)"
NB1 = re.compile(r"(?<=\d) (?=" + U_ + r"(?![\w²³]))"); NB2 = re.compile(r"(?<=\d) (?=\d{3}(?!\d))"); NB3 = re.compile(r"(\d) ([+×]) (?=\d)"); NB4 = re.compile(r"(?<=\d)([–-])(?=\d)")
def glue(t, arabic=False, french=False):
    """Visible text: a number never parts from its unit, its thousands or its range at a line end."""
    i = t.index("<body>"); out = []; skip = None
    for part in re.split(r"(<[^>]+>)", t[i:]):
        if part.startswith("<"):
            m = re.match(r"<(/?)(script|style|textarea|option|select)\b", part)
            if m: skip = None if m.group(1) else m.group(2)
        elif not skip and part.strip() and part != UCUZ and any(c.isdigit() for c in part):
            part = NB3.sub("\\1\u00a0\\2\u00a0", NB2.sub("\u00a0", NB1.sub("\u00a0", part)))
            part = part.replace("USD = ", "USD\u00a0=\u00a0")
            if arabic: part = NB4.sub("\u2060\\1\u2060", part)
        if french and not skip and not part.startswith("<"): part = re.sub(r"(?<=\S) (?=[;:!?»](?:\s|$))", "\u00a0", part)
        out.append(part)
    return t[:i] + "".join(out)

n = 0
for f in sorted(glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True)):
    rel = os.path.relpath(f, SITE).replace(os.sep, "/"); t = open(f, encoding="utf-8").read()
    if "hk_lang=" in t: continue
    if rel.startswith("tr/"): t = turkish(t, rel); n += 1
    if "<body>" in t: t = glue(t, rel.startswith("ar/"), rel.startswith("fr/"))
    english = not re.match(r"(?:es|fr|ar|ru|it|tr)/", rel) and rel != "404.html"
    t = t.replace("</head>", KEEP + (GEO if english else "") + "})(document)</script>\n</head>", 1)
    open(f, "w", encoding="utf-8").write(t)
assert len(KULLANILAN) == len(KARGO), ("shipping texts not found", [a for a, _ in KARGO if a not in KULLANILAN])
print(f"TL prices on {n} Turkish pages")
