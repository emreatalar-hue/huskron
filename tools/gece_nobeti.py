#!/usr/bin/env python3
"""Gece nöbeti: Emre'nin sitelerini yalnız okuyarak tarar, bulguları JSON yazar.
Kullanım: python3 tools/gece_nobeti.py [--cikti DIZIN] [--ornek 120] [alanadi ...]
Hiçbir form doldurmaz, hiçbir şeye tıklamaz. Ekran denetimi için playwright + Chrome gerekir."""
import argparse, collections, concurrent.futures as cf, datetime as dt, html, json, os, random, re, time
import urllib.request, urllib.error
from urllib.parse import urljoin, urlsplit, urlunsplit, quote

SITELER = {
    'sublue.com.tr': ['/saglik'], 'sublueizmir.com': [], 'adventureizmir.com': ['/healthz'],
    'pesinkaca.com': ['/sepet'], 'huskron.com': ['/es/', '/fr/', '/ar/', '/ru/', '/it/', '/tr/'],
    'atalarmarine.com': ['/surum.txt', '/blog'], 'epropulsionmotor.com': ['/saglik'],
}
# Haritada en az beklenen adres sayısı (2026-12-24 ölçümünün yaklaşık yarısı).
EN_AZ = {'sublue.com.tr': 35, 'sublueizmir.com': 23, 'adventureizmir.com': 1, 'pesinkaca.com': 6000,
         'huskron.com': 1400, 'atalarmarine.com': 4000, 'epropulsionmotor.com': 23}
UA = 'Mozilla/5.0 (GeceNobeti; site sahibinin denetimi)'
BOZUK = re.compile(r'\[object Object\]|Application error|Internal Server Error|>\s*(?:undefined|NaN|null)\s*<|(?:NaN|undefined)\s*(?:TL|₺|€|\$)')

def adres(u):
    p = urlsplit(u)
    return urlunsplit((p.scheme, p.netloc, quote(p.path, safe="/%:@!$&'()*+,;=~-._"), quote(p.query, safe="=&%/:?+,;@!$'()*~-._[]"), ''))

def al(u, yontem='GET', sinir=6_000_000):
    son = (0, b'', u, 0, '')
    for deneme in range(3):
        t = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(adres(u), headers={'User-Agent': UA}, method=yontem), timeout=30) as r:
                return r.status, r.read(sinir) if yontem == 'GET' else b'', r.geturl(), time.time() - t, r.headers.get('content-type', '')
        except urllib.error.HTTPError as e:
            son = (e.code, b'', u, time.time() - t, '')
            if e.code == 405 and yontem == 'HEAD':
                yontem = 'GET'; continue
            if e.code not in (429, 500, 502, 503, 504): return son
        except Exception as e:
            son = (0, str(e).encode(), u, time.time() - t, '')
        time.sleep(3 * (deneme + 1))
    return son

def harita(kok):
    kuyruk, sayfa, hata, gorulen = [kok + '/sitemap.xml'], [], [], set()
    while kuyruk:
        u = kuyruk.pop(0)
        if u in gorulen: continue
        gorulen.add(u)
        kod, g, *_ = al(u, sinir=60_000_000)
        if kod != 200: hata.append(f'{u} -> {kod}'); continue
        for l in re.findall(r'<loc>\s*(.*?)\s*</loc>', g.decode('utf-8', 'replace'), re.S):
            l = html.unescape(l)
            (kuyruk if l.split('?')[0].endswith('.xml') else sayfa).append(l)
    return list(dict.fromkeys(sayfa)), hata

