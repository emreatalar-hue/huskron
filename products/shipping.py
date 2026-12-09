#!/usr/bin/env python3
"""Shipping class per product, from the packing-size sheet (data/pack/pack.json, exported from
Paket-Olculeri xlsx). Desi = max(L*W*H/3000, gross kg).
  mode "quote": over 100 desi (or large machine with unknown size) -> quote list, price excl. shipping
  mode "order": up to 100 desi -> online order, shipping calculated per country from the carrier table
Writes products/ship.json and dist/huskron-desi-list.xlsx."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(os.path.join(ROOT, "dist/huskron-products-en.json"), encoding="utf-8"))
PACK = json.load(open(os.path.join(ROOT, "data/pack/pack.json"), encoding="utf-8"))
LIMIT = 100

# Products without measured packages that are clearly small parcels (tools, parts, accessories).
SMALL_CATS = {"Trimmer Heads & Accessories", "Harvest Spare Parts", "Lawn Tools", "Camping Stoves & Grills", "Olive Tools", "Caravan & Trailer"}
SMALL_SKUS = set("""KH100 KH101 KH100D XN1 YC300HER412 YC300H YC300EKOH YC300EKO YC300 YC301A YC301AUC2 YC301AUC4 NANO1 NANO2 NANO3 NANOKB2 APT1
YC102LITE YC101EKO YC102EKO YC401 YC401EKO 4JETDANSEKO 6JETDANSEKO 6JETDNS YC6JETEKO
KM52 KM12S N3040 N2530 EU-PROFI Vip1 KF85B KF93 KF90 KF100B KF01 KF77 MGF1 MG05L MG03-S MG3L NG7 EU10
C1 C1E C3 C3A C10 C10P CKK45 cikcik TE1 EM25 EM25P EM25WL EM50 EM50P EM60 EMC GM100 GM200 DM1509 MT50 MT100 ROCKET1 ROCKET1B CTA1500
FP45B TSP45F FSP12W SSP-14S SP18W FB18W CR18W SSP-18S KE20 GCS LM30W UT05
HM110A HM110AS HM110AO HMA100 HMA100K HM115BG HM130P X75L X75S TR100X SMARTHOLDER S4532 S632 S8425
CKS90160S CKS130S KDR202 KDM205 KDM205U KDM505T
CKS40RN CKS80RN CKS130RN PF650F 63840Y 63286Y 63273Y 63230Y EM10 EM13 KE201 KE202 KE1001 KE1002 KE100 MSK110 KA001 SPDK1""".split()) | {"EU PROFI"}

out = {}
for p in P:
    s = p["sku"]; leaf = p["category"].split(" > ")[-1]
    r = PACK.get(s)
    if r and r.get("L"):
        vol = r["L"] * r["W"] * r["H"] / 3000.0
        desi = round(max(vol, r["kg"] or 0), 1)
        mode = "quote" if desi > LIMIT else "order"
        src = "sheet"
        info = dict(L=r["L"], W=r["W"], H=r["H"], kg=r["kg"], pkg=r["pkg"], status=r["status"], show=(r["status"] == "Net"))
    else:
        desi = None; info = {}
        small = leaf in SMALL_CATS or s in SMALL_SKUS or (leaf == "Spare Parts & Accessories" and s not in {"KA1300", "PL1900", "KSP1"})
        mode = "order" if small else "quote"
        src = "estimate-small" if small else "estimate-large"
    if p["price_usd"] is None or p["price_usd"] > 3000:
        mode = "quote"           # price on request or above the online limit stays a quote item
    out[s] = dict(desi=desi, mode=mode, src=src, **info)

json.dump(out, open(os.path.join(ROOT, "products/ship.json"), "w"), ensure_ascii=False, indent=0)

if "--xlsx" in sys.argv:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook(); ws = wb.active; ws.title = "Huskron kargo sınıfı"
    hdr = ["Kod", "Ürün", "Kategori", "Fiyat (USD)", "Uzunluk", "Genişlik", "Yükseklik", "Brüt kg", "Desi", "Sitede", "Kaynak", "Ölçü durumu"]
    ws.append(hdr)
    for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="121820")
    yellow = PatternFill("solid", fgColor="FFF2B3")
    lab = {"order": "Online sipariş, kargo ülkeye göre", "quote": "Talep listesi, kargo hariç"}
    srcl = {"sheet": "Paket ölçüleri listesi", "estimate-small": "Ölçü yok, küçük koli varsayıldı", "estimate-large": "Ölçü yok, büyük makine varsayıldı"}
    for p in P:
        d = out[p["sku"]]
        row = [p["sku"], p["name"], p["category"].split(" > ")[-1], p["price_usd"], d.get("L"), d.get("W"), d.get("H"), d.get("kg")]
        ws.append(row + [None, lab[d["mode"]], srcl[d["src"]], d.get("status") or "Yok"])
        n = ws.max_row
        ws.cell(n, 9).value = f'=IF(COUNT(E{n}:H{n})=4,ROUND(MAX(E{n}*F{n}*G{n}/3000,H{n}),1),"")'
        if d["src"] != "sheet":
            for col in range(5, 9): ws.cell(n, col).fill = yellow
    for col, w in zip("ABCDEFGHIJKL", [14, 60, 26, 11, 10, 10, 10, 9, 8, 32, 32, 12]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
    n2 = wb.create_sheet("Açıklama")
    for line in ["Desi = (Uzunluk × Genişlik × Yükseklik) / 3000; brüt kg daha büyükse o kullanılır.",
                 "100 desi üzeri: ürün müşterinin talep listesine eklenir, fiyatta 'kargo hariç' yazar.",
                 "100 desi ve altı (ve 3.000 USD'ye kadar): online sipariş; kargo ücreti taşıyıcı listesi gelince ülkeye göre hesaplanacak.",
                 "Sarı hücreler: ölçü yok. Doldurduğunuzda bir sonraki derlemede ürün doğru sınıfa geçer.",
                 "Ölçüler sitede yalnızca 'Net' durumundaki ürünlerde görünür (nutmec.com kuralı)."]:
        n2.append([line])
    n2.column_dimensions["A"].width = 120
    wb.save(os.path.join(ROOT, "dist/huskron-desi-list.xlsx"))

from collections import Counter
print(Counter((v["mode"], v["src"]) for v in out.values()))
