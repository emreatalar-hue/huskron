#!/usr/bin/env python3
"""Build-time photo sync for huskron.com (runs inside the Docker build, which has internet access).
Reads every product from the kadmec.com Store API, matches it to our catalogue by product code (SKU),
checks the main photo against the photo we recorded for that code, converts to WebP and saves it
under the SEO file name from image-manifest.csv. Never fails the build: the site falls back to
the kadmec.com image for anything missing. Writes a check report next to <out> (not published)."""
import argparse, csv, io, json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

API = "https://kadmec.com/wp-json/wc/store/v1/products?per_page=100&page={}"
UA = {"User-Agent": "Mozilla/5.0 (Huskron image sync)"}
DEADLINE = time.time() + int(os.environ.get("PHOTO_TIME_LIMIT", "900"))  # never let the build hang: stop downloading after 15 min
MAXBYTES = 25 * 1024 * 1024
def get(url, tries=2):
    for i in range(tries):
        if time.time() > DEADLINE: raise TimeoutError("photo time limit reached")
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                b = r.read(MAXBYTES + 1)
                if len(b) > MAXBYTES: raise ValueError("file too large")
                return b
        except Exception:
            if i == tries - 1: raise
            time.sleep(1 + i * 2)
def base(u):  # file stem without WordPress size/scaled suffixes
    s = os.path.splitext(os.path.basename(u.split("?")[0]))[0].lower()
    return re.sub(r"(-scaled|-\d+x\d+|-e\d{10,})+$", "", s)
def norm(s): return re.sub(r"[^a-z0-9]", "", (s or "").lower())

ap = argparse.ArgumentParser(); d = os.path.dirname(os.path.abspath(__file__))
ap.add_argument("--out", default="images/products"); ap.add_argument("--max", type=int, default=1200); ap.add_argument("--quality", type=int, default=80)
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
man = {}
for r in csv.DictReader(open(os.path.join(d, "image-manifest.csv"), encoding="utf-8")): man.setdefault(r["sku"], []).append(r)
main = {r["sku"]: r["url"] for r in csv.DictReader(open(os.path.join(d, "main-images.csv"), encoding="utf-8"))}
nman = {norm(k): k for k in man}
src, page, rep = {}, 1, []
try:
    while page < 30:
        data = json.loads(get(API.format(page)))
        if not data: break
        for p in data:
            exact = p.get("sku") in man
            k = p.get("sku") if exact else nman.get(norm(p.get("sku")))
            if k and (exact or k not in src): src[k] = [im["src"] for im in p.get("images", [])]
        page += 1
except Exception as e:
    rep.append(f"API error on page {page}: {e}")
rep.append(f"API: {len(src)} of {len(man)} product codes found")
jobs = []
for sku, rows in man.items():
    urls = src.get(sku, [])
    if not urls:
        # code not in the API: use the photo recorded for this code
        if main.get(sku): urls = [main[sku]]; rep.append(f"{sku}: not in API, using recorded main photo only")
        else: rep.append(f"{sku}: NO SOURCE"); continue
    elif main.get(sku) and base(urls[0]) != base(main[sku]):
        if any(base(u) == base(main[sku]) for u in urls):
            urls = [u for u in urls if base(u) == base(main[sku])] + [u for u in urls if base(u) != base(main[sku])]
            rep.append(f"{sku}: gallery reordered so the recorded main photo comes first")
        else:
            rep.append(f"{sku}: main photo differs from recorded one ({base(urls[0])} vs {base(main[sku])}), recorded one used first")
            urls = [main[sku]] + urls[1:]
    if len(urls) < len(rows): rep.append(f"{sku}: {len(urls)} photos at source, {len(rows)} expected")
    for r in rows:
        i = int(r["index"]) - 1
        if i < len(urls): jobs.append((sku, urls[i], os.path.join(a.out, r["file"])))
def work(j):
    sku, u, dest = j
    if os.path.exists(dest): return True
    try:
        im = Image.open(io.BytesIO(get(u)))
        if im.width * im.height > 60_000_000: raise ValueError("image too large")
        im.draft("RGB", (a.max, a.max))          # JPEG: decode at reduced size, keeps memory low
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
        im.thumbnail((a.max, a.max)); tmp = dest + ".part"
        im.save(tmp, "WEBP", quality=a.quality, method=4); im.close(); os.replace(tmp, dest); return True
    except Exception as e:
        rep.append(f"{sku}: failed {os.path.basename(dest)} ({e})"); return False
with ThreadPoolExecutor(int(os.environ.get("PHOTO_THREADS", "3"))) as ex: res = list(ex.map(work, jobs))
rep.insert(0, f"saved {sum(res)} of {sum(map(len, man.values()))} photos ({len(jobs) - sum(res)} failed)")
open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\n".join(rep[:40]))
