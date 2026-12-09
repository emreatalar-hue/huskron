#!/usr/bin/env python3
"""Copy site/ to a folder where every root-absolute link is rewritten to a relative .../index.html link,
so the site can be browsed as static files (artifact preview, file://). Usage: relativize.py SRC DEST"""
import os, re, shutil, sys
src, dst = sys.argv[1], sys.argv[2]
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(src, dst)

def rel(u, up):
    u, _, frag = u.partition("#")
    p = u.lstrip("/")
    if p == "" or p.endswith("/"): p += "index.html"
    return up + p + ("#" + frag if frag else "")

for d, _, fs in os.walk(dst):
    for f in fs:
        if not f.endswith(".html"): continue
        path = os.path.join(d, f)
        depth = os.path.relpath(path, dst).count(os.sep)
        up = "../" * depth
        s = open(path, encoding="utf-8").read()
        s = s.replace("href=\"/products/'+esc(m[6])+'/\"", "href=\"" + up + "products/'+esc(m[6])+'/index.html\"")
        s = re.sub(r'(href|src|value)="(/(?!/)[^"]*)"', lambda m: f'{m.group(1)}="{rel(m.group(2), up)}"', s)
        open(path, "w", encoding="utf-8").write(s)
print("relativized", dst)
