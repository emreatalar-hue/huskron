"""Which products and categories exist in which language. Shared by i18n/build.py and products/build_catalog.py."""
import glob, json, os, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["en", "es", "fr", "ar", "ru", "it", "tr"]

def slugify(t):
    t = unicodedata.normalize("NFKD", t.replace("ı", "i")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def load_tr(lang):
    d = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "desc_i18n", lang, "*.json"))):
        if os.path.basename(f) == "hullers.json": continue   # superseded by g1..g5 (Dec 2026 rewrite)
        d.update(json.load(open(f, encoding="utf-8")))
    return d

def availability():
    P = json.load(open(os.path.join(ROOT, "dist/huskron-products-en.json"), encoding="utf-8"))
    um = json.load(open(os.path.join(ROOT, "products/url_map.json")))
    prods, cats = {}, {}
    bycat = {}
    for p in P:
        bycat.setdefault(p["category"].split(" > ")[-1], []).append(p["sku"])
    for l in LANGS:
        tr = {p["sku"] for p in P} if l == "en" else set(load_tr(l))
        prods[l] = {um[s] for s in tr if s in um}
        cats[l] = {slugify(c) for c, skus in bycat.items() if all(s in tr for s in skus)}
    return prods, cats
