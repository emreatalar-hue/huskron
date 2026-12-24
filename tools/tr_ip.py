#!/usr/bin/env python3
"""Turkish IP ranges for server.js (visitor from Türkiye -> /tr/). Source: RIR delegation data, github.com/ipverse/rir-ip.
Rewrites tr-ip.txt only when a plausible list was downloaded. Run by hand every few months."""
import ipaddress, os, urllib.request
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tr-ip.txt")
out = []
for v in (4, 6):
    t = urllib.request.urlopen(f"https://raw.githubusercontent.com/ipverse/rir-ip/master/country/tr/ipv{v}-aggregated.txt", timeout=30).read().decode()
    n = [str(ipaddress.ip_network(l.strip())) for l in t.splitlines() if l.strip() and not l.startswith("#")]
    assert len(n) > 300, (v, len(n))
    out += n
open(F, "w").write("\n".join(out) + "\n"); print(len(out), "ranges")
