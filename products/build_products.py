#!/usr/bin/env python3
"""Build Huskron product and category pages (EN) from dist/huskron-products-en.json.

python3 products/build_products.py site      -> writes into site/
python3 products/build_products.py preview   -> writes into preview/ (relative links, for local viewing)
"""
import csv, html, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODE = sys.argv[1] if len(sys.argv) > 1 else "site"
OUT = os.path.join(ROOT, "site" if MODE == "site" else "preview")
BASE = "https://huskron.com"
E = html.escape

P = json.load(open(os.path.join(ROOT, "dist/huskron-products-en.json")))
OLD = json.load(open(os.path.join(ROOT, "products/old_slugs.json")))       # homepage slug -> sku
OLD_BY_SKU = {v: k for k, v in OLD.items()}
SRC = {r["SKU"]: r["Images"].split(",")[0].strip()
       for r in csv.DictReader(open(os.path.join(ROOT, "data/huskron-products-en.csv")))}
EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"]

KEY = {"Walnut Hullers":"walnut-huller","Almond Hullers":"almond-huller","Hazelnut Threshers":"hazelnut-thresher",
 "Pistachio Hullers":"pistachio-huller","Nut Dryers":"nut-dryer","Sorting & Grading":"nut-sorter","Nut Crackers":"nut-cracker",
 "Plant Units & Conveyors":"nut-conveyor","Tree Shakers":"tree-shaker","Olive Harvesters":"olive-harvester",
 "Harvest Nets & Trailers":"harvest-trailer","Harvest Spare Parts":"shaker-part","Inter-row Cultivators":"inter-row-cultivator",
 "Weed Sprayers":"weed-sprayer","Mowers & Mulchers":"orchard-mower","Branch Sweepers & Shredders":"branch-sweeper",
 "Pruning Machines":"vineyard-trimmer","Soil & Tree Removal":"disc-harrow","Bay Leaf Machines":"bay-leaf-machine",
 "Fruit & Grape Presses":"fruit-press","Grape Crushers & Destemmers":"grape-destemmer","Olive Tools":"olive-tool",
 "Tomato Paste Mixers":"paste-mixer","Fruit Mills":"fruit-mill","Mills & Feed Machines":"grain-mill",
 "Meat & Bone Grinders":"bone-grinder","Poultry Equipment":"poultry","Greenhouses":"greenhouse","Lawn Tools":"lawn-tool",
 "Camping Stoves & Grills":"camping-stove","Caravan & Trailer":"carrier","Firewood Tools":"firewood-tool",
 "Spare Parts & Accessories":"spare-part","Trimmer Heads & Accessories":"trimmer-head"}
INTRO = {
 "Walnut Hullers":"Grater, blade and twin-drum walnut hullers from 40 L hobby machines to continuous plant hullers.",
 "Nut Dryers":"Tray, cabinet, silo and multi-layer dryers for walnuts, hazelnuts and almonds, heated by electricity, diesel, gas or nut shells.",
 "Sorting & Grading":"Empty and rotten nut separators, drum graders and cleaning sets that raise the value of every lot.",
 "Nut Crackers":"Hand tools, electric crackers and complete cracking lines that keep walnut halves whole.",
 "Tree Shakers":"Tractor-PTO rope tree shakers for walnut, almond, pistachio and olive harvest.",
 "Plant Units & Conveyors":"Conveyors, bins and intake hoppers that link the machines of a nut processing line.",
 "Olive Harvesters":"Backpack olive harvesters and shaker attachments with high-speed gearboxes.",
 "Inter-row Cultivators":"Sensor-controlled cultivators that work the soil between trees and vines without damaging them.",
 "Weed Sprayers":"Low-pressure herbicide applicators, sprayer booms and oscillating sprayer heads for orchards and fields.",
}