def urunler(metin):
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', metin, re.S):
        try: yigin = [json.loads(b)]
        except Exception: yield None; continue
        while yigin:
            x = yigin.pop()
            if isinstance(x, list): yigin += x
            elif isinstance(x, dict):
                if 'Product' in (x.get('@type') if isinstance(x.get('@type'), list) else [x.get('@type')]):
                    o = x.get('offers') or {}
                    o = o[0] if isinstance(o, list) and o else o
                    yield {'ad': x.get('name'), 'fiyat': o.get('price', o.get('lowPrice')) if isinstance(o, dict) else None,
                           'birim': o.get('priceCurrency') if isinstance(o, dict) else None,
                           'stok': str(o.get('availability', '')).rsplit('/', 1)[-1] if isinstance(o, dict) else ''}
                yigin += [v for v in x.values() if isinstance(v, (list, dict))]

def tara(alan, ornek, tohum):
    kok = 'https://' + alan
    R = {'site': alan, 'bulgular': [], 'urun_ornekleri': []}
    ekle = lambda tur, yer, ayrinti='': R['bulgular'].append({'tur': tur, 'yer': yer, 'ayrinti': str(ayrinti)[:300]})
    sayfalar, hata = harita(kok)
    for h in hata: ekle('site haritası', h)
    R['haritadaki_sayfa'] = len(sayfalar)
    if len(sayfalar) < EN_AZ.get(alan, 1): ekle('site haritası', kok + '/sitemap.xml', f'{len(sayfalar)} adres var, en az {EN_AZ.get(alan, 1)} bekleniyor')
    yabanci = [s for s in sayfalar if urlsplit(s).netloc != alan]
    if yabanci: ekle('haritada başka alan adı', yabanci[0], f'{len(yabanci)} adres')
    sabit = [kok + '/'] + [kok + y for y in SITELER.get(alan, [])]
    kalan = [s for s in sayfalar if s not in sabit and s not in yabanci]
    secilen = sabit + (kalan if len(kalan) <= ornek else random.Random(f'{alan}{tohum}').sample(kalan, ornek))
    baglar, sureler, basliklar = collections.defaultdict(set), [], collections.defaultdict(list)
    with cf.ThreadPoolExecutor(4) as ex:
        for u, (kod, g, son, sure, tip) in zip(secilen, ex.map(al, secilen)):
            sureler.append((round(sure, 2), u))
            if kod != 200: ekle('açılmayan sayfa', u, f'kod {kod} {g.decode("utf-8", "replace")}'); continue
            if 'html' not in tip:
                if u in sayfalar: ekle('beklenmeyen içerik türü', u, tip)
                continue
            if u in sayfalar and son.rstrip('/') != adres(u).rstrip('/'): ekle('haritadaki adres yönleniyor', u, son)
            m = g.decode('utf-8', 'replace')
            # Betik ve stil içindeki "undefined" gibi sözler ziyaretçiye görünmez.
            gorunen = re.sub(r'<(script|style|template|noscript)\b.*?</\1>', ' ', m, flags=re.S | re.I)
            b = re.search(r'<title[^>]*>(.*?)</title>', m, re.S)
            if not b or not b.group(1).strip(): ekle('başlıksız sayfa', u)
            else: basliklar[html.unescape(b.group(1)).strip()].append(u)
            if not re.search(r'<h1\b', gorunen, re.I): ekle('h1 yok', u)
            z = BOZUK.search(gorunen)
            if z: ekle('bozuk metin', u, gorunen[max(0, z.start() - 60):z.end() + 60])
            if u in sayfalar and any('noindex' in x.lower() for x in re.findall(r'<meta\b[^>]*name="robots"[^>]*>', m, re.I)): ekle('haritada ama noindex', u)
            for p in urunler(m):
                if p is None: ekle('bozuk JSON-LD', u); continue
                R['urun_ornekleri'].append({'sayfa': u, **p})
                try:
                    if p['fiyat'] is not None and float(p['fiyat']) <= 0: ekle('sıfır fiyat', u, p)
                except ValueError: ekle('okunamayan fiyat', u, p)
            for h in re.findall(r'<(?:a|img)\b[^>]*?\s(?:href|src)=(?:"([^"]+)"|\'([^\']+)\')', gorunen):
                h = html.unescape(h[0] or h[1])
                if h.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'data:', 'whatsapp:')): continue
                t = urljoin(son, h).split('#')[0]
                if urlsplit(t).netloc in (alan, 'www.' + alan) and '/_next/image' not in t and '/cdn-cgi/' not in t: baglar[t].add(u)
        for b, us in basliklar.items():
            if len(us) > 1: ekle('aynı başlık', us[0], f'{len(us)} sayfa: {b}')
        yeni = [b for b in baglar if b not in secilen]
        random.Random(tohum).shuffle(yeni); yeni = yeni[:ornek * 4]
        for u, (kod, _, _, sure, _) in zip(yeni, ex.map(lambda x: al(x, 'HEAD'), yeni)):
            if kod >= 400 or kod == 0: ekle('kırık bağlantı', u, f'kod {kod}; geçtiği sayfa: {sorted(baglar[u])[0]}')
    R.update(bakilan_sayfa=len(secilen), bakilan_baglanti=len(yeni), en_yavas=sorted(sureler, reverse=True)[:3])
    kod, *_ = al(kok + '/bu-sayfa-yok-gece-nobeti')
    if kod == 200: ekle('olmayan sayfa 200 dönüyor', kok + '/bu-sayfa-yok-gece-nobeti')
    R['urun_ornekleri'] = random.Random(tohum).sample(R['urun_ornekleri'], min(10, len(R['urun_ornekleri'])))
    # Ekran için farklı yol derinliği/ilk bölümden birer sayfa
    tur = {}
    for u in secilen:
        y = [x for x in urlsplit(u).path.split('/') if x]
        if not re.search(r'\.(txt|xml|json)$|/(saglik|healthz)$', u): tur.setdefault((y[0] if y else '', len(y)), u)
    return R, list(tur.values())[:8]

