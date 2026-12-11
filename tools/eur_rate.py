#!/usr/bin/env python3
"""Daily EUR rate for the ES/FR/IT pages.
Fetches the ECB reference rate (USD per EUR) and stores EUR per USD in data/eur_rate.json.
If the ECB file cannot be fetched or looks wrong, the last known rate in data/eur_rate.json is kept.
Never writes 0, an empty or an implausible rate (allowed range for EUR per USD: 0.5 - 2.0).
Exit code is always 0 when a valid last known rate exists, so the build never stops for a network error."""
import json, os, re, sys, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "data", "eur_rate.json")
URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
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
    req = urllib.request.Request(URL, headers={"User-Agent": "huskron-build/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        xml = r.read(200000).decode("utf-8", "replace")
    usd = re.search(r"currency=['\"]USD['\"]\s+rate=['\"]([0-9.]+)['\"]", xml)
    day = re.search(r"time=['\"](\d{4}-\d{2}-\d{2})['\"]", xml)
    if not usd: raise ValueError("USD rate not found in ECB file")
    usd_per_eur = float(usd.group(1))
    if usd_per_eur <= 0: raise ValueError("non-positive ECB rate")
    return round(1 / usd_per_eur, 4), (day.group(1) if day else None)

def main():
    last = load()
    try:
        rate, day = fetch()
        if not valid(rate): raise ValueError(f"implausible rate {rate}")
        d = {"eur_per_usd": rate, "date": day, "source": "ECB euro foreign exchange reference rates",
             "fetched": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        if last and last.get("eur_per_usd") == rate and last.get("date") == day:
            print(f"EUR rate unchanged: 1 USD = {rate} EUR ({day})"); return 0
        tmp = FILE + ".tmp"
        json.dump(d, open(tmp, "w", encoding="utf-8"), indent=1); os.replace(tmp, FILE)
        print(f"EUR rate updated: 1 USD = {rate} EUR ({day})"); return 0
    except Exception as e:  # network, parse or range error: keep the last known rate
        if last:
            print(f"EUR rate: ECB not available ({e.__class__.__name__}: {e}); keeping last known 1 USD = {last['eur_per_usd']} EUR ({last.get('date')})")
            return 0
        print(f"EUR rate: ECB not available ({e}) and no valid last known rate in {FILE}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
