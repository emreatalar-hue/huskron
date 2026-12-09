#!/usr/bin/env python3
"""Post-process built homepages: shipping class on cards, finder and cart (desi rule, 2 Dec 2026)."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "products"))
from ui import UI
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site")
SHIP = json.load(open(os.path.join(ROOT, "products/ship.json")))
UM = json.load(open(os.path.join(ROOT, "products/url_map.json")))
OLD = json.load(open(os.path.join(ROOT, "products/old_slugs.json")))
slug2sku = {v: k for k, v in UM.items()}; slug2sku.update(OLD)
HKS = {sl: [SHIP[s]["mode"][0], SHIP[s]["desi"] or 0, s] for sl, s in slug2sku.items() if s in SHIP}
CARD = re.compile(r'(<li class="card"[^>]*>.*?</li>)', re.S)

def fix_card(m, U):
    c = m.group(1)
    a = re.search(r'href="(?:/[a-z]{2})?/products/([^/"]+)/"', c)
    if not a or a.group(1) not in HKS or 'class="pv"' not in c: return c
    mode, desi, sku = HKS[a.group(1)]
    attrs = f' data-sku="{sku}" data-mode="{"quote" if mode == "q" else "order"}" data-desi="{desi}"'
    if mode == "q":
        c = re.sub(r'(<span class="pv"[^>]*>[^<]*</span>)', r'\1<small>' + U["onquote"] + '</small>', c, 1)
        c = re.sub(r'<button class="btn btn-acc btn-sm add" type="button">[^<]*</button>',
                   f'<button class="btn btn-line btn-sm add" type="button"{attrs}>{U["add_q"]}</button>', c, 1)
    else:
        c = re.sub(r'(<span class="pv"[^>]*>[^<]*</span>)', r'\1<small>' + U["incl"] + '</small>', c, 1)
        c = c.replace('<button class="btn btn-acc btn-sm add" type="button">', f'<button class="btn btn-acc btn-sm add" type="button"{attrs}>', 1)
    return c

for lang in UI:
    f = os.path.join(SITE, "" if lang == "en" else lang, "index.html")
    h = open(f, encoding="utf-8").read()
    if "const HKS=" in h: continue
    U = UI[lang]
    h = CARD.sub(lambda m: fix_card(m, U), h)
    # finder: decide by shipping class, not by price
    h, n1 = re.subn(r"\(m\[2\]<=3000\?'<button type=\"button\" class=\"btn btn-acc add\" ",
                    "((HKS[m[6]]?HKS[m[6]][0]==='o':m[2]<=3000)?'<button type=\"button\" class=\"btn btn-acc add\" data-mode=\"order\" data-desi=\"'+(HKS[m[6]]?HKS[m[6]][1]:'')+'\" data-sku=\"'+esc(HKS[m[6]]?HKS[m[6]][2]:m[0])+'\" ", h)
    h, n2 = re.subn(r"(</button>'):'<a class=\"btn q\" href=\"#quote\" data-p=\"'\+esc\(m\[0\]\)\+'\">([^<]*)</a>'\)",
                    lambda m: m.group(1) + ":(HKS[m[6]]&&m[2]?'<button type=\"button\" class=\"btn btn-line add\" data-mode=\"quote\" data-desi=\"'+HKS[m[6]][1]+'\" data-sku=\"'+esc(HKS[m[6]][2])+'\" data-usd=\"'+m[2]+'\" data-name=\"'+esc(m[0])+'\" data-url=\"'+PFX+esc(m[6])+'/\">'+HKQ+'</button>':'<a class=\"btn q\" href=\"#quote\" data-p=\"'+esc(m[0])+'\">" + m.group(2) + "</a>'))", h)
    # cart item keeps its shipping class
    h, n3 = re.subn(r"it\.push\(\{sku,name:nm,usd,url,qty:1\}\)",
                    "{const k=(url.match(/products\\/([^/]+)/)||[])[1];const z=HKS[k];it.push({sku,name:nm,usd,url,qty:1,mode:b.dataset.mode||(z?(z[0]==='q'?'quote':'order'):'order'),desi:+(b.dataset.desi||(z?z[1]:0))||null})}", h)
    pfx = "/products/" if lang == "en" else f"/{lang}/products/"
    m = re.search(r"data-url=\"'\+?'?(/[a-z]{2}/products/|/products/)", h)
    inj = f"<script>const HKS={json.dumps(HKS, separators=(',', ':'))},HKQ={json.dumps(U['add_q'], ensure_ascii=False)},PFX={json.dumps(pfx)};</script>\n<script>\n{{"
    assert "<script>\n{\nconst HKM=" in h, lang
    h = h.replace("<script>\n{\nconst HKM=", inj + "\nconst HKM=", 1)
    open(f, "w", encoding="utf-8").write(h)
    print(lang, "cards/finder/cart patched:", n1, n2, n3, "HKS" in h)
