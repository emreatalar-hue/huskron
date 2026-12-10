import csv,json,glob,re,unicodedata,html
D={}
for f in sorted(glob.glob('desc/*.json')): D.update(json.load(open(f)))
sp=json.load(open('specs_tr.json'))
rows=list(csv.DictReader(open('huskron-products-en.csv')))
def slug(t):
    t=unicodedata.normalize('NFKD',t.replace('ı','i')).encode('ascii','ignore').decode().lower()
    t=re.sub(r'[^a-z0-9]+','-',t).strip('-')
    w=t.split('-');out=[]
    for x in w:
        if len('-'.join(out+[x]))>70:break
        out.append(x)
    return '-'.join(out)
def cut(t,n):
    if len(t)<=n:return t
    w=t[:n].rsplit(' ',1)[0].rstrip(' ,;–-(').split(' ')
    while len(w)>2 and (w[-1].lower().strip(',;:') in ('a','an','and','or','of','for','with','to','the','in','on','by','from','at','as') or w[-1] in ('–','-','/')): w.pop()
    return ' '.join(w).rstrip(' ,;–-(')
used=set();prods=[];man=[]
for r in rows:
    s=r['SKU'];d=D[s];name=r['Name']
    sl=slug(name)
    if sl in used: sl=sl[:60].rstrip('-')+'-'+slug(s)
    used.add(sl)
    n=max(1,sp.get(s,{}).get('imgs',1) if isinstance(sp.get(s,{}).get('imgs',1),int) else 1)
    imgs=[]
    for i in range(1,n+1):
        fn=f"{sl}-{i}.webp" if n>1 else f"{sl}.webp"
        alt=name if i==1 else f"{name} – view {i}"
        imgs.append({"file":"/images/products/"+fn,"alt":alt})
        man.append({"sku":s,"index":i,"file":fn,"alt":alt})
    quote=r['Meta: huskron_quote_only']=='yes' or not r['Regular price']
    mt=cut(name,52)+" | Huskron"
    md=d['short'] if len(d['short'])<=156 else (d['short'][:156].rsplit('. ',1)[0]+'.' if len(d['short'][:156].rsplit('. ',1)[0])>=90 else cut(d['short'],150))
    if not md.endswith('.'):md+='.'
    if len(md)<100: md=cut(md+' '+r['Categories'].split(' > ')[-1]+' by Huskron, made in Turkey and shipped worldwide.',155)
    feat=''.join(f"<li>{html.escape(x)}</li>" for x in d['features'])
    tab=''.join(f"<tr><th>{html.escape(a)}</th><td>{html.escape(b)}</td></tr>" for a,b in d['specs'])
    body=''.join(f"<p>{html.escape(p)}</p>" for p in d['body'] if p.strip())
    ship=("<p>Free shipping to the USA and Europe. To order from other countries, please contact us.</p>" if not quote else
          "<p>This machine is built and shipped to order. Request a quote and we will confirm price, lead time and freight to your country.</p>")
    desc=f"{body}<h3>Key features</h3><ul>{feat}</ul><h3>Specifications</h3><table>{tab}</table>{ship}"
    r['Short description']=d['short'];r['Description']=desc
    r['Images']=', '.join('https://huskron.com'+x['file'] for x in imgs)
    r['Meta: _yoast_wpseo_title']=mt;r['Meta: _yoast_wpseo_metadesc']=md;r['Meta: huskron_slug']=sl
    prods.append({"sku":s,"slug":sl,"name":name,"category":r['Categories'],"price_usd":float(r['Regular price']) if r['Regular price'] else None,
      "quote_only":quote,"meta_title":mt,"meta_description":md,"short":d['short'],"body":[p for p in d['body'] if p.strip()],
      "features":d['features'],"specs":d['specs'],"images":imgs})
cols=list(rows[0].keys())
w=csv.DictWriter(open('../dist/huskron-products-en.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(rows)
json.dump(prods,open('../dist/huskron-products-en.json','w'),ensure_ascii=False,indent=1)
w=csv.DictWriter(open('../dist/image-manifest.csv','w',newline=''),fieldnames=["sku","index","file","alt"]);w.writeheader();w.writerows(man)
print(len(prods),len(man))
