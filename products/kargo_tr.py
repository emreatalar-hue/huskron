"""Shipping inside Türkiye on the Turkish pages (Emre's rule, 2026-12-24, same as pesinkaca.com): included in the price from
ESIK TL; cheaper products pay KARGO_TL once per product line, whatever the quantity. Abroad it is quoted after the order.
Used by tools/tl_pass.py (page texts, cart) and pages/yasal_tr.py (legal documents), so the rule is written in one place."""
ESIK, KARGO_TL = 1500, 300

def tl(v):
    s = f"{v:,.2f}" if v != int(v) else f"{int(v):,}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".") + " TL"

GENEL = f"{tl(ESIK)} ve üzeri ürünlerde Türkiye içi kargo fiyata dahildir; daha düşük fiyatlı her ürün çeşidi için {tl(KARGO_TL)} kargo eklenir."
