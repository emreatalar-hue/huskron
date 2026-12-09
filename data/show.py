import csv,json,sys
sp=json.load(open("specs_tr.json"))
rows=list(csv.DictReader(open("huskron-products-en.csv")))
cats=sys.argv[1].split(",")
done=set()
import os
for f in os.listdir("desc") if os.path.isdir("desc") else []:
    done|=set(json.load(open("desc/"+f)).keys())
n=0
for r in rows:
    if any(r["Categories"].endswith(c) for c in cats) and r["SKU"] not in done:
        s=sp.get(r["SKU"],{})
        print(f'{r["SKU"]} | {r["Name"]} | ${r["Regular price"]} | {s.get("attrs","")} | {s.get("facts","")[:150]}')
        n+=1
print("#",n)
