#!/usr/bin/env python3
"""Write site/sitemap.xml and site/robots.txt from the finished pages (after tools/tl_pass.py; cart pages excluded).
<lastmod> is the day the page's own content last changed: data/sayfa_tarihleri.json keeps a digest and a date per page and a
date moves only when the digest changes. The digest covers the title, text and photos of <main>. Meta descriptions, prices, the
currency note, the shared quote form and the "more products" row are left out, so the daily price and rate job moves no dates.
The record is committed together with site/."""
import datetime, hashlib, html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = os.path.join(ROOT, "site"); REC = os.path.join(ROOT, "data/sayfa_tarihleri.json")
DROP = [re.compile(p, re.S) for p in (
    r"<script\b.*?</script>", r"<style\b.*?</style>", r'<section class="band" id="quote".*?</section>', r'<section class="band full rel".*?</section>',
    r'<p class="(?:price|count|curnote)\b.*?</p>', r'<span class="(?:pr )?pv".*?</span>(?:<small>.*?</small>)?', r'<li class="cur">.*?</li>', r"</?bdi[^>]*>")]
MONEY = re.compile(r"(?:US)?[$€]\s?\d[\d.,\s]*|\d[\d.,\s]*(?:€|\$|TL\b|EUR\b|USD\b)|\b\d{4}-\d{2}-\d{2}\b|\b\d{2}\.\d{2}\.\d{4}\b")

def digest(h):
    m = h[h.index("<main"):h.index("</main>")]
    for p in DROP: m = p.sub(" ", m)
    img = sorted(set(re.findall(r'<img[^>]*?\ssrc="([^"]+)"', m)))
    head = re.sub(r" \| Huskron$", "", re.search(r"<title>(.*?)</title>", h, re.S).group(1))
    t = html.unescape(re.sub(r"<[^>]+>", " ", head + " " + m)).replace("\u2060", "")
    t = re.sub(r"\s+", " ", MONEY.sub("#", re.sub(r"\s+", " ", t))).strip()
    return hashlib.sha256((t + "|" + " ".join(img)).encode()).hexdigest()[:12]

def main():
    rec = json.load(open(REC, encoding="utf-8")) if os.path.exists(REC) else {}
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()   # Istanbul
    new = {}
    for d, _, fs in os.walk(SITE):
        if "index.html" not in fs: continue
        rel = os.path.relpath(d, SITE).replace(os.sep, "/")
        if rel.split("/")[-1] == "cart": continue
        path = "/" if rel == "." else f"/{rel}/"
        k = digest(open(os.path.join(d, "index.html"), encoding="utf-8").read())
        old = rec.get(path)
        new[path] = old if old and old[0] == k else [k, today]
    urls = sorted(new, key=lambda u: (u.count("/"), u))
    with open(REC, "w", encoding="utf-8") as f: f.write("{\n" + ",\n".join(f"{json.dumps(u)}: {json.dumps(new[u])}" for u in sorted(new)) + "\n}\n")
    with open(os.path.join(SITE, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join(f"<url><loc>https://huskron.com{u}</loc><lastmod>{new[u][1]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(SITE, "robots.txt"), "w") as f: f.write("User-agent: *\nAllow: /\nDisallow: /cart/\nDisallow: /*/cart/\n\nSitemap: https://huskron.com/sitemap.xml\n")
    print("sitemap:", len(urls), "urls,", sum(v != rec.get(u) for u, v in new.items()), "new dates")

if __name__ == "__main__": main()
