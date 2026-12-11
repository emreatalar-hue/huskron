#!/usr/bin/env python3
"""Single money helper for every generator (homepage, catalog, information pages, pre-deploy check).

List prices are kept in US dollars (data/products, dist/huskron-products-en.json).
Currency per language (CLAUDE.md): ES, FR, IT show EUR; EN, RU, AR show USD; TR stays as it is (USD).

Exchange rate: data/eur_rate.json, written by tools/eur_rate.py from the ECB daily reference rate.
Direction: the ECB publishes USD per 1 EUR ("usd_per_eur", e.g. 1.0855). Prices are converted with
"eur_per_usd" = 1 / usd_per_eur (e.g. 0.92123): price_eur = round(price_usd * eur_per_usd).
The same eur_per_usd is used for the static EUR prices, the JSON-LD offers and the client constant RATE_EUR,
so a page never shows two different euro amounts for the same product.
Euro prices are rounded to whole euros (half up, same as Math.round in the browser) and formatted like
Intl.NumberFormat(lang, EUR) so the static text and the script output are identical."""
import json, math, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RATE_FILE = os.path.join(ROOT, "data", "eur_rate.json")
EUR_LANGS = ("es", "fr", "it")
LO, HI = 0.5, 2.0          # plausible range for eur_per_usd (and usd_per_eur)


