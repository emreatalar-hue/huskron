#!/usr/bin/env python3
"""TL havale fiyatları (yalnız /tr/ sayfaları): data/tl_fiyat.json. .github/workflows/eur-kur.yml günde üç kez çalıştırır.

Kaynak kadmec.com'un merchant XML'idir. XML yalnız izinli sunucu adresinden okunabildiği için (Kadıoğlu izni) onu canlı
sitenin sunucusu çeker (server.js, /api/tl-fiyat, en çok 6 saatte bir) ve bu betik oradan alır. Orası veremezse aynı XML'i
okuyan pesinkaca.com listesi (yalnız Kadıoğlu, Kadmec ve Nutmec markalı ürünler) kullanılır; o da yoksa son fiyatlar kalır.
XML'de o an bulunmayan ürünün son bilinen fiyatı korunur. 0 fiyat ve inandırıcı olmayan sıçrama (0,4 katın altı, 2,5 katın
üstü) yazılmaz, uyarı verilir. İlk değerler: ürün listesiyle birlikte alınan TL fiyatları (huskron_price_try)."""
import csv, gzip, html, json, os, re, sys, urllib.request
from datetime import datetime, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "data", "tl_fiyat.json")
OWN = os.environ.get("TL_KAYNAK", "https://huskron.com/api/tl-fiyat")
PK = "https://pesinkaca.com/feed/google.xml.gz"
norm = lambda s: re.sub(r"\s+", "", s).upper()

def get(url, timeout):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "huskron-build/1.0", "Accept-Encoding": "identity"}), timeout=timeout)
    b = r.read(80_000_000)
    return gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b

def own():
    d = json.loads(get(OWN, 150))
    p = {norm(k): float(v) for k, v in d["prices"].items()}
    if len(p) < 100: raise ValueError(f"only {len(p)} prices")
    return p, "kadmec.com merchant XML"

def pesinkaca():
    p = {}
    for i in re.findall(r"<item>.*?</item>", get(PK, 180).decode("utf-8", "replace"), re.S):
        g = lambda k: html.unescape((re.search(rf"<g:{k}>(.*?)</g:{k}>", i, re.S) or [0, ""])[1]).strip()
        if not re.match(r"(?i)(kadıoğlu|kadioglu|kadmec|nutmec)", g("brand")) or not g("price").endswith("TRY"): continue
        p[norm(g("id"))] = float(g("price").split()[0])
    if len(p) < 100: raise ValueError(f"only {len(p)} prices")
    return p, "kadmec.com merchant XML (pesinkaca.com listesi üzerinden)"

def main():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "data/huskron-products-en.csv"), encoding="utf-8")))
    base = {r["SKU"]: float(r["Meta: huskron_price_try"] or 0) for r in rows}
    old = json.load(open(FILE, encoding="utf-8")) if os.path.exists(FILE) else {"prices": {}}
    cur = {s: old["prices"].get(s) or v for s, v in base.items() if (old["prices"].get(s) or v) > 0}
    new, src = None, None
    for f in (own, pesinkaca):
        try: new, src = f(); break
        except Exception as e: print(f"{f.__name__}: {e.__class__.__name__}: {e}")
    if not new:
        print("no source available; last known prices kept")
        if not cur: sys.exit(1)
        new, src = {}, old.get("source", "ürün listesi")
    changed, missing = [], []
    for s in base:
        v = new.get(norm(s))
        if v is None: missing.append(s); continue
        if v <= 0: continue
        o = cur.get(s)
        if o and not 0.4 <= v / o <= 2.5: print(f"WARN {s}: {o} -> {v} not plausible, kept"); continue
        if o != v: changed.append(f"{s} {o} -> {v}"); cur[s] = v
    cur = {k: (int(v) if v == int(v) else v) for k, v in sorted(cur.items())}
    print(f"{len(cur)} prices · {len(changed)} changed · {len(missing)} not in the XML (last price kept): {missing}")
    for c in changed[:40]: print("  ", c)
    if cur != old["prices"]:
        d = {"source": src, "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "prices": cur}
        tmp = FILE + ".tmp"; json.dump(d, open(tmp, "w", encoding="utf-8"), indent=0, ensure_ascii=False); os.replace(tmp, FILE); print("written")
if __name__ == "__main__": main()
