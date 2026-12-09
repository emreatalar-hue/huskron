#!/usr/bin/env python3
"""Write site/sitemap.xml and site/robots.txt from the built pages (cart pages excluded)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = os.path.join(ROOT, "site")
urls = []
for d, _, fs in os.walk(SITE):
    if "index.html" in fs:
        rel = os.path.relpath(d, SITE).replace(os.sep, "/")
        if rel.split("/")[-1] == "cart": continue
        urls.append("https://huskron.com/" + ("" if rel == "." else rel + "/"))
urls.sort(key=lambda u: (u.count("/"), u))
open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(SITE, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /cart/\nDisallow: /*/cart/\n\nSitemap: https://huskron.com/sitemap.xml\n")
print("sitemap:", len(urls), "urls")