def load_rate(path=RATE_FILE):
    """Return the rate record; raise ValueError if missing or implausible (the build must stop)."""
    try:
        d = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(f"{path}: cannot read EUR rate ({e})")
    r = d.get("eur_per_usd")
    if not isinstance(r, (int, float)) or not LO <= r <= HI:
        raise ValueError(f"{path}: eur_per_usd {r!r} outside {LO}-{HI}")
    u = d.get("usd_per_eur")
    if u is not None and (not isinstance(u, (int, float)) or abs(u * r - 1) > 0.001):
        raise ValueError(f"{path}: usd_per_eur {u!r} does not match eur_per_usd {r!r}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d.get("date") or "")):
        raise ValueError(f"{path}: date missing or not YYYY-MM-DD")
    return d


R = load_rate()
RATE = float(R["eur_per_usd"])                      # EUR per 1 USD
USD_PER_EUR = float(R.get("usd_per_eur") or round(1 / RATE, 4))
DATE = R["date"]


def is_eur(lang): return lang in EUR_LANGS
def currency(lang): return "EUR" if is_eur(lang) else "USD"
def eur(usd): return int(math.floor(float(usd) * RATE + 0.5))
def amount(usd, lang): return eur(usd) if is_eur(lang) else int(round(float(usd)))


def _group(n, sep, min2):
    s = str(n)
    if len(s) <= 3 or (min2 and len(s) <= 4): return s
    out = ""
    while len(s) > 3: out, s = sep + s[-3:] + out, s[:-3]
    return s + out


def fmt_eur(v, lang):
    """Same output as Intl.NumberFormat(lang,{style:'currency',currency:'EUR',maximumFractionDigits:0})."""
    if lang == "fr": return _group(v, " ", False) + " €"
    return _group(v, ".", True) + " €"          # es, it: no separator below 10,000


def price_txt(usd, lang):
    """Static price text for a page in this language."""
    if is_eur(lang): return fmt_eur(eur(usd), lang)
    return "${:,.0f}".format(usd)


def offer_price(usd, lang):
    """(price, priceCurrency) for JSON-LD offers."""
    return str(amount(usd, lang)), currency(lang)


def js_rate():
    """Value of the client constant RATE_EUR (same rate as the static prices)."""
    return repr(RATE)


PV = re.compile(r'(<span class="(?:pr )?pv" data-usd="(\d+)">)[^<]*(</span>)')


def pv_static(html_text, lang):
    """Rewrite the visible text of every <span class="pv" data-usd="..."> to this language's currency."""
    return PV.sub(lambda m: m.group(1) + price_txt(int(m.group(2)), lang) + m.group(3), html_text)


def set_js_rate(text):
    return re.sub(r"RATE_EUR=[0-9.]+", "RATE_EUR=" + js_rate(), text)


def _num(x, lang, nd):
    s = f"{x:.{nd}f}"
    return s if lang in ("en", "ar") else s.replace(".", ",")


def _date(lang):
    y, m, d = DATE.split("-")
    return f"{d}/{m}/{y}" if lang in ("es", "fr", "it") else (f"{d}.{m}.{y}" if lang in ("ru", "tr") else DATE)


# Texts that describe the euro prices on the ES, FR and IT pages.
_CURNOTE = {
    "es": "Precios en euros calculados con el tipo de referencia diario del BCE: 1 USD = {r} EUR ({d}). El importe de su confirmación de pedido es el que paga.",
    "fr": "Prix en euros calculés au taux de référence quotidien de la BCE : 1 USD = {r} EUR ({d}). Le montant de votre confirmation de commande est celui que vous payez.",
    "it": "Prezzi in euro calcolati al tasso di riferimento giornaliero della BCE: 1 USD = {r} EUR ({d}). L’importo della conferma d’ordine è quello che pagate.",
}
TERMS_PRICE = {   # terms of sale, "Prices" paragraph
    "es": "Los precios se muestran en euros, convertidos desde nuestra tarifa en dólares estadounidenses con el tipo de referencia diario del Banco Central Europeo (BCE). Los precios son en fábrica y no incluyen el envío; el presupuesto de flete se envía aparte tras su pedido.",
    "fr": "Les prix sont affichés en euros, convertis depuis notre tarif en dollars US au taux de référence quotidien de la Banque centrale européenne (BCE). Les prix s’entendent départ usine, hors livraison ; le devis de fret est envoyé séparément après votre commande.",
    "it": "I prezzi sono indicati in euro, convertiti dal nostro listino in dollari USA al tasso di riferimento giornaliero della Banca centrale europea (BCE). I prezzi sono franco fabbrica e non includono la spedizione; il preventivo di trasporto è inviato a parte dopo l’ordine.",
}
PAY_NOTE = {      # shipping & payment page, currency paragraph
    "es": "Los precios se muestran en euros y se actualizan cada día con el tipo de referencia del Banco Central Europeo (BCE); nuestra tarifa base está en dólares estadounidenses. El importe de su confirmación de pedido es el que paga.",
    "fr": "Les prix sont affichés en euros et mis à jour chaque jour au taux de référence de la Banque centrale européenne (BCE) ; notre tarif de base est en dollars US. Le montant de votre confirmation de commande est celui que vous payez.",
    "it": "I prezzi sono indicati in euro e aggiornati ogni giorno al tasso di riferimento della Banca centrale europea (BCE); il nostro listino base è in dollari USA. L’importo della conferma d’ordine è quello che pagate.",
}
_NOTE_RATE = re.compile(r"1 USD = [0-9]+[.,][0-9]+ EUR")


def curnote(lang, text):
    """Currency note (<p class="curnote">). ES/FR/IT: the euro note with today's rate.
    Other languages keep their own text (shown only when the visitor picks EUR) with the same rate."""
    if is_eur(lang): return _CURNOTE[lang].format(r=_num(RATE, lang, 5), d=_date(lang))
    return _NOTE_RATE.sub(f"1 USD = {_num(RATE, lang, 5)} EUR", text)


def set_curnote(html_text, lang):
    import html as _h
    return re.sub(r'(<p class="curnote" hidden>)(.*?)(</p>)',
                  lambda m: m.group(1) + _h.escape(curnote(lang, _h.unescape(m.group(2))), quote=False) + m.group(3), html_text, flags=re.S)


if __name__ == "__main__":
    print(f"1 EUR = {USD_PER_EUR} USD · 1 USD = {RATE} EUR · {DATE}")
    for l in ("en", "es", "fr", "it"): print(l, price_txt(1234, l), price_txt(12345, l), offer_price(445, l))
