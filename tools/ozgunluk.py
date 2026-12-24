#!/usr/bin/env python3
"""Özgünlük ölçümü: Türkçe ürün açıklamalarının Kadıoğlu XML'indeki metinle 5 kelimelik ortak dizi oranı ve sitedeki
ürünlerin birbirine benzerliği. Kaynak metin siteden yayınlanmaz; yalnız parmak izleri (/api/tl-fiyat?ozet) okunur."""
import base64, collections, itertools, json, os, re, struct, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "products"))
from avail import load_tr
def words(s): return re.findall(r"[^\W_]+", s.replace("İ", "i").replace("I", "ı").lower())
def grams(s, n=5): w = words(s); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
def fnv(s):
    h = 2166136261
    for b in s.encode(): h = (h ^ b) * 16777619 & 0xffffffff
    return h
T = {k: " ".join([c["short"]] + list(c["body"]) + list(c["features"])) for k, c in load_tr("tr").items()}
if __name__ == "__main__":
    src = json.load(urllib.request.urlopen(sys.argv[1] if len(sys.argv) > 1 else "https://huskron.com/api/tl-fiyat?ozet", timeout=170))
    key = lambda s: re.sub(r"\s+", "", s).upper()
    S = {key(k): set(struct.unpack(f"<{len(b) // 4}I", b)) for k, v in src.items() for b in [base64.b64decode(v)]}
    r = []
    for k, t in T.items():
        if key(k) in S:
            g = grams(t); hit = [x for x in g if fnv(x) in S[key(k)]]
            r.append((len(hit) / max(1, len(g)), k, len(S[key(k)]), hit[:4]))
    r.sort(reverse=True)
    print(f"kaynakla karşılaştırılan {len(r)} ürün · ortalama ortak metin %{100 * sum(x[0] for x in r) / len(r):.1f} · %10 üstü {sum(x[0] > .1 for x in r)} · %5 üstü {sum(x[0] > .05 for x in r)}")
    for x in r[:25]: print(f"  %{100 * x[0]:.1f} {x[1]} (kaynak {x[2]} dizi) {x[3]}")