def ekran(R, sayfalar, cikti):
    from playwright.sync_api import sync_playwright
    # Bilerek kaydırılan/kırpılan kapların içi, sabit katmanlar ve tamamen ekran dışındaki menüler sayılmaz.
    # body/html üzerindeki overflow-x: hidden|clip taşmayı gizlediği için öğe taraması koşulsuzdur.
    OLC = """()=>{const W=document.documentElement.clientWidth,k=[];
      const elenir=e=>{for(let x=e;x&&x!==document.body&&x!==document.documentElement;x=x.parentElement){const c=getComputedStyle(x);
        if(c.position==='fixed'||c.visibility==='hidden'||+c.opacity===0||x.getAttribute('aria-hidden')==='true')return true;
        if(x!==e&&c.overflowX!=='visible'){const r=x.getBoundingClientRect();if(r.right<=W+2&&r.left>=-2)return true}}return false};
      for(const e of document.querySelectorAll('body *')){
        const yazi=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
        if(!yazi&&!['IMG','BUTTON','INPUT','SELECT','TABLE','VIDEO','IFRAME'].includes(e.tagName))continue;
        const r=e.getBoundingClientRect();
        if(r.width<2||r.height<2||r.left>=W||r.right<=0||(r.right<=W+2&&r.left>=-2)||elenir(e))continue;
        k.push(e.tagName+'.'+String(e.getAttribute('class')||'').slice(0,50)+' ['+Math.round(r.left)+'..'+Math.round(r.right)+'] '+(e.innerText||'').trim().slice(0,40));if(k.length>3)break}
      const kok=getComputedStyle(document.documentElement).overflowX,govde=getComputedStyle(document.body).overflowX,gizli=v=>v==='hidden'||v==='clip';
      // Kök kaydırma gizliyse scrollWidth ekran dışındaki menüleri de sayar; ziyaretçi taşma görmez.
      const kapali=gizli(kok)||(kok==='visible'&&gizli(govde));
      return {tasma:kapali?0:document.documentElement.scrollWidth-W,k,
        gorsel:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')&&i.getBoundingClientRect().width>1).map(i=>i.currentSrc||i.src).slice(0,5)}}"""
    KAYDIR = """async()=>{const t=Date.now();for(let y=0;y<document.documentElement.scrollHeight&&Date.now()-t<15000;y+=innerHeight*0.8){
      scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,120))}await new Promise(r=>setTimeout(r,1200));scrollTo({top:0,behavior:'instant'});await new Promise(r=>setTimeout(r,200))}"""
    SAYAC = re.compile(r'google-analytics|googletagmanager|doubleclick|facebook\.|clarity\.ms|hotjar|mc\.yandex')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome', args=['--no-sandbox'])
        for w, h in ((390, 844), (1366, 900)):
            c = b.new_context(viewport={'width': w, 'height': h}, user_agent=None, is_mobile=w < 700, has_touch=w < 700)
            c.route(SAYAC, lambda r: r.abort())
            for i, u in enumerate(sayfalar):
                s, hatalar = c.new_page(), []
                s.on('pageerror', lambda e: hatalar.append(str(e)[:200]))
                bozuk = []
                s.on('response', lambda r: bozuk.append(f'{r.status} {r.url}') if r.status >= 400 and urlsplit(r.url).netloc == urlsplit(u).netloc else None)
                try:
                    s.goto(u, wait_until='load', timeout=45000); s.wait_for_timeout(1000)
                    s.evaluate(KAYDIR)
                    o = s.evaluate(OLC)
                    for x in list(dict.fromkeys(bozuk))[:5]: R['bulgular'].append({'tur': 'yüklenmeyen dosya', 'yer': u, 'ayrinti': f'{w} px: {x}'})
                    if o['tasma'] > 1 or o['k']: R['bulgular'].append({'tur': 'yatay taşma ya da kesilen öğe', 'yer': u, 'ayrinti': f"{w} px'te {o['tasma']} px; {o['k']}"})
                    for g in o['gorsel']: R['bulgular'].append({'tur': 'yüklenmeyen görsel', 'yer': u, 'ayrinti': g})
                    for e in dict.fromkeys(hatalar): R['bulgular'].append({'tur': 'JavaScript hatası', 'yer': u, 'ayrinti': f'{w} px: {e}'})
                    s.screenshot(path=os.path.join(cikti, f"{R['site']}-{w}-{i}.png"))
                except Exception as e:
                    R['bulgular'].append({'tur': 'ekran açılamadı', 'yer': u, 'ayrinti': f'{w} px: {str(e)[:150]}'})
                s.close()
            c.close()
        b.close()
    R['ekran_sayfalari'] = sayfalar

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('siteler', nargs='*'); a.add_argument('--cikti', default='/tmp/gece'); a.add_argument('--ornek', type=int, default=120)
    a = a.parse_args(); os.makedirs(a.cikti, exist_ok=True)
    tohum = dt.date.today().isoformat(); hepsi = []
    for alan in a.siteler or SITELER:
        t = time.time()
        try:
            R, sayfalar = tara(alan, a.ornek, tohum)
            try: ekran(R, sayfalar, a.cikti)
            except Exception as e: R['bulgular'].append({'tur': 'ekran denetimi yapılamadı', 'yer': alan, 'ayrinti': str(e)[:300]})
        except Exception as e:
            R = {'site': alan, 'bulgular': [{'tur': 'tarama yapılamadı', 'yer': alan, 'ayrinti': repr(e)[:300]}]}
        R['sure_sn'] = round(time.time() - t); hepsi.append(R)
        json.dump(hepsi, open(os.path.join(a.cikti, 'rapor.json'), 'w'), ensure_ascii=False, indent=1)
        print(alan, R.get('bakilan_sayfa'), 'sayfa', R.get('bakilan_baglanti'), 'bağlantı', R['sure_sn'], 'sn', dict(collections.Counter(x['tur'] for x in R['bulgular'])), flush=True)