OVR = {"SM1700":"manure-spreader","KS9000":"tree-remover","TR100X":"sapling-puller","E5500":"garden-tiller","KCP80F":"sweeping-brush",
 "KDM300":"branch-sweeper","KDM300EKO":"branch-sweeper","KDM505":"carrier-chassis","KDM505P":"carrier-chassis","KDM505T":"carrier-chassis",
 "X75L":"planting-auger","X75S":"planting-auger","KDR203":"orchard-mower","ROCKET1":"big-bag-spout","ROCKET1B":"big-bag-spout",
 "MT50":"corn-sheller","MT100":"corn-sheller","CTA1500":"corn-sheller","OHFP150":"pellet-mill","KPM55":"pellet-mill","cikcik":"walnut-pick",
 "TE1":"shell-separator","CKA300":"kernel-separator","CKAPRO2":"walnut-cracking-line","KDA1500":"leaf-separator","KDA1500-1":"leaf-separator",
 "DP220":"branch-shredder","DP220X":"branch-shredder","DT230":"branch-collector","KCP80":"pavement-weed-cleaner","ECR250":"roller-crimper",
 "TY190":"poultry-plucker","TY190B":"poultry-plucker","EU10":"poultry-plucker","KM12S":"egg-incubator","KM52":"egg-incubator",
 "N2530":"chick-brooder","N3040":"chick-brooder","EU PROFI":"chick-brooder","Vip1":"coop-door","KF77":"coop-door","KF93":"coop-door","KF85B":"coop-door","KF01":"coop-door",
 "KF90":"coop-fan","KF100B":"coop-fan","MG3L":"nest-box","MG03-S":"nest-box","MG05L":"nest-box","NG7":"nest-box","MGF1":"nest-box","CGT17":"chicken-coop",
 "B130":"walnut-grader","B130E":"walnut-grader","C200EXL":"walnut-grader","SET002":"walnut-sorting-set","SET003":"walnut-sorting-set","SET1900Z":"walnut-sorting-set",
 "KDA1500-1":"leaf-separator","PRO2":"grape-press-set","BG300":"bone-grinder","S90":"paste-mixer"}
for _s in ["YC101EKO","YC102LITE","YC102","YC102EKO","4JETDANSEKO","6JETDNS","6JETDANSEKO","YC6JETEKO","YC401","YC401EKO"]: OVR[_s]="sprayer-head"

