#!/usr/bin/env python3
"""Pre-deploy check for the built site (run after build_all.sh, before every push).
Exits 1 on any blocking error. Checks: required files, server.js syntax, JSON-LD validity,
inline script syntax (node --check, one page per template type and language), internal links,
hreflang targets, sitemap URLs, Docker files, image names vs the photo manifest."""
import csv, glob, json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
errors, warns = [], []
def err(m): errors.append(m)

for f in ["index.html", "sitemap.xml", "robots.txt", "404.html"]:
    if not os.path.exists(os.path.join(SITE, f)): err(f"missing site/{f}")
DEP = "deploy/" if os.path.exists(os.path.join(ROOT, "deploy/server.js")) else ""   # project layout vs repo layout
for f in [DEP + "server.js", DEP + "package.json", DEP + "Dockerfile", "deploy/img/fetch_images.py", "deploy/img/image-manifest.csv"]:
    if not os.path.exists(os.path.join(ROOT, f)): err(f"missing {f}")
node = subprocess.run(["node", "--version"], capture_output=True).returncode == 0
if node:
    r = subprocess.run(["node", "--check", os.path.join(ROOT, DEP + "server.js")], capture_output=True, text=True)
    if r.returncode: err("server.js syntax: " + r.stderr[:300])
r = subprocess.run([sys.executable, "-c", "import ast,sys;ast.parse(open(sys.argv[1]).read())", os.path.join(ROOT, "deploy/img/fetch_images.py")], capture_output=True, text=True)
if r.returncode: err("fetch_images.py syntax: " + r.stderr[-300:])

pages = sorted(glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True))
exists = lambda p: os.path.isfile(os.path.join(SITE, p.lstrip("/"))) or os.path.isfile(os.path.join(SITE, p.lstrip("/"), "index.html"))
manifest = {r["file"] for r in csv.DictReader(open(os.path.join(ROOT, "deploy/img/image-manifest.csv"), encoding="utf-8"))}
broken, js_done, kinds = {}, set(), set()
for f in pages:
    rel = os.path.relpath(f, SITE)
    h = open(f, encoding="utf-8").read()
    for m in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: json.loads(m)
        except Exception as e: err(f"{rel}: invalid JSON-LD ({e})")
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
for u, rel in list(broken.items())[:30]: err(f"broken link {u} (e.g. in {rel})")
if len(broken) > 30: err(f"... {len(broken) - 30} more broken links")
sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>https://huskron\.com(/[^<]*)</loc>", sm)
missing = [u for u in locs if not exists(u)]
if missing: err(f"sitemap: {len(missing)} URLs without a page, e.g. {missing[:3]}")
size = sum(os.path.getsize(p) for p in glob.glob(os.path.join(SITE, "**"), recursive=True) if os.path.isfile(p)) / 1e6
print(f"pages {len(pages)} · sitemap {len(locs)} · script checks {len(js_done)} · site {size:.0f} MB · node {'yes' if node else 'no'}")
for w in warns: print("WARN", w)
if errors:
    print(f"{len(errors)} ERROR(S):"); [print(" -", e) for e in errors[:60]]; sys.exit(1)
print("pre-deploy check: OK")
