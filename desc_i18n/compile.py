#!/usr/bin/env python3
"""python3 compile.py LANG BATCH  -> reads src/BATCH_LANG.py, translates specs with the glossary, writes LANG/BATCH.json"""
import importlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "src"))
from glossary import translate_spec
lang, batch = sys.argv[1], sys.argv[2]
T = importlib.import_module(f"{batch}_{lang}").T
P = {p["sku"]: p for p in json.load(open(os.path.join(H, "../dist/huskron-products-en.json"), encoding="utf-8"))}
out, bad = {}, []
for sku, (name, short, body, feats) in T.items():
    specs = []
    for a, b in P[sku]["specs"]:
        la, va, left = translate_spec(lang, a, b)
        if left: bad.append((sku, b, va, left))
        specs.append([la, va])
    out[sku] = dict(name=name, short=short, body=body, features=feats, specs=specs)
os.makedirs(os.path.join(H, lang), exist_ok=True)
json.dump(out, open(os.path.join(H, lang, batch + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(lang, batch, len(out), "products;", len(bad), "spec values with English left")
for x in bad: print("  ", x)