def slugify(t):
    t = unicodedata.normalize("NFKD", t.replace("ı", "i")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

for p in P:
    leaf = p["category"].split(" > ")[-1]
    p["leaf"] = leaf
    p["cat_slug"] = slugify(leaf)
    p["url_slug"] = OLD_BY_SKU.get(p["sku"]) or f'{OVR.get(p["sku"], KEY[leaf])}-{slugify(p["sku"])}'
    p["online"] = (not p["quote_only"]) and p["price_usd"] is not None
assert len({p["url_slug"] for p in P}) == len(P), "duplicate product URL"
CATS = {}
for p in P: CATS.setdefault(p["leaf"], []).append(p)

# ---- pieces taken from the homepage so the design stays identical ----
home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
CSS = home[home.index("<style>") + 7: home.index("</style>")]
HEADER = home[home.index("<header>"): home.index("</header>") + 9]
FOOTER = home[home.index('<footer class="band">'): home.index("</footer>") + 9]
CK = home[home.index('<div class="ck"'): home.index('<div class="mbar">')]
HEADER = HEADER.replace('href="#quote">Request a quote', 'href="#quote">Request a quote')

PCSS = r"""
/* product + category pages */
.crumbs{font-size:14px;color:var(--mute);padding:18px max(5vw,16px) 0;max-width:calc(1240px + 2*max(5vw,16px));margin:0 auto}
nav.crumbs,nav.subnav{grid-area:auto;border-top:0;margin-top:0}
.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.crumbs li+li::before{content:"/";margin-inline-end:6px;color:var(--line)}
.crumbs a{display:inline;padding:0;font-size:inherit;font-weight:inherit;border-radius:0;text-decoration:none}.crumbs a:hover{background:none}.crumbs a:hover{color:var(--acc-ink);text-decoration:underline}
.pd{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:clamp(24px,4vw,56px);align-items:start}
.gal .ph{aspect-ratio:4/3;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.gal .ph::before{font-size:clamp(30px,4vw,52px)}
.thumbs{display:flex;gap:8px;margin:10px 0 0;padding:0;list-style:none;overflow-x:auto}
.thumbs button{position:relative;flex:none;width:76px;height:58px;border:1.5px solid var(--line);border-radius:6px;background:var(--soft);padding:0;cursor:pointer;overflow:hidden;font:800 11px Archivo,sans-serif;color:var(--mute)}
.thumbs button[aria-current=true]{border-color:var(--acc)}
.thumbs img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:var(--panel)}
.bb{position:sticky;top:120px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:clamp(18px,2.6vw,30px)}
.bb h1{font-size:clamp(28px,3.4vw,42px)}
.model{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.model span{font:700 13px Inter,sans-serif;border:1.5px solid var(--line);border-radius:14px;padding:4px 10px;color:var(--mute)}
.model .stock{border-color:#2F7D4F;color:#2F7D4F}:root[data-theme=dark] .model .stock{color:#7BC79A;border-color:#7BC79A}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .model .stock{color:#7BC79A;border-color:#7BC79A}}
.bb .sd{margin-top:16px;font-size:17px;color:var(--mute)}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:20px 0 0}
.facts div{background:var(--bg);padding:12px 14px}
.facts dt{font-size:12px;font-weight:600;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
.facts dd{margin:4px 0 0;font:800 15px/1.3 Archivo,Inter,sans-serif}
.pbox{display:flex;align-items:end;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:22px;padding-top:20px;border-top:1px solid var(--line)}
.pbox .price{font-size:40px;line-height:1}.pbox .price small{margin-top:6px;font-size:13px}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}.acts .btn{flex:1 1 180px}
.ship{display:flex;gap:10px;align-items:flex-start;margin-top:16px;font-size:14px;color:var(--mute)}.ship svg{flex:none;margin-top:1px;color:var(--acc-ink)}
.trust{list-style:none;margin:18px 0 0;padding:16px 0 0;border-top:1px solid var(--line);display:grid;gap:8px;font-size:14px;color:var(--mute)}
.trust li{display:flex;gap:8px}.trust li::before{content:"";flex:none;width:7px;height:7px;margin-top:8px;border-radius:2px;background:var(--acc)}
.ov{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(24px,4vw,64px)}
.ov .txt p{font-size:17px;margin-top:16px;max-width:38em}
.feat{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.feat li{display:flex;gap:12px;align-items:flex-start;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px 16px;font-weight:600}
.feat svg{flex:none;color:var(--acc)}
.sheet{margin-top:28px;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.sheet table{width:100%;border-collapse:collapse}
.sheet caption{text-align:start;padding:14px 18px;background:var(--dark);color:#fff;font:800 15px Archivo,sans-serif}
.sheet caption span{float:right;font:500 13px Inter,sans-serif;color:var(--dmute)}
.sheet th,.sheet td{text-align:start;padding:13px 18px;border-top:1px solid var(--line);vertical-align:top}
.sheet th{width:34%;font-weight:600;color:var(--mute);font-size:15px}
.sheet td{font-weight:600}
.sheet tr:nth-child(even) td,.sheet tr:nth-child(even) th{background:var(--bg)}
.pq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(24px,4vw,64px)}
.pq aside p{color:var(--mute);margin-top:12px}
.catgrid{grid-template-columns:repeat(4,minmax(0,1fr))}
.subnav{display:flex;gap:8px;overflow-x:auto;margin-top:20px!important;padding-bottom:4px}
.subnav a{flex:none;min-height:40px;display:flex;align-items:center;padding:0 14px;border-radius:20px;border:1.5px solid var(--line);background:var(--panel);text-decoration:none;font-weight:500;font-size:15px}
.subnav a[aria-current=page]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.count{color:var(--mute);font-size:15px;margin-top:10px}
@media(max-width:1000px){.catgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:880px){.pd,.ov,.pq{grid-template-columns:minmax(0,1fr)}.bb{position:static}}
@media(max-width:600px){.catgrid{grid-template-columns:minmax(0,1fr)}.facts{grid-template-columns:minmax(0,1fr)}.pbox .price{font-size:34px}.sheet th{width:42%}.sheet th,.sheet td{padding:11px 12px;font-size:14px}}
"""

CHECK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
TRUCK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 6h11v10H2zM13 9h4l3 3v4h-7"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/></svg>'

def rel(depth):
    return "../" * depth if MODE == "preview" else "/"

def link(path, depth):
    """path like 'products/x/' or '' (home)."""
    if MODE == "site": return "/" + path
    return rel(depth) + path + ("index.html" if path.endswith("/") or path == "" else "")

def fix_links(block, depth):
    if MODE == "site": return block
    def r(m):
        u = m.group(1)
        if u.startswith(("http", "#", "mailto")): return m.group(0)
        u = u.lstrip("/")
        return 'href="' + rel(depth) + (u + "index.html" if (u.endswith("/") or u == "") else u) + '"'
    b = re.sub(r'href="(/[^"]*)"', r, block)
    b = re.sub(r'value="(/[a-z]{2}/|/)"', lambda m: 'value="' + rel(depth) + m.group(1).lstrip("/") + 'index.html"', b)
    return b

def price_txt(usd):
    return "${:,.0f}".format(usd)

def imgtag(src, fallback, alt, w=800, h=600, lazy=False):
    fb = f" data-fb=\"{E(fallback)}\"" if fallback else ""
    return (f'<img src="{E(src)}"{fb} alt="{E(alt)}" width="{w}" height="{h}"'
            + (' loading="lazy"' if lazy else ' fetchpriority="high"') + ' onerror="hkImg(this)">')

def addattrs(p):
    return f' data-sku="{E(p["sku"])}" data-name="{E(p["name"])}" data-usd="{p["price_usd"]:.0f}" data-url="/products/{p["url_slug"]}/"'

def card(p, depth):
    u = link("products/" + p["url_slug"] + "/", depth)
    im = p["images"][0]
    src = im["file"] if MODE == "site" else rel(depth) + im["file"].lstrip("/")
    spec = p["specs"][0][1] if p["specs"] else ""
    if p["price_usd"] is None:
        buy = '<p class="price">On request</p><a class="btn btn-line btn-sm" href="' + u + '#quote">Get quote</a>'
    elif p["online"]:
        buy = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"])}</span></p><button class="btn btn-acc btn-sm add" type="button"{addattrs(p)}>Add to cart</button>'
    else:
        buy = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"])}</span><small>Price on quote</small></p><a class="btn btn-line btn-sm" href="{u}#quote">Get quote</a>'
    return (f'<li class="card"><figure class="ph" data-sku="{E(p["sku"])}">{imgtag(src, SRC.get(p["sku"]), im["alt"], 400, 300, True)}'
            f'<span class="tag">{E(p["leaf"])}</span></figure><div class="cb"><h3><a href="{u}">{E(p["name"])}</a></h3>'
            f'<p class="spec">{E(spec)}</p><div class="buy">{buy}</div></div></li>')

def head(title, desc, canon, depth, jsonld, og_img=None, robots="index, follow, max-image-preview:large"):
    icon = rel(depth) if MODE == "preview" else "/"
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{canon}">
<link rel="alternate" hreflang="x-default" href="{canon}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#121820">
<link rel="icon" href="{icon}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{icon}favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="{icon}apple-touch-icon.png">
<link rel="manifest" href="{icon}site.webmanifest">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});
function hkImg(i){{var f=i.getAttribute('data-fb');if(f&&i.src!==f){{i.removeAttribute('data-fb');i.src=f}}else{{i.remove()}}}}</script>
<meta property="og:type" content="{'product' if og_img else 'website'}"><meta property="og:site_name" content="Huskron">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">{f'<meta property="og:image" content="{og_img}">' if og_img else ''}<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800;900&family=Inter:wght@400;500;600&display=swap">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False, separators=(",", ":"))}</script>
<style>{CSS}{PCSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{fix_links(HEADER, depth)}
"""

JS = r"""<script>
{
 const RATE_EUR=0.91,EU=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE'];
 let CUR='';try{CUR=localStorage.getItem('hk-cur')||''}catch(e){}
 if(CUR!=='USD'&&CUR!=='EUR'){const r=((navigator.language||'').split('-')[1]||'').toUpperCase();CUR=EU.includes(r)?'EUR':'USD'}
 const fmt=n=>{const v=CUR==='EUR'?n*RATE_EUR:n;try{return new Intl.NumberFormat('en',{style:'currency',currency:CUR,maximumFractionDigits:0,minimumFractionDigits:0}).format(Math.round(v))}catch(e){return (CUR==='EUR'?'€':'$')+Math.round(v).toLocaleString('en-US')}};
 document.querySelectorAll('.pv').forEach(e=>e.textContent=fmt(+e.dataset.usd));
 document.querySelectorAll('.curnote').forEach(n=>n.hidden=CUR!=='EUR');
 const gm=document.getElementById('gm');
 document.querySelectorAll('.thumbs button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.thumbs button').forEach(x=>x.setAttribute('aria-current',x===b));
  const i=gm.querySelector('img'),t=b.querySelector('img');
  if(t){if(i){i.src=t.src;i.alt=t.alt}else{const n=t.cloneNode();n.removeAttribute('loading');n.width=800;n.height=600;gm.prepend(n)}}}));
 const ck=document.getElementById('ck');let cs='';try{cs=localStorage.getItem('hk-consent')||''}catch(e){}
 const setC=v=>{try{localStorage.setItem('hk-consent',v)}catch(e){}gtag('consent','update',{analytics_storage:v==='grant'?'granted':'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});ck.hidden=true};
 if(cs)setC(cs);else ck.hidden=false;
 ck.querySelectorAll('[data-ck]').forEach(b=>b.addEventListener('click',()=>setC(b.dataset.ck)));
 const co=document.getElementById('ck-open');if(co)co.addEventListener('click',e=>{e.preventDefault();ck.hidden=false});
 const hkItems=()=>{try{return JSON.parse(localStorage.getItem('hk-cart-items')||'[]')}catch(e){return []}};
 const hkCount=()=>hkItems().reduce((a,i)=>a+(+i.qty||0),0);
 const hkAdd=b=>{const d=b.dataset,it=hkItems(),x=it.find(i=>i.sku===d.sku);if(x)x.qty++;else it.push({sku:d.sku,name:d.name,usd:+d.usd,url:d.url,qty:1});
  try{localStorage.setItem('hk-cart-items',JSON.stringify(it));localStorage.setItem('hk-cart',hkCount())}catch(e){}};
 const cc=document.getElementById('cc');cc.textContent=hkCount();
 document.addEventListener('click',e=>{const b=e.target.closest('.add');if(!b)return;hkAdd(b);cc.textContent=hkCount();const t=b.textContent;b.textContent='Added';setTimeout(()=>b.textContent=t,1400)});
 document.getElementById('lang').addEventListener('change',e=>{location.href=e.target.value});
 const f=document.getElementById('qform'),ok=document.getElementById('qok');
 if(f)f.addEventListener('submit',e=>{e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}ok.hidden=false;ok.textContent=/huskron\.com$/.test(location.hostname)?'Thank you. Our sales team will reply within one working day.':'Preview only: on huskron.com this form will send your request to the sales team.'});
}
</script>"""

def tail(depth, quote_href="#quote"):
    mbar = f'<div class="mbar"><a class="btn btn-line" style="color:#fff" href="{link("contact/", depth)}#whatsapp">WhatsApp</a><a class="btn btn-acc" href="{quote_href}">Request a quote</a></div>'
    return f"</main>\n{fix_links(FOOTER, depth)}\n{CK}{mbar}\n{JS}\n</body>\n</html>\n"

COUNTRIES = ["United States","Germany","France","Italy","Spain","United Kingdom","Turkey","Chile","Argentina","Mexico","Ukraine","Uzbekistan","Iran","Egypt","Morocco","Saudi Arabia","Australia","Other"]
def quote_form(p):
    opts = "".join(f"<option>{c}</option>" for c in COUNTRIES)
    return f"""<section class="band" id="quote" aria-labelledby="hq"><div class="wrap pq">
 <aside><p class="kicker">{'Bulk orders and other countries' if p['online'] else 'Built to order'}</p><h2 id="hq">Request a quote for the {E(p['sku'])}</h2>
 <p>{'Ordering several units, or shipping outside the USA and Europe? Tell us where the machine is going and we will send a delivered price.' if p['online'] else 'Tell us your country and power supply. We reply with the delivered price, lead time and freight within one working day.'}</p>
 <p>sales@huskron.com</p></aside>
 <form id="qform" novalidate>
  <label>Name<input name="name" autocomplete="name" required></label>
  <label>Email<input name="email" type="email" autocomplete="email" required></label>
  <label>Country<select name="country" required><option value="">Choose country</option>{opts}</select></label>
  <label>Quantity<input name="qty" type="number" min="1" value="1"></label>
  <label class="full">Machine<input name="product" value="{E(p['name'])} ({E(p['sku'])})" readonly></label>
  <label class="full">Message<textarea name="msg" placeholder="Power supply, crop, daily capacity, delivery address"></textarea></label>
  <button class="btn btn-acc full" type="submit">Send request</button>
  <p class="ok" id="qok" role="status" hidden></p>
 </form></div></section>"""

def shipping(p):
    if p["online"]:
        return f'<p class="ship">{TRUCK}<span>Free shipping to the USA and Europe. To order from other countries, please <a href="#quote">contact us</a>.</span></p>'
    return f'<p class="ship">{TRUCK}<span>Shipped worldwide by sea or road. Freight is quoted to your door together with the machine.</span></p>'

def product_page(p):
    depth = 2
    canon = f"{BASE}/products/{p['url_slug']}/"
    imgs = p["images"]
    isrc = lambda f: f if MODE == "site" else rel(depth) + f.lstrip("/")
    main_im = imgtag(isrc(imgs[0]["file"]), SRC.get(p["sku"]), imgs[0]["alt"])
    thumbs = ""
    if len(imgs) > 1:
        thumbs = '<ul class="thumbs" aria-label="Product photos">' + "".join(
            f'<li><button type="button" aria-current="{str(i==0).lower()}" aria-label="Photo {i+1}">{i+1}<img src="{E(isrc(im["file"]))}" alt="{E(im["alt"])}" width="152" height="116" loading="lazy" onerror="this.remove()"></button></li>'
            for i, im in enumerate(imgs[:8])) + "</ul>"
    facts = "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in p["specs"][:4])
    if p["price_usd"] is None:
        pr = '<p class="price">Price on request</p>'
        acts = '<a class="btn btn-acc" href="#quote">Request a quote</a>'
    elif p["online"]:
        pr = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"])}</span><small>Incl. free shipping to the USA and EU</small></p>'
        acts = f'<button class="btn btn-acc add" type="button"{addattrs(p)}>Add to cart</button><a class="btn btn-line" href="#quote">Request a quote</a>'
    else:
        pr = f'<p class="price"><span class="pv" data-usd="{p["price_usd"]:.0f}">{price_txt(p["price_usd"])}</span><small>Ex works, freight quoted separately</small></p>'
        acts = '<a class="btn btn-acc" href="#quote">Request a quote</a><a class="btn btn-line" href="' + link("contact/", depth) + '#whatsapp">Ask on WhatsApp</a>'
    body = "".join(f"<p>{E(x)}</p>" for x in p["body"])
    feats = "".join(f"<li>{CHECK}<span>{E(x)}</span></li>" for x in p["features"])
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td></tr>' for a, b in p["specs"])
    rel_p = sorted([q for q in CATS[p["leaf"]] if q is not p],
                   key=lambda q: abs((q["price_usd"] or 99999) - (p["price_usd"] or 99999)))[:4]
    related = ""
    if rel_p:
        related = (f'<section class="band" aria-labelledby="hr" style="padding-top:0"><div class="wrap"><div class="head"><h2 id="hr">More {E(p["leaf"].lower())}</h2>'
                   f'<a class="btn btn-line btn-sm" href="{link(p["cat_slug"] + "/", depth)}">See all {len(CATS[p["leaf"]])}</a></div>'
                   f'<ul class="grid catgrid">{"".join(card(q, depth) for q in rel_p)}</ul></div></section>')
    offer = {"@type": "Offer", "url": canon, "priceCurrency": "USD", "availability": "https://schema.org/InStock",
             "itemCondition": "https://schema.org/NewCondition", "seller": {"@id": BASE + "/#org"}}
    if p["price_usd"] is not None: offer["price"] = f'{p["price_usd"]:.0f}'
    if p["online"]:
        offer["shippingDetails"] = {"@type": "OfferShippingDetails", "shippingRate": {"@type": "MonetaryAmount", "value": 0, "currency": "USD"},
            "shippingDestination": [{"@type": "DefinedRegion", "addressCountry": c} for c in ["US"] + EU]}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "@id": canon + "#product", "name": p["name"], "sku": p["sku"], "mpn": p["sku"],
         "description": p["short"], "category": p["category"], "brand": {"@type": "Brand", "name": "Huskron"},
         "image": [BASE + im["file"] for im in imgs[:8]], "url": canon,
         "additionalProperty": [{"@type": "PropertyValue", "name": a, "value": b} for a, b in p["specs"]],
         **({"offers": offer} if p["price_usd"] is not None else {})},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["leaf"], "item": f'{BASE}/{p["cat_slug"]}/'},
            {"@type": "ListItem", "position": 3, "name": p["name"], "item": canon}]}]}
    out = head(p["meta_title"], p["meta_description"], canon, depth, ld, BASE + imgs[0]["file"])
    out += f"""<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{link('', depth)}">Home</a></li><li><a href="{link(p['cat_slug'] + '/', depth)}">{E(p['leaf'])}</a></li><li aria-current="page">{E(p['sku'])}</li></ol></nav>
<main id="main">
<section class="band" style="padding-top:24px" aria-labelledby="h1"><div class="wrap pd">
 <div class="gal"><figure class="ph" id="gm" data-sku="{E(p['sku'])}">{main_im}</figure>{thumbs}</div>
 <div class="bb">
  <p class="kicker">{E(p['leaf'])}</p>
  <h1 id="h1">{E(p['name'])}</h1>
  <div class="model"><span>Model {E(p['sku'])}</span><span class="stock">In stock</span><span>Made in Turkey</span></div>
  <p class="sd">{E(p['short'])}</p>
  {'<dl class="facts">' + facts + '</dl>' if facts else ''}
  <div class="pbox">{pr}</div>
  <p class="curnote" hidden>Euro prices are converted from USD at 1 USD = 0.91 EUR.</p>
  <div class="acts">{acts}</div>
  {shipping(p)}
  <ul class="trust"><li>Card or bank transfer payment</li><li>Sales support in 7 languages</li><li>Spare parts available from our catalogue</li></ul>
 </div>
</div></section>
<section class="band drafting" style="background-color:var(--soft)" aria-labelledby="ho"><div class="wrap">
 <div class="ov"><div class="txt"><p class="kicker">Overview</p><h2 id="ho">How the {E(p['sku'])} works for you</h2>{body}</div>
 <div><p class="kicker">Key features</p><ul class="feat">{feats}</ul></div></div>
 <div class="sheet"><table><caption>Specification sheet <span>{E(p['sku'])}</span></caption><tbody>{rows}</tbody></table></div>
</div></section>
{quote_form(p)}
{related}
"""
    out += tail(depth)
    return out

def cat_page(leaf, items):
    depth = 1
    slug = items[0]["cat_slug"]
    canon = f"{BASE}/{slug}/"
    items = sorted(items, key=lambda q: (q["price_usd"] is None, q["price_usd"] or 0))
    top = items[0]["category"].split(" > ")[0]
    sibs = sorted({q["leaf"] for q in P if q["category"].split(" > ")[0] == top})
    sub = ""
    if len(sibs) > 1:
        sub = '<nav class="subnav" aria-label="' + E(top) + '">' + "".join(
            f'<a href="{link(CATS[s][0]["cat_slug"] + "/", depth)}"' + (' aria-current="page"' if s == leaf else "") + f'>{E(s)}</a>' for s in sibs) + "</nav>"
    prices = [q["price_usd"] for q in items if q["price_usd"]]
    intro = INTRO.get(leaf, f"{leaf} from Huskron, manufactured in Turkey and shipped worldwide.")
    title = f"{leaf} – Prices & Specifications | Huskron"
    desc = f"{intro} {len(items)} models" + (f" from ${min(prices):,.0f}" if prices else "") + ". Free shipping to the USA and Europe up to $3,000."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": leaf, "url": canon, "description": intro,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f'{BASE}/products/{q["url_slug"]}/', "name": q["name"]} for i, q in enumerate(items)]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": leaf, "item": canon}]}]}
    out = head(title, desc, canon, depth, ld)
    out += f"""<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{link('', depth)}">Home</a></li><li aria-current="page">{E(leaf)}</li></ol></nav>
<main id="main"><section class="band" style="padding-top:24px" aria-labelledby="h1"><div class="wrap">
 <div class="head"><div><p class="kicker">{E(top)}</p><h1 id="h1">{E(leaf)}</h1><p>{E(intro)}</p><p class="count">{len(items)} models{f" · from {price_txt(min(prices))}" if prices else ""}</p></div></div>
 {sub}
 <ul class="grid catgrid">{"".join(card(q, depth) for q in items)}</ul>
 <p class="shipnote">Free shipping to the USA and Europe on machines up to $3,000. To order from other countries, please contact us.</p>
</div></section>
"""
    out += tail(depth, link("", depth) + "#quote" if MODE == "site" else link("", depth) + "#quote")
    return out

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

for p in P:
    write(os.path.join(OUT, "products", p["url_slug"], "index.html"), product_page(p))
for leaf, items in CATS.items():
    write(os.path.join(OUT, items[0]["cat_slug"], "index.html"), cat_page(leaf, items))

if MODE == "site":
    urls = [BASE + "/"] + [f"{BASE}/{l}/" for l in ("es", "fr", "ar", "ru", "it", "tr")]
    urls += [f'{BASE}/{items[0]["cat_slug"]}/' for items in CATS.values()]
    urls += [f'{BASE}/products/{p["url_slug"]}/' for p in P]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write(os.path.join(OUT, "sitemap.xml"), sm)
    write(os.path.join(OUT, "robots.txt"), "User-agent: *\nAllow: /\n\nSitemap: https://huskron.com/sitemap.xml\n")
json.dump(sorted({p["cat_slug"] for p in P}), open(os.path.join(ROOT, "products/cats.json"), "w"))
json.dump({p["sku"]: p["url_slug"] for p in P}, open(os.path.join(ROOT, "products/url_map.json"), "w"), indent=0)
print(MODE, len(P), "products,", len(CATS), "categories ->", OUT)
