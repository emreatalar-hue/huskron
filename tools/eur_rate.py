#!/usr/bin/env python3
"""Daily EUR rate for the ES/FR/IT pages (run by .github/workflows/eur-kur.yml, not by build_all.sh).

Rate direction (same as products/money.py):
  usd_per_eur = ECB reference rate, US dollars for 1 euro (e.g. 1.0855)
  eur_per_usd = 1 / usd_per_eur, rounded to 5 decimals (e.g. 0.92123); prices: price_eur = round(price_usd * eur_per_usd)

Fetches the ECB daily reference rates and writes data/eur_rate.json atomically (temp file + rename).
The file is rewritten only when usd_per_eur changes, so an unchanged rate leaves the repository untouched.
If the ECB file cannot be fetched or looks wrong, the last known rate in data/eur_rate.json is kept.
Never writes 0, an empty or an implausible rate (allowed range for both directions: 0.5 - 2.0).
Exit code 0 when a valid rate (new or last known) exists; 1 only if there is no valid rate at all."""
import json, os, re, sys, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "data", "eur_rate.json")
URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
SOURCE = f"ECB euro foreign exchange reference rates ({URL})"
NOTE = ("usd_per_eur = ECB reference rate (USD for 1 EUR); eur_per_usd = 1 / usd_per_eur, "
        "used for all EUR prices (price_eur = round(price_usd * eur_per_usd))")
LO, HI = 0.5, 2.0


def valid(r):
    try: return LO <= float(r) <= HI
    except (TypeError, ValueError): return False


def load():
    try:
        d = json.load(open(FILE, encoding="utf-8"))
        return d if valid(d.get("eur_per_usd")) else None
    except (OSError, ValueError):
        return None


def fetch(timeout=10):
    """Return (usd_per_eur, date) from the ECB daily file."""
    req = urllib.request.Request(URL, headers={"User-Agent": "huskron-build/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        xml = r.read(200000).decode("utf-8", "replace")
    usd = re.search(r"currency=['\"]USD['\"]\s+rate=['\"]([0-9.]+)['\"]", xml)
    day = re.search(r"time=['\"](\d{4}-\d{2}-\d{2})['\"]", xml)
    if not usd: raise ValueError("USD rate not found in ECB file")
    if not day: raise ValueError("date not found in ECB file")
    usd_per_eur = float(usd.group(1))
    if not valid(usd_per_eur): raise ValueError(f"implausible ECB rate {usd_per_eur}")
    return usd_per_eur, day.group(1)


def write(d):
    tmp = FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n"); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, FILE)


def main():
    last = load()
    try:
        usd_per_eur, day = fetch()
        eur_per_usd = round(1 / usd_per_eur, 5)
        if not valid(eur_per_usd): raise ValueError(f"implausible rate {eur_per_usd}")
        if last and last.get("usd_per_eur") == usd_per_eur:
            print(f"EUR rate unchanged: 1 EUR = {usd_per_eur} USD, 1 USD = {last['eur_per_usd']} EUR (ECB {day}; file keeps {last.get('date')})")
            return 0
        write({"usd_per_eur": usd_per_eur, "eur_per_usd": eur_per_usd, "date": day, "source": SOURCE, "note": NOTE,
               "fetched": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
        print(f"EUR rate updated: 1 EUR = {usd_per_eur} USD, 1 USD = {eur_per_usd} EUR (ECB {day})")
        return 0
    except Exception as e:  # network, parse or range error: keep the last known rate
        if last:
            print(f"EUR rate: ECB not available ({e.__class__.__name__}: {e}); keeping last known 1 USD = {last['eur_per_usd']} EUR ({last.get('date')})")
            return 0
        print(f"EUR rate: ECB not available ({e}) and no valid last known rate in {FILE}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
